import os
import shutil

def restructure():
    # Create src/ and public/ directories
    os.makedirs('src', exist_ok=True)
    os.makedirs('public', exist_ok=True)

    # Move app.js and styles.css to src/
    if os.path.exists('app.js'):
        print("Moving app.js to src/app.js")
        shutil.move('app.js', 'src/app.js')
    else:
        print("app.js already moved or not found")
        
    if os.path.exists('styles.css'):
        print("Moving styles.css to src/styles.css")
        shutil.move('styles.css', 'src/styles.css')
    else:
        print("styles.css already moved or not found")

    # Move images/ directory to public/images/
    if os.path.exists('images') and not os.path.exists('public/images'):
        print("Moving images directory to public/images")
        shutil.move('images', 'public/images')
    else:
        print("images already moved or not found")

if __name__ == '__main__':
    restructure()
