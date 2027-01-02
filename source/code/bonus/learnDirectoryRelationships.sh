#!/bin/bash
# Learn Directory Relationships
# Make sure you are in the `pumping_python` directory
cd doe
mkdir doe
cd doe
pwd
ls
ls --all
cd .
cd ..
cd doe
tree

cd jane
mkdir jane
ls
tree
cd jane
cd doe
cd ..

cd john
mkdir john
ls
tree
cd john
cd doe
cd ..

cd .a_hidden_folder_in_doe
mkdir .a_hidden_folder_in_doe
ls
ls -a
tree
tree -a
cd .a_hidden_folder_in_doe
cd doe
cd ..

cd jane
ls
ls -a
tree
cd mary
mkdir mary
cd mary
cd ..
cd .a_hidden_folder_in_jane
mkdir .a_hidden_folder_in_jane
cd .a_hidden_folder_in_jane
cd ..
tree
tree -a

cd ..
cd john
ls
ls -a
tree
cd lil
mkdir lil
cd lil
cd ..
cd .a_hidden_folder_in_john
mkdir .a_hidden_folder_in_john
cd .a_hidden_folder_in_john
cd ..
tree
tree -a

cd ..
tree
tree -a
touch a_file_in_doe
touch .a_hidden_file_in_doe
ls
ls -a

cd jane
touch aka_jane_doe
touch .a_hidden_file_in_jane
ls -a
cd ..

cd john
touch aka_john_doe
touch .a_hidden_file_in_john
ls -a
cd ..
tree
tree -a

cd mary
tree -d
cd jane/mary
cd ../..

cd lil
tree -d
cd john/lil
cd ../..
tree

cd jane/mary
touch aka_mary_jane_doe
touch .a_hidden_file_in_mary
mkdir .a_hidden_folder_in_mary
ls -a
cd ../..

cd john/lil
touch aka_lil_john_doe
touch .a_hidden_file_in_lil
mkdir .a_hidden_folder_in_lil
ls -a
cd ../..
tree
tree -a

touch jane/child_of_doe
touch jane/mary/grandchild_of_doe
touch john/child_of_doe
touch john/lil/grandchild_of_doe
tree

cd jane
touch mary/child_of_jane
touch ../aka_parent_of_jane
touch ../john/aka_sibling_of_jane
touch ../john/lil/child_of_sibling_of_john
cd ../john/lil
mv child_of_sibling_of_john child_of_sibling_of_jane
cd ../..
tree

cd john
touch lil/child_of_john
touch ../aka_parent_of_john
touch ../jane/aka_sibling_of_john
touch ../jane/mary/child_of_sibling_of_jane
cd ../jane/mary
mv child_of_sibling_of_jane child_of_sibling_of_john
cd ../..
tree

cd jane/mary
touch ../aka_parent_of_mary
touch ../../aka_grandparent_of_mary
touch ../../john/aka_aunt_of_mary
cd ../../john
mv aka_aunt_of_mary aka_uncle_of_mary
cd ../jane/mary
touch ../../john/lil/cousin_of_mary
tree ../..

cd ../../john/lil
touch ../aka_parent_of_lil
touch ../../aka_grandparent_of_lil
touch ../../jane/aka_uncle_of_lil
cd ../../jane
mv aka_uncle_of_lil aka_aunt_of_lil
cd ../john/lil
touch ../../jane/mary/cousin_of_lil
tree -a ../../../doe

cd ../../..
ls -a doe
ls -a doe/jane
ls -a doe/jane/mary

cd doe/jane/mary
ls -a ../../john
ls -a ../../john/lil
tree ../../john/lil
tree ../../john

cd ../../john/lil
ls -a ../../jane/mary
tree ../../jane/mary
tree ../../jane
cd ../../..
tree doe -ad
tree -a doe
tree -af doe

rm doe
rm --recursive doe
cd doe
