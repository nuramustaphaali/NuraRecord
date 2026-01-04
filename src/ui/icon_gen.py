from PIL import Image, ImageDraw

def create_default_icon():
    """Blue Square (Idle)"""
    image = Image.new('RGB', (64, 64), color=(0, 120, 215)) # Windows Blue
    draw = ImageDraw.Draw(image)
    draw.rectangle([16, 16, 48, 48], outline="white", width=3)
    return image

def create_recording_icon():
    """Red Circle (Recording)"""
    image = Image.new('RGB', (64, 64), color='black') # Black bg to make red pop
    draw = ImageDraw.Draw(image)
    # Draw solid red circle
    draw.ellipse([8, 8, 56, 56], fill='red', outline='red')
    return image

def create_paused_icon():
    """Yellow Pause Bars"""
    image = Image.new('RGB', (64, 64), color='black')
    draw = ImageDraw.Draw(image)
    # Draw two yellow bars
    draw.rectangle([14, 12, 26, 52], fill='yellow')
    draw.rectangle([38, 12, 50, 52], fill='yellow')
    return image