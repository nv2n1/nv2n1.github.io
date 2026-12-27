---
title: "slapd-pw-sha2(5)"
name: "slapd-pw-sha2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-pw-sha2/"
description: "slapd-pw-sha2 – SHA-2 password module to slapd"
---

<p>slapd-pw-sha2 – SHA-2 password module to slapd</p> <h2>SYNOPSIS</h2>
<p>ETCDIR/slapd.conf</p><p>moduleload pw-sha2</p><h2>DESCRIPTION</h2>
<p>The <b>pw-sha2</b> module to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) provides support for the use of SSHA-512, SSHA-384, SSHA-256, SHA-512, SHA-384 and SHA-256 from the SHA-2 family (FIPS 180-2) of hash functions in hashed passwords in OpenLDAP.</p>
<p>It does so by providing the following additional password schemes for use in slapd:</p> <dl> 
<dt><b>{SSHA256}</b></dt> 
<dd>SHA-256 with salt, giving hash values of 256 bits length</dd> 
<dt><b>{SHA256}</b></dt> 
<dd>plain SHA-256 giving hash values of 256 bits length</dd> 
<dt><b>{SSHA384}</b></dt> 
<dd>SHA-384 with salt, giving hash values of 384 bits length</dd> 
<dt><b>{SHA384}</b></dt> 
<dd>plain SHA-384 giving hash values of 384 bits length</dd> 
<dt><b>{SSHA512}</b></dt> 
<dd>SHA-512 with salt, giving hash values of 512 bits length</dd> 
<dt><b>{SHA512}</b></dt> 
<dd>plain SHA-512 giving hash values of 512 bits length</dd>
</dl>  <h2>CONFIGURATION</h2>
<p>The <b>pw-sha2</b> module does not need any configuration.</p>
<p>After loading the module, the password schemes {SSHA256}, {SSHA384}, {SSHA512}, {SSHA256}, {SHA384}, and {SHA512} will be recognised in values of the <i>userPassword</i> attribute.</p>
<p>You can then instruct OpenLDAP to use these schemes when processing the LDAPv3 Password Modify (RFC 3062) extended operations by using the <b>password-hash</b> option in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5).</p>
 <h2>NOTES</h2>
<p>If you want to use the schemes described here with <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), don't forget to load the module using its command line options. The relevant option/value is:</p> <p><b>-o</b> <b>module-load</b>=<b>pw-sha2</b></p> <p>Depending on <b>pw-sha2</b>'s location, you may also need:</p> <p><b>-o</b> <b>module-path</b>=<b><i>pathspec</i></b></p>  <h2>EXAMPLES</h2>
<p>All of the userPassword LDAP attributes below encode the password '<i>secret</i>'.</p>
<pre>userPassword: {SHA512}vSsar3708Jvp9Szi2NWZZ02Bqp1qRCFpbcTZPdBhnWgs5WtNZKnvCXdhztmeD2cmW192CF5bDufKRpayrW/isg==</pre>
<pre>userPassword: {SHA384}WKd1ukESvjAFrkQHznV9iP2nHUBJe7gCbsrFTU4//HIyzo3jq1rLMK45dg/ufFPt</pre>
<pre>userPassword: {SHA256}K7gNU3sdo+OL0wNhqoVWhr3g6s1xYv72ol/pe/Unols=
</pre>
<p>To make {SSHA512} the password hash used in Password Modify extended operations, simply set this line in <a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5):</p>
<pre>password-hash   {SSHA512}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a></b>(1), <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3),</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This manual page has been written by Peter Marschall based on the module's README file written by Jeff Turner.</p>
<p><b>OpenLDAP</b> is developed and maintained by The OpenLDAP Project (http://www.openldap.org/). <b>OpenLDAP</b> is derived from University of Michigan LDAP 3.3 Release.</p>
