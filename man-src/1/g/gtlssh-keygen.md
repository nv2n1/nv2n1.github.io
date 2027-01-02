---
title: "gtlssh-keygen(1)"
name: "gtlssh-keygen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtlssh-keygen/"
description: "gtlssh-keygen – Key handling for gtlssh"
---

<p>gtlssh-keygen – Key handling for gtlssh</p> <h2>SYNOPSIS</h2>
<pre><code>gtlssh-keygen [options] &lt;command&gt; [command options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gtlssh-keygen</b> program is used for making key handling for gtlssh easier.</p>
<p>Generally, when you start using gtlssh on a system, you would run</p>
<p> <br/> gtlssh-keygen keygen</p>
<p>and it would create keys for you. You should do the same thing on any target system you want to log into with gtlssh. Then copy the default.crt file in your $HOME/.gtlssh directory to the target's $HOME/.gtlssh/allowed_certs directory. Then run</p>
<p> <br/> gtlssh rehash</p>
<p>on the target system to generate the hashes After that you should be able to log in without a password.</p>
<p>When you need to regenerate your keys, you run</p>
<p> <br/> gtlssh-keygen keygen</p>
<p>again. It will prompt you for replacement. If you replace the keys, the old keys will be saved with a &quot;.1&quot; appended to the filename. Once you replace they keys, you need to push up new keys to all your target. You can run</p>
<p> <br/> gtlssh-keygen pushcert target1 [target2 [....]]</p>
<p>to update they keys on all those targets. It will use the old credentials (with the &quot;.1&quot; appended) to do this, so it should work easily.</p> <h2>DIFFERENCES FROM SSH</h2>
<p>Unlike ssh, ssl keys have lifetimes. By default gtlssh creates 1 year lifetimes on keys, though you can override this. Although this is a little annoying, it is a good idea to replace your keys periodically, so you could call this a good thing.</p>
<p>gtlssh lets you create keys for specific targets and use them automatically. Suppose, for instance, that you want to use a different key for logging into target abc.my.domain. You would do:</p>
<p> <br/> gtlssh-keygen keygen abc.my.domain</p>
<p>and it would create a key and certificate in the directory .gtlssh/keycerts with the names abc.my.domain.crt and abc.my.domain.key. You would need to copy that certificate (not the default.crt) to your remote target. <b>gtlssh</b> would see that those keys were there and use them automatically when you logged in to abc.my.domain. The pushcert command understands this, too, and will handle pushing the proper keys when you push to abc.my.domain.</p>
<p>You can also add ports to the key generation, and it will only use it if you connect to the specific target on the specific port. This could be useful for ser2net.</p> <h2>WINDOWS HACKS</h2>
<p>gtlsshd will work on Windows, and it will sort of work without a password (certificate-only login), but certain things will not work as the logon has no stored credentials, and it is unable to create a linked token for admin logins so you can't do admin things.</p>
<p>You have two options to work around this issue and still allow certificate logins:</p>
<p>You can use the storepw command of gtlssh-keygen to store your password in your .gtlssh directory. This is not ideal, but your private keys are there, anyway, so it's not a huge thing. Administrators on your system will be able to look at your password, so be warned.</p>
<p>You can use the --require-password option to gtlsshd. This will prompt you for the password even if the certificate passes validation. This defeats one purpose of having a certificate, not having to enter a password, but still provides the major benefit of certificate-level authentication, in that it's more secure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--keysize size</i></dt> 
<dd>Create an RSA key with the given number of bits. Default is 2048. Usually 1024, 2048, or 4096.</dd> 
<dt><i>--keydays days</i></dt> 
<dd>Create a key that expires in the given number of days. Default is 365.</dd> 
<dt><i>--basedir dir</i></dt> 
<dd>Base directory for gtlssh. Default is $HOME/.gtlssh. Default keys go here.</dd> 
<dt><i>--keydir dir</i></dt> 
<dd>Location to put the non-default generated keys. Default is $HOME/.gtlssh/keycerts for user certificates. For server certificates it is in sysconfdir (generally /etc) /gtlssh on Unix. On Windows it is ../etc/gtlsshd from the directory of the executable. <p>Note that on Windows, you must set the permissions of the key directory (or the keys) so that only System and Administrators have access. Otherwise gtlsshd will fail with an error about permissions on the key.</p> </dd> 
<dt><i>--commonname name</i></dt> 
<dd>Set the common name in the certificate. The default is your username for normal certificates and the fully qualified domain name (prefixed with the keyname if the keyname is given) for server certificates.</dd> 
<dt><i>--algorithm algname</i></dt> 
<dd>Use the given algorithm for the key generation, one of rsa, ec, or ed25519. The default is ed25519.</dd> 
<dt><i>--force | -f</i></dt> 
<dd>Don't ask any questions, just force the operations. Be careful, this will overwrite data without asking.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the version number and exit.</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help output</dd>
</dl> <h2>COMMAND</h2>
<p>Commands are:</p>
<dl> 
<dt><i>keygen [-p &lt;port&gt;] [hostname]</i></dt> 
<dd>Setup of the base directory (if not already set up) and create keys. If nothing is specified, create the default key in &lt;basedir&gt;/default.key and &lt;basedir&gt;/default.crt. Otherwise create keys in the form &lt;keydir&gt;/&lt;host&gt;[,&lt;port&gt;].key and &lt;keydir&gt;/&lt;host&gt;[,&lt;port&gt;].crt.</dd> 
<dt><i>setup</i></dt> 
<dd>Like keygen, but take no options and create the default certificate only.</dd> 
<dt><i>rehash [directory [directory [...]]]</i></dt> 
<dd>The openssl library used by gtlssh requires that certificates in a library be hashed so it can find them. This command redoes the hashes in the given directories. If no directory is specified, it rehashes &lt;basedir&gt;/allowed_certs and &lt;basedir&gt;/server_certs. <p>Note that if you add keys to these directories, you must rehash them or they will not work.</p> <p><i>rehash</i> will automatically remove any certificates that have expired.</p> </dd> 
<dt><i>addallow [-i] &lt;hostname&gt; &lt;file&gt;</i></dt> 
<dd>Add the given file as an allowed public certificate for the given hostname. It will install this file in the directory in &lt;basedir&gt;/allowed_certs with the name &quot;hostname.crt&quot;. It will also rehash the directory. If <i>-i</i> is specified, input comes from stdin and the file is not required or used. If the destination file already exists, it will rename it &quot;hostname.crt.1.crt&quot;.</dd> 
<dt><i>pushcert [-n &lt;name&gt; ] [-p &lt;port&gt;] &lt;hostname&gt; [[-p &lt;port&gt;] &lt;hostname&gt; [...]]</i></dt> 
<dd>Put the local certificate for the given host onto the remote host so it can be used for login. It uses old credentials (credentials with .1 appended to the name, per keygen) if they are there. This is useful if you have updated your certificate and need to send a new one to some remote hosts. It finds the certificate name as described in the keygen command. If old credentials exist, it will use those to connect with gtlssh and send the certificate. Otherwise it will use default credentials and hope for the best, probably only useful if passwords are accepcted. This only works one keygen back, if you have run the keygen command twice for the host, you will need to transfer the certificate manually. By default the credential on the remote host is named the output of 'hostname -f' on the local machine, <i>-n</i> overrides this.</dd> 
<dt><i>storepw</i></dt> 
<dd>Windows only, see &quot;WINDOW HACKS&quot; above for details. Prompts for your password to store in your .gtlssh directory.</dd> 
<dt><i>serverkey</i></dt> 
<dd>Create keys for the server, generally in /etc/gtlssh/gtlsshd.key and /etc/gtlssh/gtlsshd.crt. You generally must be root to do this. Use for initial setup of gtlsshd. <p>If you specify a keyname, the common name used for the key will be &quot;&lt;keyname&gt;.&lt;hostname&gt;&quot; by default, unless you set it with <b>--commonname.</b> If you do not specify a keyname (defaulting it to gtlsshd), the common name is just the hostname. This avoids the following problem...</p> <p><b>NOTE:</b> If you run multiple servers on the same system, you must have a different common name for each one. Some version of openssl will look at another certificate with the same common name as part of the same certificate chain and you will get a failure:</p> <p> <br/> authority and subject key identifier mismatch</p> <p>So if, for instance, you are running ser2net and gtlsshd on the same system, they must have different common names.</p> <p>On Windows, you must remove all permissions from the key file except for SYSTEM and Administrator. If gtlssh doesn't run, this is the first thing to check. (You can raise get a SYSTEM console as described below and run &quot;gtlssh -d&quot; and it will give you an error, this is useful for debugging.) The program doesn't yet do this by default, unfortunately. You will have to configure the file as SYSTEM to do this. The procedure is:</p> <p>Run an administrator console.</p> <p>Run &quot;psexec -sid cmd&quot; to run a console as SYSTEM.</p> <p>Run &quot;explorer&quot;.</p> <p>Go to the key file in explorer, right click on it, and choose Properties, then Security, then you can modify it from there.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gtlssh(1), gtlsshd(8)</p> <h2>KNOWN PROBLEMS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
