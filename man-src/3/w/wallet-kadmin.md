---
title: "Wallet::Kadmin(3)"
name: "wallet-kadmin"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-kadmin/"
description: "Wallet::Kadmin – Kerberos administration API for wallet keytab backend"
---

<p>Wallet::Kadmin – Kerberos administration API for wallet keytab backend</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kadmin = Wallet::Kadmin-&gt;new;
    $kadmin-&gt;create ('host/foo.example.com');
    my $data = $kadmin-&gt;keytab_rekey ('host/foo.example.com',
                                      'aes256-cts-hmac-sha1-96');
    $data = $kadmin-&gt;keytab ('host/foo.example.com');
    my $exists = $kadmin-&gt;exists ('host/oldshell.example.com');
    $kadmin-&gt;destroy ('host/oldshell.example.com') if $exists;</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Kadmin is a wrapper and base class for modules that provide an interface for wallet to do Kerberos administration, specifically create and delete principals and create keytabs for a principal. Each subclass administers a specific type of Kerberos implementation, such as MIT Kerberos or Heimdal, providing a standard set of API calls used to interact with that implementation's kadmin interface.</p>
<p>The class uses Wallet::Config to find which type of kadmin interface is in use and then returns an object to use for interacting with that interface. See &quot;KEYTAB OBJECT CONFIGURATION&quot; in Wallet::Config for details on how to configure this module.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Finds the proper Kerberos implementation and calls the <b>new()</b> constructor for that implementation's module, returning the resulting object. If the implementation is not recognized or set, die with an error message.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<p>These methods are provided by any object returned by <b>new()</b>, regardless of the underlying kadmin interface. They are implemented by the child class appropriate for the configured Kerberos implementation.</p>
<dl> 
<dt>create(PRINCIPAL)</dt> 
<dd>Adds a new principal with a given name. The principal is created with a random password, and any other flags set by Wallet::Config. Returns true on success and false on failure. If the principal already exists, return true as we are bringing our expectations in line with reality.</dd> 
<dt>destroy(PRINCIPAL)</dt> 
<dd>Removes a principal with the given name. Returns true on success or false on failure. If the principal does not exist, return true as we are bringing our expectations in line with reality.</dd> 
<dt>error([ERROR ...])</dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method. <p>For the convenience of child classes, this method can also be called with one or more error strings. If so, those strings are concatenated together, trailing newlines are removed, any text of the form &quot; at \S+ line \d+\.?&quot; at the end of the message is stripped off, and the result is stored as the error. Only child classes should call this method with an error string.</p> </dd> 
<dt>exists(PRINCIPAL)</dt> 
<dd>Returns true if the given principal exists in the KDC and 0 if it doesn't. If an error is encountered in checking whether the principal exists, <b>exists()</b> returns undef.</dd> 
<dt>fork_callback(CALLBACK)</dt> 
<dd>If the module has to fork an external process for some reason, such as a kadmin command-line client, the sub CALLBACK will be called in the child process before running the program. This can be used to, for example, properly clean up shared database handles.</dd> 
<dt>keytab(PRINCIPAL)</dt> 
<dd><b>keytab()</b> creates a keytab for the given principal, storing it in the given file. A keytab is an on-disk store for the key or keys for a Kerberos principal. Keytabs are used by services to verify incoming authentication from clients or by automated processes that need to authenticate to Kerberos. To create a keytab, the principal has to have previously been created in the Kerberos KDC. Returns the keytab as binary data on success and undef on failure.</dd> 
<dt>keytab_rekey(PRINCIPAL [, ENCTYPE ...])</dt> 
<dd>Like <b>keytab()</b>, but randomizes the key for the principal before generating the keytab and writes it to the given file. This will invalidate any existing keytabs for that principal. This method can also limit the encryption types of the keys for that principal via the optional ENCTYPE arguments. The enctype values must be enctype strings recognized by the Kerberos implementation (strings like &quot;aes256-cts-hmac-sha1-96&quot; or &quot;des-cbc-crc&quot;). If none are given, the KDC defaults will be used. Returns the keytab as binary data on success and undef on failure.</dd>
</dl>
<p>The following methods are utility methods to aid with child class implementation and should only be called by child classes.</p>
<dl> 
<dt>read_keytab(FILE)</dt> 
<dd>Reads the contents of the keytab stored in FILE into memory and returns it as binary data. On failure, returns undef and sets the object error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kadmin</b>(8), <b>Wallet::Config</b>(3), <b>Wallet::Object::Keytab</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Jon Robertson &lt;jonrober@stanford.edu&gt; and Russ Allbery &lt;eagle@eyrie.org&gt;</p>
