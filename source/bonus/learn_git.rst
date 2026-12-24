.. meta::
  :description: Bonus beginner git tutorial for Pumping Python — install git on Linux/WSL, Windows without WSL, and Mac (Xcode Command Line Tools if git is missing); git help; git init a GitHub repo named PROJECT_NAME; git add, commit, status, diff, log, push to origin main; .gitignore so private_directory and private_file stay private; branches (git branch, checkout, checkout -b, --move, --delete); merge and merge --no-ff; annotated tags and git push --tags. First git commit --all fails until README.md is added. Companion script learnGit.sh. Part of Jacob Itegboje's Pumping Python series.
  :keywords: Jacob Itegboje, Pumping Python, learn git, git init, git add, git commit, git status, git diff, git log, git push, git branch, git checkout, git merge, git tag, git remote, .gitignore, GitHub origin, git help, how to install git, WSL git, Windows git, Mac git, git commit --amend, annotated tag, learnGit.sh

.. include:: ../links.rst

.. _Excel Spreadsheet: https://grokipedia.com/page/Microsoft_Excel
.. _Word Document: https://grokipedia.com/page/Microsoft_Word
.. _make directories: mkdir_
.. _change directories: cd_
.. _Get-ChildItem: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-7.6
.. _Xcode Command Line Tools: https://developer.apple.com/xcode/resources/
.. _clear program: https://man7.org/linux/man-pages/man1/clear.1.html
.. _nano: https://linux.die.net/man/1/nano


#################################################################################
BONUS: learn git
#################################################################################

This exercise shows how to use git_ which is a program_ that keeps track of changes I make in a codebase.

----

*********************************************************************************
requirements
*********************************************************************************

* I type this in a terminal_ to make sure git_ is installed

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git

  * If it is not installed on the computer, the terminal_ is my friend, and shows

    .. tab-set::
      :sync-group: os

      .. tab-item:: WSL/Linux/Mac
        :sync: unix

        .. code-block:: python

          git: command not found

      .. tab-item:: no WSL
        :sync: no_wsl

        .. code-block:: python

          git: The term 'git' is not recognized as a name of a cmdlet,
          function, script file, or executable program.
          Check the spelling of the name, or if a path was included,
          verify that the path is correct and try again.

    see :ref:`how to install git` to install git_

  * If it is installed on the computer, the terminal_ shows the manual for git_ so I know how to use it

----

********************************************************************************************
how to install git
********************************************************************************************

.. tab-set::
  :sync-group: os

  .. tab-item:: WSL/Linux
    :sync: unix

    .. attention:: Do this only if you are using Linux_ or `Windows Subsystem for Linux`_ and git_ is not installed.

    * update the `linux package manager`_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        sudo apt update

    * I always do a full upgrade (you do not have to)

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        sudo apt full-upgrade --yes

    * type this in the terminal_ to install git_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        sudo apt install git

  .. tab-item:: Mac
    :sync: unix

    .. attention:: git_ is often already on MacOS_ after `Xcode Command Line Tools`_. If ``git`` is not found, install those tools, then type ``git`` again.

  .. tab-item:: no WSL
    :sync: no_wsl

    .. attention:: Do this only if you are using Windows_ and could not install `Windows Subsystem for Linux`_

    `download and install git`_

:ref:`Click here to see what directory I am in<how to see what directory I am in>`

----

********************************************************************************************
how to use Git
********************************************************************************************

* type the following commands in a terminal_ reading the output from each one

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git help
    git help --all

  this shows a long help menu for every thing you can do with git_. Scroll through until the end or use :kbd:`q` on your keyboard at any time to exit.

* type this to see the git_ concept guides which help you learn more

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git help --guides

* type the following to see help on specific git_ command, you can scroll through the manual page to read more, and use :kbd:`q` to exit it at any time

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-9

    git help attributes
    git help everyday
    git help glossary
    git help ignore
    git help modules
    git help revisions
    git help tutorial
    git help workflows

* here is another way to get help on a command, use :kbd:`q` to exit it at any time

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-8

    git help init
    git init --help
    git help add
    git add --help
    git help commit
    git commit --help
    git help status
    git status --help

* use the `clear program`_ or :kbd:`ctrl+l` on the keyboard, to clear the terminal_ screen anytime you want

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    clear

----

********************************************************************************************
how to setup remote access
********************************************************************************************

You only need to do this the first time you want to setup a connection from the computer to your remote git host account

* Create a :ref:`variable<what is a variable?>` for your email address

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        EMAIL_ADDRESS="your_email@domain.com"

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        $EMAIL_ADDRESS="your_email@domain.com"

  where ``your_email@domain.com`` is whatever email address you want to use

* make a :ref:`variable<what is a variable?>` for your username

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        USERNAME="your_username"

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        $GIT_USERNAME="your_username"

  where ``your_username`` is whatever you want or use with the remote host

* Create an SSH Key to use to authenticate your connection

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    ssh-keygen -t rsa -C $EMAIL_ADDRESS

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Enter file in which to save the key (.../.ssh/id_rsa):

  enter a path if you want something different or use :kbd:`Enter` on the keyboard to accept the default, the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Enter passphrase for ".../.ssh/id_rsa" (empty for no passphrase):

  use :kbd:`Enter` on the keyboard to accept the default, the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Enter same passphrase again:

  use :kbd:`Enter` on the keyboard to accept the default, the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    The key fingerprint is:
    SHA256:... $EMAIL_ADDRESS
    The key's randomart image is:
    +---[RSA 3072]----+
    |       ...       |
    +----[SHA256]-----+

* show the contents of the public Key

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cat .../.ssh/id_rsa.pub

  .. note:: the filepath will be different, use the one given from the sshkeygen step above

* copy the contents of the public key from ``ssh-rsa`` to your email address
* in a web browser, go to

  - https://github.com or
  - https://gitlab.com or
  - https://bitbucket.com or any git based repository host

* create/login to Account
* go to Profile
  - Settings
  - Security/Authentication
  - SSH and GPG Keys
* create New SSH key
* give a title for the key
* paste the public key you copied from the earlier step
* click Add the key

* go back to the terminal to test the key authenticates the connection

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    ssh -T git@github.com

  if the terminal_ shows

  .. code-block:: none
    :caption: terminal

    Hi $GIT_USERNAME You've successfully authenticated,
    but GitHub does not provide shell access.

  you have successfully set up SSH authentication with your remote host.

* view your current git_ configuration

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cat ~/.gitconfig

* update the global git_ configuration with your information

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1-3

    git config --global user.name $GIT_USERNAME
    git config --global user.email $EMAIL_ADDRESS
    git config --global color.ui true

* view your current git_ configuration again, to see what changed

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cat ~/.gitconfig

----

********************************************************************************************
how to create a new repository
********************************************************************************************

``project_name`` is the name of the project in this example, you can use any name you want

* in a web browser, go to

  - https://github.com or
  - https://gitlab.com or
  - https://bitbucket.com or any git based repository host

* Start A Project/Create a repository named ``project_name``
* go back to the terminal_, and make a :ref:`variable<what is a variable?>` for the name of the project

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        PROJECT_NAME=project_name

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: shell
        :caption: terminal
        :emphasize-lines: 1

        $PROJECT_NAME=project_name

* use git_ to initialize a directory_ for the project

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    git init --object-format=sha256 $PROJECT_NAME

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Initialized empty Git repository in
    .../project_name/.git/

  it ran ``mkdir $PROJECT_NAME`` amongst other things

* `change directory`_ to the project to work in it

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    cd $PROJECT_NAME

* see what is in the directory_

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1-2

    ls
    ls -a

* create a ``README.md`` file_ which usually contains a description of the project. This is the first thing anyone sees when they read the repository in a browser

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    echo "# $PROJECT_NAME" > README.md

* check the current status of the project

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    git status

  the terminal shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3, 6

    On branch main

    No commits yet

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            README.md

    nothing added to commit but untracked files present
    (use "git add" to track)

----

********************************************************************************************
how to commit
********************************************************************************************

A commit message is a note you add about the recorded change(s)

* type these commands in the terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git diff

  it shows nothing, because there are no changes yet. use :kbd:`q` on the keyboard to exit

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git diff --cached

  it shows nothing, because there are no changes yet. use :kbd:`q` on the keyboard to exit

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git diff HEAD

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    fatal: ambiguous argument 'HEAD':
    unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    "I cannot commit since I have not told git to track anything yet"

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 3

    On branch main

    Initial commit

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            README.md

    nothing added to commit but untracked files present
    (use "git add" to track)

* type these commands to see what git_ has logged so far

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-4

    git log
    git log --oneline
    git log --merges
    git log --graph

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    fatal: your current branch 'main'
           does not have any commits yet

* add ``README.md`` to git_ for tracking, then try a commit message again

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git add README.md
    git commit --all --message "make my first commit"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    [main (root-commit) 01234a5] make my first commit
     1 file changed, 1 insertion(+)
     create mode 100644 README.md

* take a look at what is in the directory

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-4

    ls
    ls -a
    cd .git
    tree

* look at what is in the ``description`` file_ in the ``.git`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cat description

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Unnamed repository;
    edit this file 'description' to name the repository

* change the contents of the file_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    echo "$PROJECT_NAME; a git repository" > description

  then check its contents again

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cat description

* go back to the parent directory_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    cd ..
    clear

* add the remote repository so git_ knows where you want to store your changes remotely

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1-3

    git remote add origin\
    git@github.com:$GIT_USERNAME/$PROJECT_NAME.git
    git remote --verbose

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    origin  git@github.com:$GIT_USERNAME/$PROJECT_NAME (fetch)
    origin  git@github.com:$GIT_USERNAME/$PROJECT_NAME (push)

  where

  - ``$GIT_USERNAME`` is your git_ username
  - ``github.com`` is your remote host address

* push the changes to the remote repository

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git push --set-upstream origin main

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Enumerating objects: 3, done.
    Counting objects: 100% (3/3), done.
    Writing objects: 100% (3/3), ABC bytes | DEF.00 KiB/s, done.
    Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
    To github.com:$GIT_USERNAME/$PROJECT_NAME.git
     * [new branch]      main -> main
    branch 'main' set up to track 'origin/main'.

----

********************************************************************************************
how to keep files and folders away from git
********************************************************************************************

* show the contents of the ``.gitignore`` file

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    clear
    cat .gitignore

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    cat: .gitignore: No such file or directory

* show the contents of the directory_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    ls -a
    ls

* make a directory_ you want to keep out of git_ tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-8

    mkdir private_directory
    ls
    echo "private_directory/" > .gitignore
    cat .gitignore
    ls -a
    touch private_file.extension
    echo "private_file.extension" >> .gitignore
    cat .gitignore

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    private_directory/
    private_file.extension

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    ls
    ls -a
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 6, 8

    On branch main
    Your branch is up to date with 'origin/main'.

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            .gitignore

    nothing added to commit but untracked files present
    (use "git add" to track)

* add ``.gitignore`` to git_ tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .gitignore

* check what has changed since the last git commit

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git diff
    git diff --cached
    git diff HEAD

* commit the new changes

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    "add .gitignore to not track given files/folders"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 4, 6, 8-9

    On branch main
    Your branch is up to date with 'origin/main'.

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            .gitignore

    nothing added to commit but untracked files present
    (use "git add" to track)

* check git_ logs

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git log

  the terminal_ shows

  .. code-block:: shell
    :caption: editor
    :emphasize-lines: 5

    commit ... (HEAD -> main, origin/main, origin/HEAD)
    Author: $GIT_USERNAME <$EMAIL_ADDRESS>
    Date:   DAY_OF_WEEK MONTH DATE HH:MM:SS YEAR +0000

        make my first commit

  use :kbd:`q` on the keyboard to exit.

* show one line for each log item

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git log --oneline

  the terminal_ shows

  .. code-block:: shell

    ... (HEAD -> main, origin/main, origin/HEAD) make my first commit

  there are more options with git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log --merges
    git log --graph
    git status

* try to add the new directory_ and file_ listed in ``.gitignore``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git add private_directory/
    git add private_file.extension

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    The following paths are ignored by one of your .gitignore files:
    private_directory
    hint: Use -f if you really want to add them.
    hint: Disable this message with "git config set advice.addIgnoredfile false"

  git_ cannot add them the way it did ``README.md``, because they are in the ``.gitignore`` file_. git_ cannot track them.

* try to push changes to the remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git status
    git push

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Everything up-to-date

  because there are no recorded changes in the local repository that are not in the remote, even though the local has a file_ and directory_ that are not in the remote

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-5

    git status
    git log
    git log --oneline
    git log --merges
    git log --graph

* show the contents of the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    ls

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    private_directory  private_file.extension
    README.md

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    tree

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    .
    ├── private_directory
    ├── private_file.extension
    └── README.md

* show the hidden files_ and folders_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    ls -a

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    .           private_directory
    ..          private_file.extension
    .git        README.md
    .gitignore

* add ``.gitignore`` for git_ to track, then commit

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git add .gitignore
    git commit --all --message "add .gitignore"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    [main ...] add .gitignore
     1 file changed, 2 insertions(+)
     create mode 100644 .gitignore

* push the changes to the remote repository

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

  the terminal_ shows

  .. code-block:: pytshellhon
    :caption: terminal

    Enumerating objects: 4, done.
    Counting objects: 100% (4/4), done.
    Delta compression using up to 7 threads
    Compressing objects: 100% (2/2), done.
    Writing objects: 100% (3/3), ABC bytes | DEF.00 KiB/s, done.
    Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
    To github.com:$GIT_USERNAME/$PROJECT_NAME.git
       a1bcd23..45e6781  main -> main

----

********************************************************************************************
more with files and folders
********************************************************************************************

* add folders_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2
    :emphasize-text: { }

    clear
    mkdir -p doe/{jane/mary,john/lil,}

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    tree

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    .
    ├── doe
    │   ├── jane
    │   │   └── mary
    │   └── john
    │       └── lil
    ├── private_directory
    ├── private_file.extension
    └── README.md

* add a hidden folder_ and file_

  .. code-block:: python
    :caption: terminal

    cd doe
    mkdir .a_hidden_folder_in_doe
    touch .a_hidden_file_in_doe

* add a file_ with text

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-5

    echo "aka_grandparent_of_lil
    aka_grandparent_of_mary
    aka_parent_of_jane
    aka_parent_of_john
    " > a_file_in_doe

* add the folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd ..
    git add doe
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 6-7

    On branch main
    Your branch is up to date with 'origin/main'.

    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
            new file:   doe/.a_hidden_file_in_doe
            new file:   doe/a_file_in_doe

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message "add doe"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3-4

    [main ...] add doe
     2 files changed, 5 insertions(+)
     create mode 100644 doe/.a_hidden_file_in_doe
     create mode 100644 doe/a_file_in_doe

  how come ``.a_hidden_folder_in_doe`` does not show in what git_ is tracking?

* push to remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Enumerating objects: 6, done.
    Counting objects: 100% (6/6), done.
    Delta compression using up to 7 threads
    Compressing objects: 100% (4/4), done.
    Writing objects: 100% (5/5), ABC bytes | DEF.00 KiB/s, done.
    Total 5 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
    To github.com:$GIT_USERNAME/$PROJECT_NAME.git
       23e4567..812f3ab  main -> main

* check git_ status

  .. code-block:: python
    :caption: terminal

    On branch main
    Your branch is up to date with 'origin/main'.

    nothing to commit, working tree clean

----

* add a hidden folder_ and file_ in ``jane``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd doe/jane
    mkdir .a_hidden_folder_in_jane
    touch .a_hidden_file_in_jane

* add a file_ with text in ``jane``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    echo "aka_uncle_of_lil
    aka_jane_doe
    aka_parent_of_mary
    aka_sibling_of_john
    child_of_doe
    " > a_file_in_jane

* add the folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd ..
    git status
    git add jane

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
            new file:   jane/.a_hidden_file_in_jane
            new file:   jane/a_file_in_jane

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message "add jane"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    [main ...] add jane
     2 files changed, 6 insertions(+)
     create mode 100644 doe/jane/.a_hidden_file_in_jane
     create mode 100644 doe/jane/a_file_in_jane

* push to remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log
    git log --oneline
    git log --graph

----

* add a hidden folder_ and file_ in ``mary``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd jane/mary
    mkdir .a_hidden_folder_in_mary
    touch .a_hidden_file_in_mary

* add a file_ with text in ``mary``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    echo "aka_mary_jane_doe
    child_of_jane
    child_of_sibling_of_john
    cousin_of_lil
    grandchild_of_doe
    " > a_file_in_mary

* add the folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd ../../..
    git add doe
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
            new file:   doe/jane/mary/.a_hidden_file_in_mary
            new file:   doe/jane/mary/a_file_in_mary

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message "add mary"

* push to remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log
    git log --oneline
    git log --graph

----

********************************************************************************************
what happens when I make a mistake in a commit?
********************************************************************************************

* add a hidden folder_ and file_ in ``john``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd doe/john
    mkdir .a_hidden_folder_in_john
    touch .a_hidden_file_in_john

* add a file_ with text in ``john``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    echo "aka_john_doe
    aka_parent_of_lil
    aka_sibling_of_jane
    aka_aunt_of_mary
    child_of_doe
    " > a_file_in_john

* add the folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd ..
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            john/

    nothing added to commit but untracked files present
    (use "git add" to track)

* add the folder_ and its contents for git_ to track

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git add .
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
            new file:   john/.a_hidden_file_in_john
            new file:   john/a_file_in_john

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message "add joe"

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log
    git log --oneline
    git log --graph

* change the commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --amend -m "add john"

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log
    git log --oneline
    git log --graph

* push to remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

----

* add a hidden folder_ and file_ in ``lil``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    cd john/lil
    mkdir .a_hidden_folder_in_lil
    touch .a_hidden_file_in_lil

* add a file_ with text in ``lil``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    echo "aka_lil_john_doe
    child_of_john
    child_of_sibling_of_jane
    cousin_of_mary
    grandchild_of_doe
    " > a_file_in_lil

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3

    Untracked files:
      (use "git add <file>..." to include in what will be committed)
            ./

    nothing added to commit but untracked files present
    (use "git add" to track)

* add the folder_ and its contents for git_ to track

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git add .
    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3-4

    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
            new file:   .a_hidden_file_in_lil
            new file:   a_file_in_lil

* add a commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message "add smith"

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git log
    git log --oneline
    git log --graph

* change the commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --amend -m "add lil"

* push to remote

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

* check git_ log

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-4

    git log
    git log --graph
    git log --oneline
    clear

----

********************************************************************************************
branching
********************************************************************************************

A branch can be thought of as a copy of the repo where I can test ideas safely without the fear of destroying the original, at least until I merge the changes in the branch into the original

* `change directory`_ back to the root of the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    cd ../../..
    git status

* show all the branches of the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch
    git branch --all

  the terminal_ shows

  .. code-block:: python
    :caption: editor
    :emphasize-lines: 1

    * main
      remotes/origin/HEAD -> origin/main
      remotes/origin/main

  currently on ``main`` branch. Use :kbd:`q` on the keyboard to go back to the terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git branch --verbose
    git branch -vv

  the terminal_ shows

  .. code-block:: python
    :caption: editor

    * main cf4d837 [origin/main] add lil

* make a new branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch a_new_branch
    git branch

  .. code-block:: python
    :caption: editor

      a_new_branch
    * main

  currently on ``main`` branch. Use :kbd:`q` on the keyboard to go back to the terminal_

* delete ``a_new_branch``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch --delete a_new_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Deleted branch a_new_branch (was cd1e234)

* make another branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    git branch
    git branch an_old_branch_name
    git branch --all
    git branch --move an_old_branch_name a_new_branch_name
    git branch --all
    git branch --verbose
    git branch -vv

  the terminal_ shows

  .. code-block:: python
    :caption: editor

      a_new_branch_name cf4d837 add lil
    * main              cf4d837 [origin/main] add lil

  there is no difference between the original (``main``) and the branch (``a_new_branch_name``) except their names

* make another branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch a_branch
    git branch --all

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3

      a_branch
      a_new_branch_name
    * main
      remotes/origin/HEAD -> origin/main
      remotes/origin/main

  still in ``main`` branch.

* switch to a branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git checkout a_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Switched to branch 'a_branch'

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git branch --all

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    * a_branch
      a_new_branch_name
      main
      remotes/origin/HEAD -> origin/main
      remotes/origin/main

  no longer in ``main`` now in ``a_branch``.

* check git_ status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-text: a_branch

    On branch a_branch
    nothing to commit, working tree clean

* switch back to ``main``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git checkout main
    git status
    git branch --all

* switch to another branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git checkout a_new_branch_name
    git branch --all
    git status

* make a new branch and switch to it with one command

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git checkout -b a_new_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Switched to a new branch 'a_new_branch'

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch --all
    git status

* switch back to ``main`` then make and switch to ``a_dead_branch``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-5

    git checkout main
    git checkout -b a_dead_branch
    git branch --all
    git status
    git checkout main

* delete ``a_dead_branch``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch --delete --force a_dead_branch
    git branch --all

  ``a_dead_branch`` is no longer in the list of branches.

* make more branches

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-7

    git status
    git branch --all
    git branch branch_1
    git branch branch_2
    git branch branch_3
    git branch branch_n
    git branch --all

  the terminal_ shows

  .. code-block:: python
    :caption: editor
    :emphasize-lines: 4-7

      a_branch
      a_new_branch
      a_new_branch_name
      branch_1
      branch_2
      branch_3
      branch_n
    * main
      remotes/origin/HEAD -> origin/main
      remotes/origin/main

  use :kbd:`q` on the keyboard to go back to the terminal_

* push the local branches to the remote host

  .. code-block:: python
    :caption: terminal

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

----

********************************************************************************************
how to merge changes
********************************************************************************************

* switch to a branch then make changes in it

  .. code-block:: python
    :caption: terminal_
    :emphasize-lines: 1

    git checkout -b a_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal_

    fatal: a branch named 'a_branch' already exists

  .. code-block:: python
    :caption: terminal_
    :emphasize-lines: 1

    git checkout a_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Switched to branch 'a_branch'

* change text in ``a_file_in_jane``

  .. code-block:: python
    :caption: terminal_
    :emphasize-lines: 1-7

    cd doe/jane
    echo "aka_aunt_of_lil
    aka_jane_doe
    aka_parent_of_mary
    aka_sibling_of_john
    child_of_doe
    " > a_file_in_jane

* change text in ``a_file_in_john``

  .. code-block:: python
    :caption: terminal_
    :emphasize-lines: 1-7

    cd ../john
    echo "aka_john_doe
    aka_parent_of_lil
    aka_sibling_of_jane
    aka_uncle_of_mary
    child_of_doe
    " > a_file_in_john

* check git status

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git status

  the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 4-5

    Changes not staged for commit:
      (use "git add <file>..." to update what will be committed)
      (use "git restore <file>..." to discard changes in working directory)
            modified:   ../jane/a_file_in_jane
            modified:   a_file_in_john

* commit the changes

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    "update jane and john"

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    [a_branch ...] update jane and john
     2 files changed, 2 insertions(+), 2 deletions(-)

* use git_ diff to see the changes

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git diff origin/a_branch
    git diff origin a_branch

  the terminal_ shows

  .. code-block:: python
    :caption: editor
    :emphasize-lines: 6-7

    diff --git a/doe/jane/a_file_in_jane b/doe/jane/a_file_in_jane
    index ... 100644
    --- a/doe/jane/a_file_in_jane
    +++ b/doe/jane/a_file_in_jane
    @@ -2,5 +2,5 @@
    -aka_uncle_of_lil
    +aka_aunt_of_lil
     aka_jane_doe
     aka_parent_of_mary
     aka_sibling_of_john
     child_of_doe

  .. code-block:: python
    :caption: editor
    :emphasize-lines: 9-10

    diff --git a/doe/john/a_file_in_john b/doe/john/a_file_in_john
    index ... 100644
    --- a/doe/john/a_file_in_john
    +++ b/doe/john/a_file_in_john
    @@ -2,5 +2,5 @@
     aka_john_doe
     aka_parent_of_lil
     aka_sibling_of_jane
    -aka_aunt_of_mary
    +aka_uncle_of_mary
     child_of_doe

  use :kbd:`q` on the keyboard to go back to the terminal_

* push the changes of ``a_branch`` to the remote host

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git push origin a_branch

* use git_ diff to see the changes

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: -5

    git diff
    git diff main
    git checkout main
    git diff origin/main
    git diff a_branch

* merge ``a_branch`` into ``main`` so it gets the changes I was testing

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git merge a_branch

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    Updating ...
    Fast-forward
     doe/jane/a_file_in_jane | 2 +-
     doe/john/a_file_in_john | 2 +-
     2 files changed, 2 insertions(+), 2 deletions(-)

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git diff
    git diff a_branch
    git diff origin/main

  local ``main`` is now different from remote ``main``

* push changes to the remote host

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git status
    git push origin main
    git status
    git diff
    git diff a_branch

  there is no difference between ``a_branch`` and ``main`` after the merge.

* make a new branch and switch to it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-11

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

  the terminal_ shows

  .. code-block:: python
    :caption: editor

    diff --git a/new_feature.extension b/new_feature.extension
    new file mode 100644
    index 0000000..a1b2c34
    --- /dev/null
    +++ b/new_feature.extension
    @@ -0,0 +1 @@
    +I had a genius idea and tested it in new_feature

  use :kbd:`q` to go back to the terminal_

* push the changes to the remote host

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git diff remotes/origin/new_feature
    git push origin new_feature

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

     * [new branch]      new_feature -> new_feature

* switch to ``main`` branch then merge ``new_feature`` branch into it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-10

    git checkout main
    git merge --no-ff new_feature

  the editor opens

  .. code-block:: python
    :caption: editor

    Merge branch 'new_feature'
    # Please enter a commit message
    # to explain why this merge is necessary,
    # especially if it merges an updated upstream into a topic branch.
    #
    # Lines starting with '#' will be ignored,
    # and an empty message aborts the commit.

* change the text

  .. code-block:: python
    :caption: editor
    :emphasize-lines: 1

    test genius idea
    # Please enter a commit message to explain why this merge is necessary,

  save the file_ and exit, or use :kbd:`:+w+q` if the editor is vim

* use git_ diff

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-3

    git diff
    git diff new_feature
    git diff remotes/origin/main

  the changes are on the local machine, not the remote host

* push the changes to the remote host

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git status
    git push

* look at the logs

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git log
    git log --oneline

  the terminal_ shows

  .. code-block:: python
    :caption: editor

    ....... (HEAD -> main, origin/main, origin/HEAD) test genius idea
    ....... (origin/new_feature, new_feature) test genius idea
    ....... (origin/a_branch, a_branch) update jane and john
    ....... (origin/branch_n,
             origin/branch_3,
             origin/branch_2,
             origin/branch_1,
             origin/a_new_branch,
             branch_n, branch_3,
             branch_2, branch_1,
             a_new_branch_name,
             a_new_branch) add lil
    ....... add john
    ....... add mary
    ....... add jane
    ....... add doe
    ....... add .gitignore
    ....... make my first commit

  use :kbd:`q` on the keyboard to go back to the terminal_

* see logs about merges

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git log --merges

  use :kbd:`q` on the keyboard to go back to the terminal_

* see changes as a diagram that shows branching and merging

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git log --graph

  use :kbd:`q` on the keyboard to go back to the terminal_

* delete ``new_feature`` branch

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git branch --delete --force new_feature
    clear

----

*************************************************************************************
review
*************************************************************************************

I ran these commands to keep track of changes in a project

* git_ to start a repository, add files_, commit, push, branch, merge, see logs and status
* mkdir_ to `make directories`_
* cd_ to `change directories`_
* touch_ to make empty files_
* tree_ to show the relationships between directories_

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<learnGit.sh>`


----

*****************************************************************************************
what is next?
*****************************************************************************************

I know

* :ref:`how to install git`
* :ref:`how to use Git`
* :ref:`how to create a new repository`
* :ref:`how to keep files And folders private`
* :ref:`how to add files and folders for git to track`
* :ref:`how to manage branches`
* :ref:`how to merge changes`
* :ref:`how to use tags`

:ref:`Would you like to see the conventions in the book?<conventions>`

----

*********************************************************************************
rate pumping python
*********************************************************************************

If this has been a 7 star experience for you, please `CLICK HERE to leave a 5 star review of pumping python`_. It helps other people get into the book too.

----

.. raw:: html

  <!-- TrustBox widget - Review Collector -->
  <div class="trustpilot-widget" data-locale="en-US" data-template-id="56278e9abfbbba0bdcd568bc" data-businessunit-id="69141d0f0902d6a2a1b2436b" data-style-height="52px" data-style-width="100%" data-token="5db17dde-bcdc-460f-81f3-d8ab689b6e4d">
    <a href="https://www.trustpilot.com/review/pumpingpython.com" target="_blank" rel="noopener">CLICK HERE to leave a 5 star review of pumping python, if this has been a 7 star experience for you</a>
  </div>
  <!-- End TrustBox widget -->
