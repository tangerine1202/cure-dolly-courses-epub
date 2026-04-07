#!/bin/bash

# Configuration
MEDIA_DIR="media"
QUALITY=80
MAX_WIDTH=1024

# Ensure media directory exists
if [ ! -d "$MEDIA_DIR" ]; then
    echo "Error: $MEDIA_DIR directory not found."
    exit 1
fi

echo "Starting image compression..."
COUNT=0

for FILE in "$MEDIA_DIR"/*.png; do
    [ -e "$FILE" ] || continue
    
    FILENAME=$(basename "$FILE")
    BASENAME="${FILENAME%.*}"
    OUTPUT_FILE="$MEDIA_DIR/$BASENAME.jpg"
    
    echo "Processing $FILENAME..."
    
    # Get current width
    WIDTH=$(sips -g pixelWidth "$FILE" | awk '/pixelWidth/ {print $2}')
    
    if [ "$WIDTH" -gt "$MAX_WIDTH" ]; then
        # Convert and Resize
        sips -s format jpeg -s formatOptions "$QUALITY" --resampleWidth "$MAX_WIDTH" "$FILE" --out "$OUTPUT_FILE" > /dev/null
    else
        # Just Convert
        sips -s format jpeg -s formatOptions "$QUALITY" "$FILE" --out "$OUTPUT_FILE" > /dev/null
    fi
    
    # Remove original PNG
    rm "$FILE"
    
    COUNT=$((COUNT + 1))
done

echo "Finished! Processed $COUNT images."
