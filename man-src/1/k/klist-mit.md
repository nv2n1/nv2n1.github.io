---
title: "klist.mit(1)"
name: "klist-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-klist-mit/"
description: "klist – list cached Kerberos tickets"
---

<p>klist – list cached Kerberos tickets</p> <h2>SYNOPSIS</h2>
<pre><code>klist [-e] [[-c] [-l] [-A] [-f] [-s] [-a [-n]]] [-C] [-k [-i] [-t] [-K]] [-V] [-d] [cache_name|keytab_name]</code></pre><h2>DESCRIPTION</h2>
<p>klist lists the Kerberos principal and Kerberos tickets held in a credentials cache, or the keys held in a keytab file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-e</b></dt> 
<dd>Displays the encryption types of the session key and the ticket for each credential in the credential cache, or each key in the keytab file.</dd> 
<dt><b>-l</b></dt> 
<dd>If a cache collection is available, displays a table summarizing the caches present in the collection.</dd> 
<dt><b>-A</b></dt> 
<dd>If a cache collection is available, displays the contents of all of the caches in the collection.</dd> 
<dt><b>-c</b></dt> 
<dd>List tickets held in a credentials cache. This is the default if neither <b>-c</b> nor <b>-k</b> is specified.</dd> 
<dt><b>-f</b></dt> 
<dd>Shows the flags present in the credentials, using the following abbreviations:</dd>
</dl> 
<pre>F    Forwardable
f    forwarded
P    Proxiable
p    proxy
D    postDateable
d    postdated
R    Renewable
I    Initial
i    invalid
H    Hardware authenticated
A    preAuthenticated
T    Transit policy checked
O    Okay as delegate
a    anonymous
</pre>
<dl> 
<dt><b>-s</b></dt> 
<dd>Causes klist to run silently (produce no output). klist will exit with status 1 if the credentials cache cannot be read or is expired, and with status 0 otherwise.</dd> 
<dt><b>-a</b></dt> 
<dd>Display list of addresses in credentials.</dd> 
<dt><b>-n</b></dt> 
<dd>Show numeric addresses instead of reverse-resolving addresses.</dd> 
<dt><b>-C</b></dt> 
<dd>List configuration data that has been stored in the credentials cache when klist encounters it. By default, configuration data is not listed.</dd> 
<dt><b>-k</b></dt> 
<dd>List keys held in a keytab file.</dd> 
<dt><b>-i</b></dt> 
<dd>In combination with <b>-k</b>, defaults to using the default client keytab instead of the default acceptor keytab, if no name is given.</dd> 
<dt><b>-t</b></dt> 
<dd>Display the time entry timestamps for each keytab entry in the keytab file.</dd> 
<dt><b>-K</b></dt> 
<dd>Display the value of the encryption key in each keytab entry in the keytab file.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the authdata types (if any) for each entry.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the Kerberos version number and exit.</dd>
</dl><p>If <i>cache_name</i> or <i>keytab_name</i> is not specified, klist will display the credentials in the default credentials cache or keytab file as appropriate. If the <b>KRB5CCNAME</b> environment variable is set, its value is used to locate the default ticket cache.</p> <h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>FILES</h2> <dl> 
<dt><b><b>FILE:/tmp/krb5cc_%{uid}</b></b></dt> 
<dd>Default location of Kerberos 5 credentials cache</dd> 
<dt><b><b>FILE:/etc/krb5.keytab</b></b></dt> 
<dd>Default location for the local host's keytab file.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>kinit</i>, <i>kdestroy</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
