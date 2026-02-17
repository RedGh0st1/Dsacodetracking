
# The squirrels in Palo Alto spend most of the day playing. 
# In particular, they play if the temperature is between 60 and 90 (inclusive). 
# Unless it is summer, then the upper limit is 100 instead of 90. Given an int temperature and a boolean is_summer, return True if the squirrels play and False otherwise.


def squirrel_play(temp, is_summer):
    if is_summer:
      # In summer, temp should be between 60 and 100
      return 60 <= temp <= 100  
    else: 
      # In non-summer, temp should be between 60 and 90
      return 60 <= temp <= 90  
  

# squirrel_play(70, False) → True
# squirrel_play(95, False) → False
# squirrel_play(95, True) → True