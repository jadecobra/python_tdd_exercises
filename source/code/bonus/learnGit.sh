###############################################################
#                  How to use Git                             #
###############################################################

git help
git help --all
# press q to exit
git help --guides
git help attributes
git help everyday
git help glossary
git help ignore
git help modules
git help revisions
git help tutorial
git help workflows
git help init
git init --help
git help add
git add --help
git help commit
git commit --help
git help status
git status --help
clear

###############################################################
#                  How to setup remote access                 #
###############################################################

EMAIL_ADDRESS="your_email@domain.com"
GIT_USERNAME="your_username"
# PowerShell (no WSL):
# $EMAIL_ADDRESS="your_email@domain.com"
# $GIT_USERNAME="your_username"

ssh-keygen -t rsa -C $EMAIL_ADDRESS
cat ~/.ssh/id_rsa.pub
# Add the public key to GitHub/GitLab/Bitbucket SSH keys
ssh -T git@github.com

cat ~/.gitconfig
git config --global user.name $GIT_USERNAME
git config --global user.email $EMAIL_ADDRESS
git config --global color.ui true
cat ~/.gitconfig

###############################################################
#                  How to create a new repository             #
# go to https://github.com > Start A Project > project_name   #
# Click Create repository                                     #
###############################################################

PROJECT_NAME=project_name
# PowerShell (no WSL):
# $PROJECT_NAME=project_name

git init --object-format=sha256 $PROJECT_NAME
cd $PROJECT_NAME
ls
ls -a
echo "# $PROJECT_NAME" > README.md
git status

###############################################################
#                  How to commit                              #
###############################################################

git diff
git diff --cached
git diff HEAD
git commit --all --message "I cannot commit since I have not told git to track anything yet"
git log
git log --oneline
git log --merges
git log --graph

git add README.md
git commit --all --message "make my first commit"
ls
ls -a
cd .git
tree
cat description
echo "$PROJECT_NAME; a git repository" > description
cat description
cd ..
clear

git remote add origin git@github.com:$GIT_USERNAME/$PROJECT_NAME.git
git remote --verbose
git push --set-upstream origin main
git log
git log --oneline
git log --merges
git log --graph
git status

###############################################################
#          How to keep files and folders away from git        #
###############################################################

clear
cat .gitignore
ls -a
ls
mkdir private_directory
ls
echo "private_directory/" > .gitignore
cat .gitignore
ls -a
touch private_file.extension
echo "private_file.extension" >> .gitignore
cat .gitignore
ls
ls -a
git status
git add .gitignore
git diff
git diff --cached
git diff HEAD
git commit --all --message "add .gitignore to not track given files/folders"
git log
git log --oneline
git log --merges
git log --graph
git status
git add private_directory/
git add private_file.extension
git status
git push
git status
git log
git log --oneline
git log --merges
git log --graph
ls
tree
ls -a
git add .gitignore
git commit --all --message "add .gitignore"
git push

###############################################################
#          How to add files and folders for git to track      #
###############################################################

clear
mkdir -p doe/{jane/mary,john/lil,}
tree

cd doe
mkdir .a_hidden_folder_in_doe
touch .a_hidden_file_in_doe
echo "aka_grandparent_of_lil
aka_grandparent_of_mary
aka_parent_of_jane
aka_parent_of_john
" > a_file_in_doe
cd ..
git add doe
git status
git commit --all --message "add doe"
git push
git status

cd doe/jane
mkdir .a_hidden_folder_in_jane
touch .a_hidden_file_in_jane
echo "aka_uncle_of_lil
aka_jane_doe
aka_parent_of_mary
aka_sibling_of_john
child_of_doe
" > a_file_in_jane
cd ..
git status
git add jane
git commit --all --message "add jane"
git push
git status
git log
git log --oneline
git log --graph

cd jane/mary
mkdir .a_hidden_folder_in_mary
touch .a_hidden_file_in_mary
echo "aka_mary_jane_doe
child_of_jane
child_of_sibling_of_john
cousin_of_lil
grandchild_of_doe
" > a_file_in_mary
cd ../../..
git add doe
git status
git commit --all --message "add mary"
git push
git status
git log
git log --oneline
git log --graph

###############################################################
#       What happens when I make a mistake in a commit?       #
###############################################################

cd doe/john
mkdir .a_hidden_folder_in_john
touch .a_hidden_file_in_john
echo "aka_john_doe
aka_parent_of_lil
aka_sibling_of_jane
aka_aunt_of_mary
child_of_doe
" > a_file_in_john
cd ..
git status
git add .
git status
git commit --all --message "add joe"
git status
git log
git log --oneline
git log --graph
git commit --amend -m "add john"
git status
git log
git log --oneline
git log --graph
git push

cd john/lil
mkdir .a_hidden_folder_in_lil
touch .a_hidden_file_in_lil
echo "aka_lil_john_doe
child_of_john
child_of_sibling_of_jane
cousin_of_mary
grandchild_of_doe
" > a_file_in_lil
git status
git add .
git status
git commit --all --message "add smith"
git status
git log
git log --oneline
git log --graph
git commit --amend -m "add lil"
git push
git status
git log
git log --graph
git log --oneline
clear

###############################################################
#                  How to manage branches                     #
###############################################################

cd ../../..
git status
git branch
git branch --all
git branch --verbose
git branch -vv
git branch a_new_branch
git branch
git branch --delete a_new_branch
git branch
git branch an_old_branch_name
git branch --all
git branch --move an_old_branch_name a_new_branch_name
git branch --all
git branch --verbose
git branch -vv

git branch a_branch
git branch --all
git checkout a_branch
git branch --all
git status
git checkout main
git status
git branch --all
git checkout a_new_branch_name
git branch --all
git status
git checkout -b a_new_branch
git branch --all
git status
git checkout main
git checkout -b a_dead_branch
git branch --all
git status
git checkout main
git branch --delete --force a_dead_branch
git branch --all

git status
git branch --all
git branch branch_1
git branch branch_2
git branch branch_3
git branch branch_n
git branch --all

git push origin a_branch
git branch --all
git push origin a_new_branch
git branch --all
git push origin branch_1
git branch --all
git push origin branch_2
git branch --all
git push origin branch_3
git branch --all
git push origin branch_n
git branch --all

###############################################################
#                  How to merge changes                       #
###############################################################

git checkout -b a_branch
git checkout a_branch
cd doe/jane
echo "aka_aunt_of_lil
aka_jane_doe
aka_parent_of_mary
aka_sibling_of_john
child_of_doe
" > a_file_in_jane
cd ../john
echo "aka_john_doe
aka_parent_of_lil
aka_sibling_of_jane
aka_uncle_of_mary
child_of_doe
" > a_file_in_john
git status
git commit --all --message "update jane and john"
git diff origin/a_branch
git diff origin a_branch
git push origin a_branch
git diff
git diff main
git checkout main
git diff origin/main
git diff a_branch
git merge a_branch
git diff
git diff a_branch
git diff origin/main
git status
git push origin main
git status
git diff
git diff a_branch

cd ../..
git checkout -b new_feature
git branch --all
git diff main
git merge main
echo "I had a genius idea \
and tested it in new_feature" > new_feature.extension
git status
git add .
git commit -am "test genius idea"
git diff main
git diff remotes/origin/new_feature
git push origin new_feature
git checkout main
git merge --no-ff new_feature
# replace commit message with: test genius idea
# save and exit (:wq in vim)
git diff
git diff new_feature
git diff remotes/origin/main
git status
git push
git log
git log --oneline
git log --merges
git log --graph
git branch --delete --force new_feature
clear
