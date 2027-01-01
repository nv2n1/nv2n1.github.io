---
title: "pg_enc(1)"
name: "pg_enc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_enc/"
description: "pg_enc – AES256 password encryption utility"
---

<p>pg_enc – AES256 password encryption utility</p> <h2>SYNOPSIS</h2>
<p>pg_enc [option...] -p</p><p>pg_enc [option...] password</p><h2>DESCRIPTION</h2>
<p><b>pg_enc</b> AES256 password encryption utility.</p> <h2>OPTIONS</h2>
<p><b>-k </b><b></b><i>KEY_FILE</i> <br/> <b>--key-file=</b><b></b><i>KEY_FILE</i></p>
<p>Set the path to the encryption key file. Default is the .pgpoolkey file located in the users home directory, which can be overridden by the environment variable <i>PGPOOLKEYFILE</i>.</p>
<p><b>-K </b><b></b><i>ENCRYPTION_KEY</i> <br/> <b>--enc-key=</b><b></b><i>ENCRYPTION_KEY</i></p>
<p>Encryption key to be used for encrypting database passwords.</p>
<p><b>-f </b><b></b><i>CONFIG_FILE</i> <br/> <b>--config-file=</b><b></b><i>CONFIG_FILE</i></p>
<p>Specifies the pgpool.conf file.</p>
<p><b>-i </b><b></b><i>INPUT_FILE</i> <br/> <b>--input-file=</b><b></b><i>INPUT_FILE</i></p>
<p>Specifies file containing username and password pairs.</p>
<p><b>-p</b> <br/> <b>--prompt</b></p>
<p>Prompt for database password using standard input.</p>
<p><b>-P</b> <br/> <b>--prompt-for-key</b></p>
<p>Prompt for encryption key using standard input.</p>
<p><b>-m</b> <br/> <b>--update-pass</b></p>
<p>Create encrypted password entry in the pool_passwd file.</p>
<p><b>-u </b><b></b><i>your_username</i> <br/> <b>--username=</b><b></b><i>your_username</i></p>
<p>Creates the pool_passwd entry for the database user called your_username.</p>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Prints the help for pg_enc.</p>

<p><br/>
<b>Note</b>
</p><p>If you are providing the password as an argument to pg_enc and the password contains a &quot;$&quot; character, you must escape it.</p>
<p>For example, if you want to use &quot;ABC$123&quot; as password,</p>
 <pre>pg_enc -m -f /path/to/pgpool.conf -u username ABC\$123
      </pre>  <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    pg_enc -p
    db password: [your password]
   </pre> <p>or</p>
 <pre>   ./pg_enc foo
   trying to read key from file /home/pgpool/.pgpoolkey
   jglid1QRgiCl/vfhHUDyVA==
   pool_passwd string: AESjglid1QRgiCl/vfhHUDyVA==
  </pre> <p>pg_enc can be used for pool_passwd passwords with:</p>
 <pre>    pg_enc -m -f /path/to/pgpool.conf -u username -p
    db password: [your password]
   </pre> <p>which will add an entry for username with the password given.</p>
<p>To avoid password prompt or password in command parameter, pg_enc can read user name:password pairs from file. It will add all user names and encrypted password to pool_passwd authentication file.</p>
 <pre>    $ cat users.txt
    username1:secretpassword1
    username2:secretpassword2
    $ pg_enc -m -f /path/to/pgpool.conf -i users.txt
    trying to read key from file /home/pgpool/.pgpoolkey
    trying to read user:password pairs from file users.text
    $ cat /path/to/pool_passwd
    username1:AESrx5QdpGyW/+4CB80KWtwhg==
    username2:AESUAdohy7nCUhWliRI9WiYQA==
   </pre>
