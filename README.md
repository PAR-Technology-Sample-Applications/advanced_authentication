# Advanced Authentication Sample Application
A tool to illustrate the use of Advanced Authentication to authenticate users for Punchh Mobile and Online Ordering APIs

# How to Run the Advanced Authentication Sample Application

As a prerequisite, Docker must be installed on your computer. `git` must also be installed and configured on your computer. 

Now clone the repository into a folder under your home directory code folder `~/code`:

```
cd ~/code
git clone git@github.com:PAR-Technology-Sample-Applications/advance_authentication.git

```

After downloading the program files and decompressing them into the folder structure, go to the top of that file tree. e.g.  `~/code/dadvance_authentication` do the following:

```
cd ~/code/advanced_authentication

```


Then run the following two commands. The first one builds the container and the second one runs the program. 

Run one of the following commands to build the Docker image. 
```
docker build -t advance_authentication_sample_app -f Dockerfile .


```

Then run the following command to run the program. Be sure to read the output of the program. 

```
docker run -it --rm  -v $(pwd)/python/db/data:/app/python/db/data -e DBFILE=/app/python/db/data/aa_tool.db advance_authentication_sample_app 

```

If you don't want to rebuild the container every time you change the code, then run the container which bind-mounts
your current directory to /app as shown below (with the -v flag). This will take you into a bash command line 
within the container. You can edit the file in an IDE while you run the changes in that same container without
having to rebuild it. 

```
docker run -it -v $(pwd):/app --rm  -e DBFILE=/app/python/db/data/aa_tool.db advance_authentication_sample_app /bin/bash

# python app/python/cli.py

```

Once you are in the program, you are presented with a prompt. Type "help" to get a list of commands and further instructions. 

```
help
```

To get help for any command you can type `help <command>`. For example:
```
help create user
```

These commands will detail how to use the commands. 