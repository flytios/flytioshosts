<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Special Message For You ❤️</title>
    <style>
        body {
            background: linear-gradient(135deg, #ff758c, #ff7eb3);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            text-align: center;
            padding: 20px;
            color: #fff;
            margin: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .card {
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(10px);
            border: 2px solid rgba(255, 255, 255, 0.3);
            padding: 30px;
            border-radius: 20px;
            max-width: 400px;
            width: 100%;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        h1 {
            font-size: 26px;
            margin-bottom: 10px;
            color: #fff;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        .shayari {
            font-size: 16px;
            line-height: 1.6;
            margin: 20px 0;
            font-style: italic;
            background: rgba(0, 0, 0, 0.1);
            padding: 15px;
            border-radius: 10px;
        }
        .sorry-box {
            font-size: 14px;
            color: #ffe6e6;
            margin: 15px 0;
            max-height: 100px;
            overflow-y: auto;
        }
        .btn {
            background-color: #fff;
            color: #ff4b6e;
            border: none;
            padding: 12px 25px;
            font-size: 16px;
            font-weight: bold;
            border-radius: 25px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            transition: 0.3s;
            margin-top: 10px;
        }
        .btn:hover {
            background-color: #ff4b6e;
            color: #fff;
        }
        #hidden-msg {
            display: none;
            margin-top: 15px;
            font-size: 18px;
            font-weight: bold;
            color: #fff;
            animation: fadeIn 1s ease-in-out;
        }
    </style>
</head>
<body>

    <div class="card">
        <h1>Maaf Kardo Na Please... 🥺❤️</h1>
        
        <div class="shayari">
            "Narazgi chahe kitni bhi ho tumse,<br>
            Dil se tumhe bhula nahi sakte.<br>
            Galti ho gayi hai humse maan lo,<br>
            Kyunki humare paas tumhare siva aur koi nahi hai jise hum mana sake."
        </div>

        <div class="sorry-box">
            Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry! Sorry!
        </div>

        <button class="btn" onclick="showMessage()">Ek Secret Message Dekho 💌</button>

        <div id="hidden-msg">
            I Love You So Much! ❤️<br>
            Ab gussa thook do aur muskura do na! 😊
        </div>
    </div>

    <script>
        function showMessage() {
            var msg = document.getElementById("hidden-msg");
            msg.style.display = "block";
        }
    </script>

</body>
</html>