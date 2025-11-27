#!/bin/bash



INPUT="/workspace/data/system.log"

OUTPUT="/workspace/error_report.txt"



grep "ERROR CODE" "$INPUT" \

  | awk '{print $3}' \

  | sort -n \

  > "$OUTPUT"

