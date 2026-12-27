---
title: "slappw-argon2(5)"
name: "slappw-argon2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slappw-argon2/"
description: "slappw-argon2 – Argon2 password module to slapd"
---

<p>slappw-argon2 – Argon2 password module to slapd</p> <h2>SYNOPSIS</h2>
<p>/etc/ldap/slapd.conf</p><p>moduleload argon2 [&lt;parameters&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>argon2</b> module to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) provides support for the use of the key derivation function Argon2, that was selected as the winner of the Password Hashing Competition in July 2015, in hashed passwords in OpenLDAP.</p>
<p>It does so by providing the additional password scheme <b>{ARGON2}</b> for use in slapd.</p>
 <h2>CONFIGURATION</h2>
<p>The <b>argon2</b> module does not need any configuration, but it can be configured by giving the following parameters:</p>
<dl> 
<dt><b>m=</b><i>&lt;memory&gt;</i></dt> 
<dd>Set memory usage to <i>&lt;memory&gt;</i> kiB.</dd> 
<dt><b>p=</b><i>&lt;parallelism&gt;</i></dt> 
<dd>Set parallelism to <i>&lt;parallelism&gt;</i> threads. Currently supported only when linked with <b>libargon2</b>.</dd> 
<dt><b>t=</b><i>&lt;iterations&gt;</i></dt> 
<dd>Set the number of iterations to <i>&lt;iterations&gt;</i>.</dd>
</dl>
<p>These replace defaults when preparing hashes for new passwords where possible.</p>
<p>After loading the module, the password scheme <b>{ARGON2}</b> will be recognised in values of the <i>userPassword</i> attribute.</p>
<p>You can then instruct OpenLDAP to use this scheme when processing the LDAPv3 Password Modify (RFC 3062) extended operations by using the <b>password-hash</b> option in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5):</p> <p><b>password-hash {ARGON2}</b></p> <h3>NOTES</h3>
<p>If you want to use the scheme described here with <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), remember to load the module using its command line options. The relevant option/value is:</p> <p><b>-o</b> <b>module-load</b>=<b>argon2</b></p> <p>Or if non-default parameters are required:</p> <p><b>-o</b> <b>module-load</b>=&quot;<b>argon2</b> [<b>&lt;param&gt;</b>...]&quot;</p> <p>Depending on <b>argon2</b>'s location, you may also need:</p> <p><b>-o</b> <b>module-path</b>=<b><i>pathspec</i></b></p>  <h2>EXAMPLES</h2>
<p>Both userPassword LDAP attributes below encode the password '<i>secret</i>' using different salts:</p>
<pre>userPassword: {ARGON2}$argon2i$v=19$m=4096,t=3,p=1$c2FsdHNhbHQ$DKlexoEJUoZTmkAAC3SaMWk30El9/RvVhlqGo6afIng</pre>
<pre>userPassword: {ARGON2}$argon2i$v=19$m=4096,t=3,p=1$c2FsdHNhbHRzYWx0$qOCkx9nMeFlaGOO4DUmPDgrlUbgMMuO9T1+vQCFuyzw
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a></b>(1), <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3),</p>
<p><a href="http://www.OpenLDAP.org/doc/">&quot;OpenLDAP Administrator's Guide&quot;</a></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This manual page has been written by Peter Marschall based on the module's README file written by <a href="mailto:simon@levermann.de">Simon Levermann</a>.</p>
<p><b>OpenLDAP</b> is developed and maintained by <a href="http://www.openldap.org/">The OpenLDAP Project</a>. <b>OpenLDAP</b> is derived from University of Michigan LDAP 3.3 Release.</p>
