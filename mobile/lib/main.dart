import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

// Android эмуляторынан компьютердегі серверге арналған мекенжай.
const apiBase = String.fromEnvironment('API_URL', defaultValue: 'http://10.0.2.2:8000');
const types = ['Тест', 'Емтихан', 'Зертханалық жұмыс', 'Практикалық тапсырма'];

void main() => runApp(const FundApp());

class FundApp extends StatelessWidget {
  const FundApp({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'Кафедра қоры', debugShowCheckedModeBanner: false,
    theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xff2855e8)), useMaterial3: true),
    home: const FundHome(),
  );
}

class Api {
  static Future<dynamic> request(String method, String path, [Map<String, dynamic>? data]) async {
    final uri = Uri.parse('$apiBase$path');
    final request = http.Request(method, uri)..headers['Content-Type'] = 'application/json';
    if (data != null) request.body = jsonEncode(data);
    final response = await http.Response.fromStream(await request.send().timeout(const Duration(seconds: 10)));
    if (response.statusCode >= 400) throw Exception('Сервер қатесі: ${response.statusCode}');
    return response.body.isEmpty ? null : jsonDecode(utf8.decode(response.bodyBytes));
  }
}

class FundHome extends StatefulWidget {
  const FundHome({super.key});
  @override State<FundHome> createState() => _FundHomeState();
}
class _FundHomeState extends State<FundHome> {
  int page = 0;
  String search = '', error = '';
  String sortOrder = 'Бастапқы рет';
  bool loading = true;
  List<dynamic> tools = [], disciplines = [], teachers = [];
  @override void initState() { super.initState(); load(); }
  Future<void> load() async {
    setState(() { loading = true; error = ''; });
    try {
      final results = await Future.wait([Api.request('GET', '/assessment-tools'), Api.request('GET', '/reference-data')]);
      if (!mounted) return;
      setState(() { tools = results[0] as List; final refs = results[1] as Map; disciplines = refs['disciplines']; teachers = refs['teachers']; loading = false; });
    } catch (_) { if (mounted) setState(() { error = 'Серверге қосылу мүмкін болмады. Серверді тексеріп, қайталаңыз.'; loading = false; }); }
  }
  String label(List<dynamic> list, dynamic id) {
    for (final item in list) { if (item['id'] == id) return item['label'].toString(); }
    return 'Белгісіз';
  }
  Future<void> edit([Map<String, dynamic>? tool]) async {
    final saved = await Navigator.push<bool>(context, MaterialPageRoute(builder: (_) => ToolForm(tool: tool, disciplines: disciplines, teachers: teachers)));
    if (saved == true) {
      await load();
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(tool == null ? 'Құрал қосылды.' : 'Өзгерістер сақталды.')));
    }
  }
  Future<void> detail(Map<String, dynamic> tool) async {
    await Navigator.push(context, MaterialPageRoute(builder: (ctx) => Scaffold(
      appBar: AppBar(title: const Text('Құрал туралы')),
      body: ListView(padding: const EdgeInsets.all(20), children: [
        Text(tool['title'], style: Theme.of(ctx).textTheme.headlineSmall),
        const SizedBox(height: 16), Text('Пән: ${label(disciplines, tool['discipline_id'])}'),
        Text('Автор: ${label(teachers, tool['author_id'])}'), Text('Түрі: ${tool['tool_type']}'),
        const SizedBox(height: 18), Text(tool['content']), const SizedBox(height: 16),
        const Text('Бағалау критерийлері', style: TextStyle(fontWeight: FontWeight.bold)),
        for (final c in tool['criteria']) ListTile(title: Text(c['description']), trailing: Text('${c['max_score']} балл')),
        FilledButton(onPressed: () async { Navigator.pop(ctx); await edit(tool); }, child: const Text('Өзгерту')),
        TextButton(onPressed: () async {
          final ok = await showDialog<bool>(context: ctx, builder: (d) => AlertDialog(title: const Text('Құралды жою?'), content: const Text('Критерийлер де жойылады.'), actions: [TextButton(onPressed: () => Navigator.pop(d, false), child: const Text('Болдырмау')), FilledButton(onPressed: () => Navigator.pop(d, true), child: const Text('Жою'))]));
          if (ok != true || !ctx.mounted) return;
          try { await Api.request('DELETE', '/assessment-tools/${tool['id']}'); if (ctx.mounted) Navigator.pop(ctx); await load(); if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Құрал жойылды.'))); }
          catch (_) { if (ctx.mounted) ScaffoldMessenger.of(ctx).showSnackBar(const SnackBar(content: Text('Жою орындалмады.'))); }
        }, child: const Text('Жою')),
      ]),
    )));
  }
  @override Widget build(BuildContext context) {
    final filtered = tools.where((x) => x['title'].toString().toLowerCase().contains(search.toLowerCase())).toList();
    if (sortOrder == 'Атауы бойынша') {
      filtered.sort((a, b) => a['title'].toString().toLowerCase().compareTo(b['title'].toString().toLowerCase()));
    } else if (sortOrder == 'Алдымен жаңалары') {
      filtered.sort((a, b) => b['created_at'].toString().compareTo(a['created_at'].toString()));
    }
    return Scaffold(appBar: AppBar(title: const Text('Кафедра қоры'), actions: [IconButton(onPressed: load, icon: const Icon(Icons.refresh))]),
      body: loading ? const Center(child: CircularProgressIndicator()) : error.isNotEmpty ? Center(child: Column(mainAxisSize: MainAxisSize.min, children: [Padding(padding: const EdgeInsets.all(24), child: Text(error)), FilledButton(onPressed: load, child: const Text('Қайталау'))])) :
      page == 2 ? const Center(child: Text('Оқу жобасы\nКакеше Акерке · ИС-24А\n\nАвторизация әзірге қосылмаған.', textAlign: TextAlign.center)) :
      ListView(padding: const EdgeInsets.all(16), children: [
        if (page == 0) ...[Text('Бағалау құралдары', style: Theme.of(context).textTheme.headlineMedium), const SizedBox(height: 8), Text('Қордағы материалдар: ${tools.length}'), const SizedBox(height: 16), FilledButton(onPressed: () => edit(), child: const Text('Жаңа құрал қосу')), const SizedBox(height: 16)],
        if (page == 1) ...[
          TextField(decoration: const InputDecoration(labelText: 'Атауы бойынша іздеу', prefixIcon: Icon(Icons.search)), onChanged: (value) => setState(() => search = value)),
          const SizedBox(height: 12),
          DropdownButtonFormField<String>(initialValue: sortOrder, decoration: const InputDecoration(labelText: 'Сұрыптау', prefixIcon: Icon(Icons.sort)), items: ['Бастапқы рет', 'Атауы бойынша', 'Алдымен жаңалары'].map((x) => DropdownMenuItem(value: x, child: Text(x))).toList(), onChanged: (v) { if (v != null) setState(() => sortOrder = v); }),
        ],
        const SizedBox(height: 12),
        if (filtered.isEmpty) const Text('Құрал табылмады.'),
        for (final item in filtered) Card(child: ListTile(title: Text(item['title']), subtitle: Text('${item['tool_type']} · ${item['total_score']} балл'), trailing: const Icon(Icons.chevron_right), onTap: () => detail(Map<String, dynamic>.from(item)))),
      ]),
      bottomNavigationBar: NavigationBar(selectedIndex: page, onDestinationSelected: (v) => setState(() => page = v), destinations: const [NavigationDestination(icon: Icon(Icons.home_outlined), label: 'Басты бет'), NavigationDestination(icon: Icon(Icons.list_alt), label: 'Құралдар'), NavigationDestination(icon: Icon(Icons.person_outline), label: 'Профиль')]),
      floatingActionButton: page == 1 && error.isEmpty ? FloatingActionButton(onPressed: () => edit(), child: const Icon(Icons.add)) : null,
    );
  }
}

class ToolForm extends StatefulWidget {
  final Map<String, dynamic>? tool;
  final List<dynamic> disciplines, teachers;
  const ToolForm({super.key, this.tool, required this.disciplines, required this.teachers});
  @override State<ToolForm> createState() => _ToolFormState();
}
class _ToolFormState extends State<ToolForm> {
  final formKey = GlobalKey<FormState>();
  late TextEditingController title, content, criterion, score;
  int? discipline, author;
  late String kind;
  bool saving = false;
  @override void initState() {
    super.initState(); final t = widget.tool; final criteria = t?['criteria'] as List?;
    title = TextEditingController(text: t?['title'] ?? ''); content = TextEditingController(text: t?['content'] ?? '');
    criterion = TextEditingController(text: criteria?.isNotEmpty == true ? criteria!.first['description'] : '');
    score = TextEditingController(text: criteria?.isNotEmpty == true ? criteria!.first['max_score'].toString() : '');
    discipline = t?['discipline_id'] ?? (widget.disciplines.isEmpty ? null : widget.disciplines.first['id']);
    author = t?['author_id'] ?? (widget.teachers.isEmpty ? null : widget.teachers.first['id']); kind = t?['tool_type'] ?? types.first;
  }
  @override void dispose() { title.dispose(); content.dispose(); criterion.dispose(); score.dispose(); super.dispose(); }
  Future<void> save() async {
    if (!formKey.currentState!.validate() || discipline == null || author == null) return;
    setState(() => saving = true);
    final data = <String, dynamic>{'title': title.text.trim(), 'content': content.text.trim(), 'discipline_id': discipline, 'author_id': author, 'tool_type': kind};
    // Өзгерткенде басқа критерийлерді сақтаймыз, бірінші критерийді ғана жаңартамыз.
    final existing = widget.tool?['criteria'] as List? ?? [];
    data['criteria'] = [{'description': criterion.text.trim(), 'max_score': score.text.trim()}, ...existing.skip(1).map((c) => {'description': c['description'], 'max_score': c['max_score']})];
    try { await Api.request(widget.tool == null ? 'POST' : 'PATCH', widget.tool == null ? '/assessment-tools' : '/assessment-tools/${widget.tool!['id']}', data); if (mounted) Navigator.pop(context, true); }
    catch (_) { if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Сақтау орындалмады. Деректерді және байланысты тексеріңіз.'))); }
    finally { if (mounted) setState(() => saving = false); }
  }
  @override Widget build(BuildContext context) => Scaffold(appBar: AppBar(title: Text(widget.tool == null ? 'Құрал қосу' : 'Құралды өзгерту')), body: Form(key: formKey, child: ListView(padding: const EdgeInsets.all(20), children: [
    TextFormField(controller: title, maxLength: 200, decoration: const InputDecoration(labelText: 'Атауы'), validator: (v) => v == null || v.trim().isEmpty ? 'Атауын енгізіңіз' : null),
    DropdownButtonFormField<int>(initialValue: discipline, decoration: const InputDecoration(labelText: 'Пән'), items: widget.disciplines.map((x) => DropdownMenuItem<int>(value: x['id'], child: Text(x['label'], overflow: TextOverflow.ellipsis))).toList(), onChanged: (v) => setState(() => discipline = v), validator: (v) => v == null ? 'Пәнді таңдаңыз' : null),
    DropdownButtonFormField<int>(initialValue: author, decoration: const InputDecoration(labelText: 'Автор'), items: widget.teachers.map((x) => DropdownMenuItem<int>(value: x['id'], child: Text(x['label'], overflow: TextOverflow.ellipsis))).toList(), onChanged: (v) => setState(() => author = v), validator: (v) => v == null ? 'Авторды таңдаңыз' : null),
    DropdownButtonFormField<String>(initialValue: kind, decoration: const InputDecoration(labelText: 'Түрі'), items: types.map((x) => DropdownMenuItem(value: x, child: Text(x))).toList(), onChanged: (v) => setState(() => kind = v!)),
    TextFormField(controller: content, maxLength: 20000, maxLines: 3, decoration: const InputDecoration(labelText: 'Мазмұны'), validator: (v) => v == null || v.trim().isEmpty ? 'Мазмұнын енгізіңіз' : null),
    TextFormField(controller: criterion, maxLength: 2000, decoration: const InputDecoration(labelText: 'Бірінші критерий'), validator: (v) => v == null || v.trim().isEmpty ? 'Критерийді енгізіңіз' : null),
    TextFormField(controller: score, keyboardType: const TextInputType.numberWithOptions(decimal: true), decoration: const InputDecoration(labelText: 'Максималды балл'), validator: (v) { final n = double.tryParse(v ?? ''); return n == null || n <= 0 || n > 9999.99 ? '0-ден үлкен балл енгізіңіз' : null; }),
    const SizedBox(height: 20), FilledButton(onPressed: saving ? null : save, child: Text(saving ? 'Сақталуда...' : 'Сақтау')),
  ])));
}
