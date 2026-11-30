// Código Arduino 1

#define BOT1 6
#define LED2 A0

void setup()
{
  pinMode(BOT1, INPUT_PULLUP);
  pinMode(LED2, OUTPUT);
  Serial.begin(9600);
}

void loop()
{
  Serial.write(!digitalRead(BOT1));
  delay(500);

  if(Serial.available())
    {
     	char dados=Serial.read();
      	digitalWrite(LED2,dados);
    }
}



// Código Arduino 2

#define LED1 A0
#define BOT2 6

void setup()
{
  pinMode(LED1, OUTPUT);
  pinMode(BOT2, INPUT_PULLUP);
  Serial.begin(9600);
}

void loop()
{
  Serial.write(!digitalRead(BOT2));
  delay(500);

  if(Serial.available())
  {
    	char dados=Serial.read();
    	digitalWrite(LED1, dados);
  }
}
