f = open("names.txt")
print(f.read())
print(f.read(4))



f =open("names.txt","a")
f.write("HOPE")
f.close()


f =open("names.txt")
print(f.read())
f.close()

# write(overwrite)
f = open("context.txt", "w")
f.write("I deleted all of the context")
f.close()

f = open("context.txt")
print("f.read()")
f.close()

#Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
 
try:
    f = open("name_list.txt")
    print(f.read())
except:
      print("the file you want   to read does't  exixt")
finally:
       f.close()


