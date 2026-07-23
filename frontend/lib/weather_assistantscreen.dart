import 'package:flutter/material.dart';
import 'package:frontend/weather_service.dart';

class WeatherAssistantscreen extends StatefulWidget {
   WeatherAssistantscreen({super.key});

  @override
  State<WeatherAssistantscreen> createState() => _WeatherAssistantscreenState();
}

class _WeatherAssistantscreenState extends State<WeatherAssistantscreen> {
  TextEditingController input=TextEditingController();

  String? result;

  void submit(String input) async {
    String answer=await WeatherService().getResponse(input);
    setState(() {
      result=answer;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Weather Assistant'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(8.0),
        child: Center(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
                Text(result!=null?
                  "you : ${input.text}":''
                  ),
                 Text(result!=null?
                  "Agent : $result":''
                  ),
              SizedBox(height:300),
              TextField(
                controller: input,
                
                decoration: InputDecoration(
                  border: OutlineInputBorder(),
                  suffixIcon: Icon(Icons.send),
                  hintText: 'Enter your city',
                ),
                onSubmitted: (value){
                  submit(value);
                },
              ),
              SizedBox(height: 30,),
              ElevatedButton(onPressed: (){},
               child: Text('New Conversation')
               )
            ],
          ),
        ),
      ),
    );
  }
}