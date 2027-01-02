---
title: "Wallet::Object::Password(3)"
name: "wallet-object-password"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-object-password/"
description: "Wallet::Object::Password – Password object implementation for wallet"
---

<p>Wallet::Object::Password – Password object implementation for wallet</p> <h2>SYNOPSIS</h2>
<pre><code>    my @name = qw(file mysql-lsdb)
    my @trace = ($user, $host, time);
    my $object = Wallet::Object::Password-&gt;create (@name, $schema, @trace);
    unless ($object-&gt;store ("the-password\n")) {
        die $object-&gt;error, "\n";
    }
    my $password = $object-&gt;get (@trace);
    $object-&gt;destroy (@trace);</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Object::Password is an extension of Wallet::Object::File, acting as a representation of simple file objects in the wallet. The difference between the two is that if there is no data stored in a password object when a user tries to get it for the first time, then a random string suited for a password will be generated and put into the object data.</p>
<p>It implements the wallet object API and provides the necessary glue to store a file on the wallet server, retrieve it later, and delete it when the password object is deleted.</p>
<p>To use this object, the configuration option specifying where on the wallet server to store password objects must be set. See Wallet::Config for details on this configuration parameter and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<p>This object mostly inherits from Wallet::Object::File. See the documentation for that class for all generic methods. Below are only those methods that are overridden or behave specially for this implementation.</p>
<dl> 
<dt>get(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Retrieves the current contents of the file object or undef on error. <b>store()</b> must be called before <b>get()</b> will be successful. The caller should call <b>error()</b> to get the error message if <b>get()</b> returns undef. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is downloading the keytab. If DATETIME isn't given, the current time is used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>PWD_FILE_BUCKET/&lt;hash&gt;/&lt;file&gt;</dt> 
<dd>Password files are stored on the wallet server under the directory PWD_FILE_BUCKET as set in the wallet configuration. &lt;hash&gt; is the first two characters of the hex-encoded MD5 hash of the wallet password object name, used to not put too many files in the same directory. &lt;file&gt; is the name of the password object with all characters other than alphanumerics, underscores, and dashes replaced by &quot;%&quot; and the hex code of the character.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The wallet implementation itself can handle arbitrary password object names. However, due to limitations in the <b>remctld</b> server usually used to run <b>wallet-backend</b>, password object names containing nul characters (ASCII 0) may not be permitted. The file system used for storing file objects may impose a length limitation on the password object name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8), <b>Wallet::Config</b>(3), <b>Wallet::Object::File</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Jon Robertson &lt;jonrober@stanford.edu&gt; Bill MacAllister &lt;bill@ca-zephyr.org&gt;</p>
