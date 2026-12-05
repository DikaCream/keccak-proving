#!/bin/bash
# args: n g need label...   (appends result line; checkpoint = output file)
n=$1; g=$2; need=$3; shift 3; s=$(date +%s); r=$(./center4 $n $need 0 $g 2>>thr_$n.err); echo "$r | $* | t $(( $(date +%s)-s ))"
