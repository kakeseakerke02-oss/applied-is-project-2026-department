import 'package:flutter_test/flutter_test.dart';
import 'package:department_fund/main.dart';

void main() {
  test('Бағалау түрлері сервердегі мәндерге сәйкес', () {
    expect(types, ['Тест', 'Емтихан', 'Зертханалық жұмыс', 'Практикалық тапсырма']);
  });
}
