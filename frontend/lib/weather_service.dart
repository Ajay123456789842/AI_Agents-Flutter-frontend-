import 'dart:convert';
import 'package:http/http.dart' as http;

class WeatherService {
  Future<String> getResponse(String userMessage) async {
    try {
      final response = await http.post(
        Uri.parse("http://127.0.0.1:5000/chat"),
        headers: {
          "Content-Type": "application/json",
        },
        body: jsonEncode({
          "message": userMessage,
        }),
      );

      print("Status Code: ${response.statusCode}");
      print("Response: ${response.body}");

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);

        return data["reply"];
      } else {
        throw Exception("Server Error : ${response.statusCode}");
      }
    } catch (e) {
      throw Exception(e.toString());
    }
  }
}