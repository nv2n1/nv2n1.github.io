---
title: "slappasswd(8)"
name: "slappasswd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slappasswd/"
description: "slappasswd – OpenLDAP password utility"
---

<p>slappasswd – OpenLDAP password utility</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slappasswd [-v] [-u] [-g|-s secret|-T file] [-h hash] [-c salt-format] [-n] [-o option[=value]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slappasswd</b> is used to generate an userPassword value suitable for use with <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) <i>rootpw</i> configuration directive or the <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) <i>olcRootPW</i> configuration directive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd> 
<dt><b>-u</b></dt> 
<dd>Generate RFC 2307 userPassword values (the default). Future versions of this program may generate alternative syntaxes by default. This option is provided for forward compatibility.</dd> 
<dt><b>-s</b><i> secret</i></dt> 
<dd>The secret to hash. If this, <b>-g</b> and <b>-T</b> are absent, the user will be prompted for the secret to hash. <b>-s</b>, <b>-g</b> and <b>-T</b> are mutually exclusive flags.</dd> 
<dt><b>-g</b></dt> 
<dd>Generate the secret. If this, <b>-s</b> and <b>-T</b> are absent, the user will be prompted for the secret to hash. <b>-s</b>, <b>-g</b> and <b>-T</b> are mutually exclusive flags. If this is present, <i>{CLEARTEXT}</i> is used as scheme. <b>-g</b> and <b>-h</b> are mutually exclusive flags.</dd> 
<dt><b>-T</b><i> &quot;file&quot;</i></dt> 
<dd>Hash the contents of the file. If this, <b>-g</b> and <b>-s</b> are absent, the user will be prompted for the secret to hash. <b>-s</b>, <b>-g</b> and <b>-T</b> and mutually exclusive flags.</dd> 
<dt><b>-h</b><i> &quot;scheme&quot;</i></dt> 
<dd>If <b>-h</b> is specified, one of the following RFC 2307 schemes may be specified: <b>{CRYPT}</b>, <b>{MD5}</b>, <b>{SMD5}</b>, <b>{SSHA}</b>, and <b>{SHA}</b>. The default is <b>{SSHA}</b>. <p>Note that scheme names may need to be protected, due to <b>{</b> and <b>}</b>, from expansion by the user's command interpreter.</p> <p><b>{SHA}</b> and <b>{SSHA}</b> use the SHA-1 algorithm (FIPS 160-1), the latter with a seed.</p> <p><b>{MD5}</b> and <b>{SMD5}</b> use the MD5 algorithm (RFC 1321), the latter with a seed.</p> <p><b>{CRYPT}</b> uses the <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3).</p> <p><b>{CLEARTEXT}</b> indicates that the new password should be added to userPassword as clear text. Unless <i>{CLEARTEXT}</i> is used, this flag is incompatible with option <b>-g</b>.</p> </dd> 
<dt><b>-c</b><i> crypt-salt-format</i></dt> 
<dd>Specify the format of the salt passed to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) when generating {CRYPT} passwords. This string needs to be in <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) format and may include one (and only one) <b>%s</b> conversion. This conversion will be substituted with a string of random characters from [A-Za-z0-9./]. For example, '<b>%.2s</b>' provides a two character salt and '<b>$1$%.8s</b>' tells some versions of <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) to use an MD5 algorithm and provides 8 random characters of salt. The default is '<b>%s</b>'<b>,</b> which provides 31 characters of salt.</dd> 
<dt><b>-n</b></dt> 
<dd>Omit the trailing newline; useful to pipe the credentials into a command.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              module-path=&lt;pathspec&gt; (see `<b>modulepath</b>' in slapd.conf(5))
              module-load=&quot;&lt;filename&gt; [&lt;arguments&gt;...]&quot; (see `<b>moduleload</b>' in slapd.conf(5))
You can load a dynamically loadable password hash module by
using this option.</pre> <h2>LIMITATIONS</h2>
<p>The practice of storing hashed passwords in userPassword violates Standard Track (RFC 4519) schema specifications and may hinder interoperability. A new attribute type, authPassword, to hold hashed passwords has been defined (RFC 3112), but is not yet implemented in <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p>
<p>It should also be noted that the behavior of <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) is platform specific.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Use of hashed passwords does not protect passwords during protocol transfer. TLS or other eavesdropping protections should be in-place before using LDAP simple bind.</p>
<p>The hashed password values should be protected as if they were clear text passwords.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b>RFC 2307<b>,</b></b> <b>RFC 4519<b>,</b></b> <b>RFC 3112</b></p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
