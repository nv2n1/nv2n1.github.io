---
title: "slapd-pw-pbkdf2(5)"
name: "slapd-pw-pbkdf2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-pw-pbkdf2/"
description: "slapd-pw-pbkdf2 – PBKDF2 password module to slapd"
---

<p>slapd-pw-pbkdf2 – PBKDF2 password module to slapd</p> <h2>SYNOPSIS</h2>
<p>ETCDIR/slapd.conf</p><p>moduleload pw-pbkdf2 [iterations]</p><h2>DESCRIPTION</h2>
<p>The <b>pw-pbkdf2</b> module to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) provides support for the use of the key stretching function PBKDF2 (Password-Based Key Derivation Function 2) following RFC 2898 in hashed passwords in OpenLDAP.</p>
<p>It does so by providing the following additional password schemes for use in slapd:</p> <dl> 
<dt><b>{PBKDF2}</b></dt> 
<dd>alias to {PBKDF2-SHA1}</dd> 
<dt><b>{PBKDF2-SHA1}</b></dt> 
<dd>PBKDF2 using HMAC-SHA-1 as the underlying pseudorandom function</dd> 
<dt><b>{PBKDF2-SHA256}</b></dt> 
<dd>PBKDF2 using HMAC-SHA-256 as the underlying pseudorandom function</dd> 
<dt><b>{PBKDF2-SHA512}</b></dt> 
<dd>PBKDF2 using HMAC-SHA-512 as the underlying pseudorandom function</dd>
</dl>  <h2>CONFIGURATION</h2>
<p>The <b>pw-pbkdf2</b> module does not need any configuration. If the optional <b>iterations</b> parameter is not specified, it defaults to 10000.</p>
<p>After loading the module, the password schemes {PBKDF2}, {PBKDF2-SHA1}, {PBKDF2-SHA256}, and {PBKDF2-SHA512} will be recognised in values of the <i>userPassword</i> attribute.</p>
<p>You can then instruct OpenLDAP to use these schemes when processing the LDAPv3 Password Modify (RFC 3062) extended operations by using the <b>password-hash</b> option in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5).</p>
 <h2>NOTES</h2>
<p>If you want to use the schemes described here with <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), remember to load the module using its command line options. The relevant option/value is:</p> <p><b>-o</b> <b>module-load</b>=<b>pw-pbkdf2</b></p> <p>Depending on <b>pw-pbkdf2</b>'s location, you may also need:</p> <p><b>-o</b> <b>module-path</b>=<b><i>pathspec</i></b></p>  <h2>EXAMPLES</h2>
<p>All of the userPassword LDAP attributes below encode the password '<i>secret</i>'.</p>
<pre>userPassword: {PBKDF2-SHA512}10000$/oQ4xZi382mk7kvCd3ZdkA$2wqjpuyV2l0U/a1QwoQPOtlQL.UcJGNACj1O24balruqQb/NgPW6OCvvrrJP8.SzA3/5iYvLnwWPzeX8IK/bEQ</pre>
<pre>userPassword: {PBKDF2-SHA256}10000$jq40ImWtmpTE.aYDYV1GfQ$mpiL4ui02ACmYOAnCjp/MI1gQk50xLbZ54RZneU0fCg</pre>
<pre>userPassword: {PBKDF2-SHA1}10000$QJTEclnXgh9Cz3ChCWpdAg$9.s98jwFJM.NXJK9ca/oJ5AyoAQ
</pre>
<p>To make {PBKDF2-SHA512} the password hash used in Password Modify extended operations, simply set this line in <a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5):</p>
<pre>password-hash   {PBKDF2-SHA512}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a></b>(1), <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3),</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This manual page has been written by Peter Marschall based on the module's README file written by HAMANO Tsukasa &lt;hamano@osstech.co.jp&gt;</p>
<p><b>OpenLDAP</b> is developed and maintained by The OpenLDAP Project (http://www.openldap.org/). <b>OpenLDAP</b> is derived from University of Michigan LDAP 3.3 Release.</p>
