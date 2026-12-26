---

title: "kvno(1)"
name: "kvno"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kvno/"
description: "kvno – print key version numbers of Kerberos principals"
---

<p>kvno – print key version numbers of Kerberos principals</p> <h2>SYNOPSIS</h2>
<pre><code>kvno [-c ccache] [-e etype] [-k keytab] [-q] [-u | -S sname] [-P] [--cached-only] [--no-store] [--out-cache cache] [[{-F cert_file | {-I | -U} for_user} [-P]] | --u2u ccache] service1 service2 ...</code></pre><h2>DESCRIPTION</h2>
<p>kvno acquires a service ticket for the specified Kerberos principals and prints out the key version numbers of each.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c</b> <i>ccache</i></dt> 
<dd>Specifies the name of a credentials cache to use (if not the default)</dd> 
<dt><b>-e</b> <i>etype</i></dt> 
<dd>Specifies the enctype which will be requested for the session key of all the services named on the command line. This is useful in certain backward compatibility situations.</dd> 
<dt><b>-k</b> <i>keytab</i></dt> 
<dd>Decrypt the acquired tickets using <i>keytab</i> to confirm their validity.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress printing output when successful. If a service ticket cannot be obtained, an error message will still be printed and kvno will exit with nonzero status.</dd> 
<dt><b>-u</b></dt> 
<dd>Use the unknown name type in requested service principal names. This option Cannot be used with <i>-S</i>.</dd> 
<dt><b>-P</b></dt> 
<dd>Specifies that the <i>service1 service2</i> ... arguments are to be treated as services for which credentials should be acquired using constrained delegation. This option is only valid when used in conjunction with protocol transition.</dd> 
<dt><b>-S</b> <i>sname</i></dt> 
<dd>Specifies that the <i>service1 service2</i> ... arguments are interpreted as hostnames, and the service principals are to be constructed from those hostnames and the service name <i>sname</i>. The service hostnames will be canonicalized according to the usual rules for constructing service principals.</dd> 
<dt><b>-I</b> <i>for_user</i></dt> 
<dd>Specifies that protocol transition (S4U2Self) is to be used to acquire a ticket on behalf of <i>for_user</i>. If constrained delegation is not requested, the service name must match the credentials cache client principal.</dd> 
<dt><b>-U</b> <i>for_user</i></dt> 
<dd>Same as -I, but treats <i>for_user</i> as an enterprise name.</dd> 
<dt><b>-F</b> <i>cert_file</i></dt> 
<dd>Specifies that protocol transition is to be used, identifying the client principal with the X.509 certificate in <i>cert_file</i>. The certificate file must be in PEM format.</dd> 
<dt><b>--cached-only</b></dt> 
<dd>Only retrieve credentials already present in the cache, not from the KDC. (Added in release 1.19.)</dd> 
<dt><b>--no-store</b></dt> 
<dd>Do not store retrieved credentials in the cache. If <b>--out-cache</b> is also specified, credentials will still be stored into the output credential cache. (Added in release 1.19.)</dd> 
<dt><b>--out-cache</b> <i>ccache</i></dt> 
<dd>Initialize <i>ccache</i> and store all retrieved credentials into it. Do not store acquired credentials in the input cache. (Added in release 1.19.)</dd> 
<dt><b>--u2u</b> <i>ccache</i></dt> 
<dd>Requests a user-to-user ticket. <i>ccache</i> must contain a local krbtgt ticket for the server principal. The reported version number will typically be 0, as the resulting ticket is not encrypted in the server's long-term key.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>FILES</h2> <dl> 
<dt><b><b>FILE:/tmp/krb5cc_%{uid}</b></b></dt> 
<dd>Default location of the credentials cache</dd>
</dl><h2>SEE ALSO</h2>
<p><i>kinit</i>, <i>kdestroy</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
