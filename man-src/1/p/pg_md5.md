---
title: "pg_md5(1)"
name: "pg_md5"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_md5/"
description: "pg_md5 – produces encrypted password in md5"
---

<p>pg_md5 – produces encrypted password in md5</p> <h2>SYNOPSIS</h2>
<p>pg_md5 [option...] -p</p><p>pg_md5 [option...] password</p><h2>DESCRIPTION</h2>
<p><b>pg_md5</b> produces encrypted password in md5.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <br/> <b>--prompt</b></p>
<p>Prompt password using standard input.</p>
<p><b>-m</b> <br/> <b>--md5auth</b></p>
<p>Produce md5 authentication password to authentication file pool_passwd.</p>
<p><b>-u </b><b></b><i>your_username</i> <br/> <b>--username=</b><b></b><i>your_username</i></p>
<p>When producing a md5 authentication password, create the pool_passwd entry for your_username.</p>
<p><b>-f </b><b></b><i>config_file</i> <br/> <b>--config-file=</b><b></b><i>config_file</i></p>
<p>Specify the path to the pgpool.conf configuration file.</p>
<p><b>-i </b><b></b><i>input_file</i> <br/> <b>--input-file=</b><b></b><i>input_file</i></p>
<p>Specifies file containing user name and password pairs.</p> <h2>EXAMPLE</h2>
<p>The following are examples to encrypt your password into md5 hash format for pcp.conf.</p>
 <pre>$ pg_md5 -p
password: [your password]
   </pre> <p>or</p>
 <pre>$ pg_md5 [your password]
acbd18db4cc2f85cedef654fccc4a4d8
  </pre> <p>pg_md5 can also be used for adding an entry of user name and md5 encrypted password to pool_passwd authentication file.</p>
 <pre>$ pg_md5 -m -f /path/to/pgpool.conf -u username -p
password: [your password]
$ cat /path/to/pool_passwd 
username:md55a231fcdb710d73268c4f44283487ba2
    </pre> <p>To avoid password prompt or password in command parameter, pg_md5 can read user name:password pairs from file. It will add all user names and md5 hashed password to pool_passwd authentication file.</p>
 <pre>$ cat users.txt
username1:secretpassword1
username2:secretpassword2
$ pg_md5 -m -f /path/to/pgpool.conf -i users.txt
trying to read username:password pairs from file users.txt
$ cat /path/to/pool_passwd
username1:md533314126ba0b187df1e37f5ce6a489a8
username2:md58ae92c6e1d6a48d80e2583fe715e2b36
    </pre> <p>To just display the md5 hashed string, not adding an entry to pool_passwd, pass a string concatenating password and user name. For example, if password is &quot;password&quot; and user name is &quot;user&quot;, the output would be:</p>
 <pre>$ pg_md5 passworduser
4d45974e13472b5a0be3533de4666414
     </pre> <p>Please note that the actual entry to be inserted into pool_passwd should have &quot;md5&quot; on top of the result string. That is: &quot;md54d45974e13472b5a0be3533de4666414&quot;.</p>
