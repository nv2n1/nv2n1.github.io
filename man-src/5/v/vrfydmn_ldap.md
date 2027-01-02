---
title: "vrfydmn_ldap(5)"
name: "vrfydmn_ldap"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vrfydmn_ldap/"
description: "vrfydmn_ldap – lookup RFC5322 From:-addresses in an LDAP database."
---

<p>vrfydmn_ldap – lookup RFC5322 From:-addresses in an LDAP database.</p> <h2>SYNOPSIS</h2>
<pre><code>vrfydmn -l ldap:///etc/vrfydmn/ldap.cfg</code></pre><h2>DESCRIPTION</h2>
<p>vrfydmn uses lists and tables to lookup mail related informations. A lookup tables may be an LDAP database.</p>
<p>In order to use LDAP lookups, specify a path to a file holding LDAP connection and query configuration. The path must be given when <b>vrfydmn</b> is invoked on command line:</p>
<p><b>vrfydmn</b> -l <i>ldap:///etc/vrfydmn/ldap.cfg</i></p> <h2>OPTIONS</h2>
<p><b>base</b> (default: None)</p>
<p>The RFC2253 base DN at which to conduct the search, e.g.</p> <pre>base = ou=maildomains,dc=example,dc=com</pre> <p><b>bindmethod</b> (default: None)</p>
<p>The method used when binding to the LDAP server. Valid options are simple or sasl.</p>
<p><b>cacert</b> (default: None)</p>
<p>Specifies the file that contains certificates for all of the Certificate Authorities the client will recognize.</p> <pre>cacert = /etc/ssl/certs/cacerts.pem</pre> <p><b>cert</b> (default: None)</p>
<p>Specifies the file that contains the client certificate.</p> <pre>cert = /etc/ssl/certs/mail.example.com-crt.pem</pre> <p><b>filter</b> (default: None)</p>
<p>The RFC2254 filter used to search the directory, e.g.</p> <pre>filter = (domain=*)</pre> <p><b>host</b> (default: None)</p>
<p>The name of the host running the LDAP server, e.g.</p> <pre>host = 127.0.0.1, ldap.example.com</pre> <p><b>key</b> (default: None)</p>
<p>Specifies the file that contains the private key that matches the certificate stored in the cert file. Currently, the private key must not be protected with a password, so it is of critical importance that the key file is protected carefully.</p> <pre>key = /etc/ssl/private/mail.example.com-key.pem</pre> <p><b>reqcert</b> (default: <b>demand</b>)</p>
<p>Specifies what checks to perform on server certificates in a TLS session, if any. The &lt;level&gt; can be specified as one of the following keywords:</p><p><b>never</b></p>
<p>The client will not request or check any server certificate.</p>
<p><b>allow</b></p>
<p>The server certificate is requested. If no certificate is provided, the session proceeds normally. If a bad certificate is provided, it will be ignored and the session proceeds normally.</p>
<p><b>try</b></p>
<p>The server certificate is requested. If no certificate is provided, the session proceeds normally. If a bad certificate is provided, the session is immediately terminated.</p>
<p><b>demand</b></p>
<p>The server certificate is requested. If no certificate is provided, or a bad certificate is provided, the session is immediately terminated. This is the default setting.</p> <p><b>result_attrs</b> (default: None)</p>
<p>The name of the attribute whose value the query should return.</p> <pre>result_attrs = domain</pre> <p><b>saslmech</b> (default: None)</p>
<p>The mechanism outgoing’s LDAP client should use, when it sasl-binds to the remote LDAP server. Valid options are currently PLAIN or EXTERNAL.</p>
<p><b>scope</b> (default: None)</p>
<p>The LDAP search scope: sub, base, or one.</p>
<p><b>usetls</b> (default: No)</p>
<p>A Boolean option to enable or disable usage of TLS when connecting to the LDAP server. Valid options are Yes or No.</p> <h2>SEE ALSO</h2>
<p>vrfydmn(8)</p> <h2>BUGS</h2>
<p>There are no known bugs so far. Please submit bugs to https://github.com/croessner/vrfydmn/issues.</p> <h2>AUTHOR</h2>
<p>Christian Roessner &lt;c@roessner.co&gt; wrote the program.</p>
<p>Patrick Ben Koetter &lt;p@sys4.de&gt; wrote this man page.</p> <h2>RESOURCES</h2>
<p>vrfydmn’s home is at https://github.com/croessner/vrfydmn.</p> <h2>COPYING</h2>
<p>Copyright (C) 2014-2015 Christian Roessner. Free use of this software is granted under the terms of the GNU General Public License (GPL).</p>
