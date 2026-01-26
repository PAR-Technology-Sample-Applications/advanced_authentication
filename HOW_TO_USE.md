# How To Use The Advanced Authentication Sample Application

## Prerequisites

1. Install Docker on your computer. 
2. Download the code repository (either from git or a zip file). Note the full path of the repository and save it in a variable called REPOSITORY_ROOT (below)
3. Acquire the keys to use the application from your Punchh representative. 



## Application Keys

Acquire the keys required to run this application. Fill them in below. We have used placeholders to help you understand
how to use them. 

1. NAME:                     Biz1
2. DASHBOARD_URL:            https://dashboard_url.example.com
3. MOBILE PUNCHH_URL:        https://mobile_punchh_url.example.com
4. OO_PUNCHH_URL:            https://oo_punchh_url.example.com
5. PAR_IDENTITY_SERVICE_URL: https://id.example.com
6. PUNCHH_OAUTH_CLIENT_ID:   xxxxxxxxx_clientid_xxxxxxxxxxx
7. PUNCHH_OAUTH_SECRET:      xxxxxxxxx_secret___xxxxxxxxxxx
8. REPOSITORY_ROOT:          /Users/jgodse/code/repositories/devrel_advanced_auth_sample_app
9. DBFILE:                   /app/python/db/data/aa_tool.db

The REPOSITORY_ROOT is the full path to the root of the code repository. 
The DBFILE is the SQlite database file, which is stored as /app/python/db/data/aa_tool.db in the container but can also be found at REPOSITORY_ROOT/python/db/data/aa_tool.db (whih in this example would be `/Users/jgodse/code/repositories/devrel_advanced_auth_sample_app/python/db/data/aa_tool.db`). You won't see this file until you run the `initialize db` command. You can use any name for the SQLite database file. Also, you can browse the SQLite database using the sqlite3.exe command line tool. 


In addition, you'll need a working mobile phone with text messaging, and a working email address. These are required
to acquire the one-time-password (OTP) token. 

1. NAME        JohnDoe
2. PHONE:      6135551234
3. PHONE_EXT:  +1
4. EMAIL:      john.doe@my-example.com

Once you have this information, you will need to know the full path of the code repository on your local machine (REPOSITORY_ROOT above). For example
this location could be:

`/Users/jgodse/code/repositories/devrel_advanced_auth_sample_app`


A tool to illustrate the use of Advanced Authentication to authenticate users for Punchh Mobile and Online Ordering APIs

# How to Run the Advanced Authentication Sample Application

As a prerequisite, Docker must be installed on your computer. 

After cloning the repository, go to the top of that file tree. e.g.  `REPOSITORY_ROOT` (or  `/Users/jgodse/code/repositories/advanced_auth_sample_app` in my contrived answer


## Initialization and Setup

```
cd  /Users/jgodse/code/repositories/advanced_auth_sample_app

```


Then run the following two commands. The first one builds the container and the second one runs the program. 

Run one of the following commands to build the Docker image. 
```
docker build -t advance_authentication_sample_app -f Dockerfile .


```

Then run the following command to run the program. (The example values for the root directory are plugged in)

```

cd ~/code/advance_auth_sample_app
docker run -it --rm -v $(pwd):/app -e DBFILE=/app/python/db/data/aa_tool.db advance_authentication_sample_app /usr/local/bin/python /app/python/cli.py

```

Once you are in the application, you'll need to initialize the database file if it hasn't yet been initialized. 
```
initialize db
```

Then you'll need to setup a Punchh business. (The example values from the information at the top of this page are plugged in)

```
create punchh business name=Biz1 dashboard_url=https://dashboard_url.example.com mobile_punchh_url=https://mobile_punchh_url.example.com oo_punchh_url=https://oo_punchh_url.example.com par_identity_service_url=https://id.example.com punchh_oauth_client_id=xxxxxxxxx_clientid_xxxxxxxxxxx punchh_oauth_secret=xxxxxxxxx_secret___xxxxxxxxxxx 

```

If you have been given access to more Punchh businesses, you can configure them in a similar way. 


After this you will want to create a user with a working phone number for one of your Punchh businesses. Email addresses and phone numbers are unique across Punchh businesses, so you can use the same name, email, and phone information on other businesses. 

```
create user name=JohnDoe punchh_business_name=Biz1 email=john.doe@my-example.com phone_ext="+1" phone=6135551234 
```

You can list and show the Punchh business and user with the following commands. As these are  read-only commands, you can use them any time. These examples use the names Biz1 and JohnDoe that were previously configured. 

```
list punchh businesses
show punchh business name=Biz1
list users
show user where_name=JohnDoe where_punchh_business_name=Biz1
```



## Using the Advanced Authentication features
This section shows how to use commands. to exercise the APIs. 


### Email OTP

Run the command to get an OTP via email. 
```
get email otp to login where_name=JohnDoe where_punchh_business_name=Biz1
```

This will cause an OTP to be sent to the email address john.doe@my-example.com . Login and retrieve the token. Suppose that the token retrieved has a value of 789188. Then run the following command to validate the token:

```
verify email otp to login where_name=JohnDoe where_punchh_business_name=Biz1 otp_token=789188

```

At this point the user JohnDoe is logged in. You can run any of the following commands to test the APIs. (The first one tests the Online Ordering API, while the second one tests the Mobile API):
```
fetch oo user balance where_name=JohnDoe where_punchh_business_name=Biz1
fetch mobile user balance where_name=JohnDoe where_punchh_business_name=Biz1
```

You can wait 2 hours for the tokens to expire and try to run the commands above again, and they will fail. But fail or not, you can refresh the tokens by running:
```
show user where_name=JohnDoe where_punchh_business_name=Biz1
refresh token where_name=JohnDoe where_punchh_business_name=Biz1
show user where_name=JohnDoe where_punchh_business_name=Biz1
```

You'll notice that the tokens displayed in the `show user` command have changed. 

After that you can run the commands to fetch user balances using online ordering (OO) or mobile APIs:
```
fetch oo user balance where_name=JohnDoe where_punchh_business_name=Biz1
fetch mobile user balance where_name=JohnDoe where_punchh_business_name=Biz1
```


### Phone OTP

This is almost the same as above, except the first command to get the OTP looks like this:

```
get phone otp to login where_name=JohnDoe where_punchh_business_name=Biz1
```

This will cause an OTP to be sent to the phone +16135551234 . Retrieve the token. Suppose that the token retrieved has a value of 789188. 
The rest of the sequence is the same as for email, but is documented below. 

Then run the following command to validate the token:

Then run the following command to validate the token:

```
verify phone otp to login where_name=JohnDoe where_punchh_business_name=Biz1 otp_token=789188

```

At this point the user JohnDoe is logged in. You can run any of the following commands to test the APIs:
```
fetch oo user balance where_name=JohnDoe where_punchh_business_name=Biz1
fetch mobile user balance where_name=JohnDoe where_punchh_business_name=Biz1
```

You can wait 2 hours for the tokens to expire and try to run the commands above again, and they will fail. But fail or not, you can refresh the tokens by running:
```
show user where_name=JohnDoe where_punchh_business_name=Biz1
refresh token where_name=JohnDoe where_punchh_business_name=Biz1
show user where_name=JohnDoe where_punchh_business_name=Biz1
```

You'll notice that the tokens displayed in the `show user` command have changed. 

After that you can run the commands to fetch user balances using online ordering (OO) or mobile APIs:
```
fetch oo user balance where_name=JohnDoe where_punchh_business_name=Biz1
fetch mobile user balance where_name=JohnDoe where_punchh_business_name=Biz1
```

There is a script called `initial_success_script_template.txt` at the top of this repository. Copy this file elsewhere and then you can fill in business and user information, including keys and secrets, and then run the commands in the script.

# Future Work
Once you can login using Advanced Authentication (email or phone), you can call any Punchh Mobile or Online Ordering API to do various things. This sample application doesn't do that, but if you explore the code and the API reference documents, you can learn to code any Punchh Mobile or Online Ordering API call. 

