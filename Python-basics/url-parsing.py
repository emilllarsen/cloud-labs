# Get the location of the file without the file at the end
# replace a folder with another folder

# path = '/Users/emilllarsen/Documents/docker-training/frontend/README.md'

# list = path.split('/') # split on every slash, and makes an array of it

# del list[-1] # Delete the last index e.g, the last file 
# new_path = '/'.join(list) + '/' # Create a new path, since we dont want to print it looking like an array
# print(new_path)


old_path = 'www.google.com/drive/folder1/folder2/file1.pdf'

new_path = old_path.replace('/folder1/', '/folder2/')
print(new_path)