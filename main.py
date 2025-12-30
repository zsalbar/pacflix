from tabulate import tabulate

# Create Data
data = {
    "Shandy": ["Basic Plan", 12, "shandy-2134"],
    "Cahya": ["Standard Plan", 24, "cahya-abcd"],
    "Ana": ["Premium Plan", 5, "ana-2f9g"],
    "Bagus": ["Basic Plan", 11, "bagus-9f92"]
}

# Create User Class
class User:
   #init username
   def __init__(self, username: str) -> None:
      self.username = username

   #create first features
   def check_benefit(self):
      #init headers
      headers = ["Basic Plan", "Standard Plan", "Premium Plan", "Feature"]

      #init data
      table = [[True, True, True, "Bisa Stream"],
               [True, True, True, "Bisa Download"],
               [True, True, True, "Kualitas SD"],
               [False, True, True, "Kualitas HD"],
               [False, False, True, "Kualitas UHD"],
               [1, 2, 4, "Number of Devices"],
               ["3rd party Movie only", "Basic Plan Content + Sports", "Basic Plan + Standard Plan + PacFlix Original Series", "Jenis Konten"],
               [120_000, 160_000, 200_000, "Harga"]
      ]

      #show tabulate
      print("PacFlix Benefit Plans")
      print("")
      print(tabulate(table, headers, tablefmt = "github"))

   #create second features
   def check_plan(self, username: str):
      #iterate keys and values in data
      for keys, values in data.items():

         #create logic to match username with data in database dict
         if username == keys:
            print(f"Username: {username}")
            print(f"Current Plan: {values[0]}")
            print(f"Duration Plan: {values[1]}")

   #create third features
   def upgrade_plan(self, username: str, new_plan: str):
      DISCOUNT =0.05
      #iterate keys and values in data
      for keys, values in data.items():
         if username == keys:
            get_current_plan = values[0]
            get_duration_plan = values[1]

            #cek apakah upgrade_plan != current_plan
            if new_plan != get_current_plan:

               #cek apakah duration > 12
               if get_duration_plan > 12:
                  #kalo iya akan dapat  diskon
                  if new_plan == "Basic Plan":
                     total_payment = 120_000 - (120_000 * DISCOUNT)

                     return total_payment
                  
                  elif new_plan == "Standard Plan":
                     total_payment = 160_000 - (160_000 * DISCOUNT)

                     return total_payment
                  
                  elif new_plan == "Premium Plan":
                     total_payment = 200_000 - (200_000 * DISCOUNT)

                     return total_payment
                  
                  else:
                     raise Exception("Plan belum tersedia")
                  
               else:
                  if new_plan == "Basic Plan":
                     total_payment = 120_000

                     return total_payment
                  
                  elif new_plan == "Standard Plan":
                     total_payment = 160_000

                     return total_payment
                  
                  elif new_plan == "Premium Plan":
                     total_payment = 200_000

                     return total_payment
                  
                  else:
                     raise Exception("Plan belum tersedia")

# Create New User Class
class NewUser:
   referral_code = []

   #init username
   def __init__(self, username: str) -> None:
      self.username = username

   #create method to extract referral code from data
   def valid_referral_code(self, data):
      for value in data.values():
         get_data = value[2]

         self.referral_code.append(get_data)

      return self.referral_code

   #last features
   def pick_plan(self, referral_code: str, plan: str):
      DISCOUNT = 0.04

      if referral_code in self.referral_code:
         #implement logic discount
         if plan == "Basic Plan":
            total_payment = 120_000 - (120_000 * DISCOUNT)

            return total_payment
         
         elif plan == "Standard Plan":
            total_payment = 160_000 - (160_000 * DISCOUNT)

            return total_payment
         
         elif plan == "Premium Plan":
             total_payment = 200_000 - (200_000 * DISCOUNT)

             return total_payment
         
         else:
             raise Exception("Unkwon plan")
         
      else:
         if plan == "Basic Plan":
            total_payment = 120_000

            return total_payment
         
         elif plan == "Standard Plan":
            total_payment = 160_000

            return total_payment
         
         elif plan == "Premium Plan":
             total_payment = 200_000

             return total_payment
         
         else:
             raise Exception("Unkwon plan")

obj_1 = User(username = "Shandy")

obj_1.check_benefit()

print(obj_1.upgrade_plan(username = obj_1.username, new_plan = "Premium Plan"))
