---
title: "akeyconvert(8)"
name: "akeyconvert"
section: "8"
letter: "a"
url: "/docs/linux/man/8-akeyconvert/"
description: "akeyconvert – Import keys from rxkad.keytab to an AFS KeyFileExt"
---

<p>akeyconvert – Import keys from rxkad.keytab to an AFS KeyFileExt</p> <h2>SYNOPSIS</h2>
<pre><code>akeyconvert -all</code></pre><h2>DESCRIPTION</h2>
<p>The <b>akeyconvert</b> command is used when upgrading an AFS cell from the 1.6.x release series to the 1.8.x release series. When using the rxkad-k5 security extension, the 1.6.x release series stored the AFS long-term Kerberos keys in a krb5 keytab file named <i>rxkad.keytab</i>. The 1.8.x series releases avoid widespread linking against libkrb5, and instead store the AFS long-term Kerberos keys in an OpenAFS-specific file format, the <b>KeyFileExt</b>(5).</p>
<p><b>akeyconvert</b> provides an easy way to convert the AFS long-term Kerberos keys from the krb5 keytab format to the KeyFileExt format. The same functionality is possible via repeated use of <b>asetkey</b>(8), but <b>akeyconvert</b> is provided to simplify the process.</p>
<p>By default, <b>akeyconvert</b> will only migrate the newest key (highest kvno) for each Kerberos principal with a key in the rxkad.keytab. The ability to convert all keys, regardless of kvno, is provided as <b>akeyconvert -all</b>.</p> <h2>CAUTIONS</h2>
<p>The <i>KeyFileExt</i> format is slightly less flexible than the krb5 keytab format -- the <i>KeyFileExt</i> identifies keys only by the type (rxkad-k5), kvno, and enctype (&quot;subtype&quot;), whereas the krb5 keytab also stores the principal name associated with each key. This means that a krb5 keytab which contained keys of identical kvno and enctype, but for different principals, would not be representable as a <i>KeyFileExt</i>. <b>akeyconvert</b> detects such a situation and does not perform any key conversions until the conflict is removed.</p>
<p>Many of the concerns given in <b>asetkey</b>(8) regarding extracting new Kerberos keys with &quot;ktadd&quot; are also applicable to changes involving the <i>rxkad.keytab</i>.</p> <h2>EXAMPLES</h2>
<p>In a cell which is using the rxkad-k5 extension, the following command will read the newest keys from the <i>rxkad.keytab</i> and write them to the <i>KeyFileExt</i> in the appropriate format.</p>

<pre>    % akeyconvert
</pre>
<p>In a cell which has a key of kvno 2 and enctype aes128-cts-hmac-sha1-96 for both afs/example.com@EXAMPLE.COM and a different key with the same kvno and enctype but for the principal afs@EXAMPLE.COM, <b>akeyconvert</b> will detect the kvno/enctype collision and refuse to continue. The appropriate Kerberos keytab-manipulation tools should be used to generate a new key (of higher kvno) for one of the colliding principals and remove the old (colliding) key for that principal before <b>akeyconvert</b> is used.</p>

<pre>    % akeyconvert -all
    Duplicate kvno/enctype 2/17
    FATAL: duplicate key identifiers found.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be able to read the <i>rxkad.keytab</i> and write the <i>KeyFile</i> and <i>KeyFileExt</i>, normally <i>/etc/openafs/server/KeyFile</i> and <i>/etc/openafs/server/KeyFileExt</i>. In practice, this means that the issuer must be the local superuser &quot;root&quot; on the AFS file server or database server.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>asetkey</b>(8),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015 Massachusetts Institute of Technology.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Benjamin Kaduk for OpenAFS.</p>
