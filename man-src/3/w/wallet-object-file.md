---
title: "Wallet::Object::File(3)"
name: "wallet-object-file"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-object-file/"
description: "Wallet::Object::File – File object implementation for wallet"
---

<p>Wallet::Object::File – File object implementation for wallet</p> <h2>SYNOPSIS</h2>
<pre><code>    my @name = qw(file mysql-lsdb)
    my @trace = ($user, $host, time);
    my $object = Wallet::Object::File-&gt;create (@name, $schema, @trace);
    unless ($object-&gt;store ("the-password\n")) {
        die $object-&gt;error, "\n";
    }
    my $password = $object-&gt;get (@trace);
    $object-&gt;destroy (@trace);</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Object::File is a representation of simple file objects in the wallet. It implements the wallet object API and provides the necessary glue to store a file on the wallet server, retrieve it later, and delete it when the file object is deleted. A file object must be stored before it can be retrieved with get.</p>
<p>To use this object, the configuration option specifying where on the wallet server to store file objects must be set. See Wallet::Config for details on this configuration parameter and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<p>This object mostly inherits from Wallet::Object::Base. See the documentation for that class for all generic methods. Below are only those methods that are overridden or behave specially for this implementation.</p>
<dl> 
<dt>destroy(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Destroys a file object by removing it from the database and deleting the corresponding file on the wallet server. Returns true on success and false on failure. The caller should call <b>error()</b> to get the error message after a failure. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is destroying the object. If DATETIME isn't given, the current time is used.</dd> 
<dt>get(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Retrieves the current contents of the file object or undef on error. <b>store()</b> must be called before <b>get()</b> will be successful. The caller should call <b>error()</b> to get the error message if <b>get()</b> returns undef. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is downloading the keytab. If DATETIME isn't given, the current time is used.</dd> 
<dt>checksum(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Retrieves the checksum for contents of the file object or undef on error. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is downloading the keytab. If DATETIME isn't given, the current time is used.</dd> 
<dt>store(DATA, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Store DATA as the current contents of the file object. Any existing data will be overwritten. Returns true on success and false on failure. The caller should call <b>error()</b> to get the error message after a failure. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is destroying the object. If DATETIME isn't given, the current time is used. <p>If FILE_MAX_SIZE is set in the wallet configuration, a <b>store()</b> of DATA larger than that configuration setting will be rejected.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>FILE_BUCKET/&lt;hash&gt;/&lt;file&gt;</dt> 
<dd>Files are stored on the wallet server under the directory FILE_BUCKET as set in the wallet configuration. &lt;hash&gt; is the first two characters of the hex-encoded MD5 hash of the wallet file object name, used to not put too many files in the same directory. &lt;file&gt; is the name of the file object with all characters other than alphanumerics, underscores, and dashes replaced by &quot;%&quot; and the hex code of the character.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The wallet implementation itself can handle arbitrary file object names. However, due to limitations in the <b>remctld</b> server usually used to run <b>wallet-backend</b>, file object names containing nul characters (ASCII 0) may not be permitted. The file system used for storing file objects may impose a length limitation on the file object name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8), <b>Wallet::Config</b>(3), <b>Wallet::Object::Base</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt; Bill MacAllister &lt;bill@ca-zephyr.org&gt;</p>
