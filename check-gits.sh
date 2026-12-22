#!/bin/bash

# currently this script checks if there are still git repo.s
# with uncommited changes

if [ -z "$1" ]; then
  echo USAGE: $0 some/dir
  echo INFO: since no dir was provided, using pwd
else
  cd "$1"
fi

# For now we don't do auto commits
commitdir() {
  pwd
#  git add .
#  git commit -m 'auto-commit'
#  git push
}

for d in `find $PWD -type d -name "\.git"`; do
  cd $d/..
  git status \
  | (grep -q 'nothing to commit' || commitdir $d)
done

