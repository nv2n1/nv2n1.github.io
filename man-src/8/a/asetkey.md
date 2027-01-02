---
title: "asetkey(8)"
name: "asetkey"
section: "8"
letter: "a"
url: "/docs/linux/man/8-asetkey/"
description: "asetkey – Add a key from a keytab to an AFS KeyFile or KeyFileExt"
---

<p>asetkey – Add a key from a keytab to an AFS KeyFile or KeyFileExt</p> <h2>SYNOPSIS</h2>
<p>asetkey add &lt;kvno&gt; &lt;keyfile&gt; &lt;principal&gt;</p><p>asetkey add &lt;kvno&gt; &lt;key&gt;</p><p>asetkey add &lt;type&gt; &lt;kvno&gt; &lt;subtype&gt; &lt;key&gt;</p><p>asetkey add &lt;type&gt; &lt;kvno&gt; &lt;subtype&gt; &lt;keyfile&gt; &lt;princ&gt;</p><p>asetkey delete &lt;kvno&gt;</p><p>asetkey delete &lt;type&gt; &lt;kvno&gt;</p><p>asetkey delete &lt;type&gt; &lt;kvno&gt; &lt;subtype&gt;</p><p>asetkey list</p><h2>DESCRIPTION</h2>
<p>The <b>asetkey</b> command is used to add a key to an AFS KeyFile or KeyFileExt from a Kerberos keytab. It is similar to <b>bos addkey</b> except that it must be run locally on the system where the KeyFile or KeyFileExt is located and it takes the new key from a Kerberos 5 keytab rather than prompting for the password.</p>
<p><b>asetkey delete</b> can be used to delete a key (similar to <b>bos</b> <b>removekeys</b>), and <b>asetkey list</b> will list the keys in a KeyFile and the keys in a KeyFileExt (similar to <b>bos listkeys</b>, but more fully featured, since <b>bos listkeys</b> cannot list the contents of a KeyFileExt).</p>
<p><b>asetkey</b> is used when authentication for an AFS cell is provided by a Kerberos 5 KDC rather than the deprecated <b>kaserver</b>. The key for the &quot;afs&quot; or &quot;afs/<i>cell name</i>&quot; principal in the Kerberos 5 KDC must match the key stored in the AFS KeyFileExt on all AFS database servers and file servers. This is done by creating a keytab containing that key using the standard Kerberos commands (generally the &quot;ktadd&quot; function of the <b>kadmin</b> command) and then, on each AFS database server and file server, adding that key to the KeyFileExt with <b>asetkey add</b>. The <i>kvno</i> chosen should match the kvno in the Kerberos KDC (checked with <b>kvno</b> or the &quot;getprinc&quot; function of <b>kadmin</b>). <i>principal</i> should be the name of the AFS principal in the keytab, which must be either &quot;afs&quot; or &quot;afs/<i>cell name</i>&quot;.</p> <h2>CAUTIONS</h2>
<p>Historically, AFS only supported des-cbc-crc:v4 Kerberos keys. In environments which have not been upgraded to use the rxkad-k5 extension, when creating the keytab with &quot;ktadd&quot;, you must pass &quot;-e des-cbc-crc:v4&quot; to force the encryption type. Otherwise, AFS authentication may not work.</p>
<p>As soon as a new keytab is created with &quot;ktadd&quot;, new AFS service tickets will use the new key. However, tokens formed from those service tickets will only work if the new key is present in the KeyFileExt on the AFS file server. There is therefore an outage window between when the new keytab is created and when the key had been added to the KeyFileExt of all AFS servers with <b>asetkey</b>, during which newly obtained AFS tokens will not work properly.</p>
<p>All of the KeyFileExt entries must match the key in the Kerberos KDC, but each time &quot;ktadd&quot; is run, it creates a new key. Some secure mechanism must be used to distribute the KeyFileExt to all servers, or the same keytab must be used with <b>asetkey</b> on each server.</p> <h2>EXAMPLES</h2>
<p>In a cell which is using the rxkad-k5 extension, the following commands create a new keytab for the principal &quot;afs/<i>cell name</i>&quot; and then import its keys into the KeyFileExt. Note the kvno in the output from &quot;ktadd&quot;. The values 18, 17, and 16 are the assigned numbers corresponding to the kerberos enctypes in the keytab. These numbers can be determined from your system's krb5 headers.</p>

<pre>    % kadmin
    Authenticating as principal kaduk/admin@ZONE.MIT.EDU with password.
    Password for kaduk/admin@ZONE.MIT.EDU:
    kadmin:  ktadd -k /tmp/afs.keytab afs/disarray.mit.edu
    Entry for principal afs/disarray.mit.edu with kvno 4, encryption type
    aes256-cts-hmac-sha1-96 added to keytab WRFILE:/tmp/afs.keytab.
    Entry for principal afs/disarray.mit.edu with kvno 4, encryption type
    aes128-cts-hmac-sha1-96 added to keytab WRFILE:/tmp/afs.keytab.
    Entry for principal afs/disarray.mit.edu with kvno 4, encryption type
    des3-cbc-sha1 added to keytab WRFILE:/tmp/afs.keytab.
    kadmin:  exit
    % asetkey add rxkad_krb5 4 18 /tmp/afs.keytab afs/disarray.mit.edu
    % asetkey add rxkad_krb5 4 17 /tmp/afs.keytab afs/disarray.mit.edu
    % asetkey add rxkad_krb5 4 16 /tmp/afs.keytab afs/disarray.mit.edu
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be able to read (for <b>asetkey list</b>) and write (for <b>asetkey add</b> and <b>asetkey delete</b>) the KeyFileExt, normally <i>/etc/openafs/server/KeyFileExt</i>. In practice, this means that the issuer must be the local superuser &quot;root&quot; on the AFS file server or database server. For <b>asetkey add</b>, the issuer must also be able to read the specified keytab file.</p> <h2>HISTORICAL COMPATIBILITY</h2>
<p>A modern AFS cell should be using the rxkad-k5 extension, or risks terribly insecure operation (complete cell compromise for $100 in 1 day). The keys used for rxkad-k5 operation are stored in the KeyFileExt. Cells not using the rxkad-k5 extension (i.e., stock rxkad) use keys of the des-cbc-crc encryption type, which are stored in the KeyFile.</p>
<p><b>asetkey</b> retains the functionality needed to support stock rxkad operation, but its use is disrecommended. A bare 8-byte hex key can be added with</p>

<pre>    % asetkey add I&lt;kvno&gt; I&lt;key&gt;
</pre>
<p><i>key</i> should be an 8 byte hex representation. An example using a kvno of 3:</p>

<pre>    % asetkey add 3 80b6a7cd7a9dadb6
</pre>
<p>The following commands create a new keytab for the principal &quot;afs&quot; and then import the key into the KeyFile. Note the kvno in the output from &quot;ktadd&quot;.</p>

<pre>    % kadmin
    Authenticating as principal rra/admin@stanford.edu with password.
    Password for rra/admin@stanford.edu:
    kadmin:  ktadd -k /tmp/afs.keytab -e des-cbc-crc:v4 afs
    Entry for principal afs with kvno 3, encryption type DES cbc mode
    with CRC-32 added to keytab WRFILE:/tmp/afs.keytab.
    kadmin:  exit
    % asetkey add 3 /tmp/afs.keytab afs
</pre>
<p>You may want to use &quot;afs/<i>cell name</i>&quot; instead of &quot;afs&quot;, particularly if you may have multiple AFS cells for a single Kerberos realm.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>bos_addkey</b>(8), <b>bos_listkeys</b>(8), <b>bos_removekey</b>(8), <b>kadmin</b>(8), <b><a href="/docs/linux/man/1-kvno/">kvno</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Russ Allbery &lt;rra@stanford.edu&gt; Copyright 2013,2015 Massachusetts Institute of Technology</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Russ Allbery for OpenAFS and updated for the rxkad-k5 extension by Benjamin Kaduk.</p>
