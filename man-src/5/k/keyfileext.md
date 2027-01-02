---
title: "KeyFileExt(5)"
name: "keyfileext"
section: "5"
letter: "k"
url: "/docs/linux/man/5-keyfileext/"
description: "KeyFileExt – Defines extended AFS server encryption keys"
---

<p>KeyFileExt – Defines extended AFS server encryption keys</p> <h2>DESCRIPTION</h2>
<p>The <i>KeyFileExt</i> file defines some of the server encryption keys that the AFS server processes running on the machine use to decrypt the tickets presented by clients during the mutual authentication process. AFS server processes perform privileged actions only for clients that possess a ticket encrypted with one of the keys from the <i>KeyFile</i> or <i>KeyFileExt</i>. The file must reside in the <i>/etc/openafs/server</i> directory on every server machine. For more detailed information on mutual authentication and server encryption keys, see the <i>OpenAFS Administration Guide</i>.</p>
<p>Each key has a corresponding key version number and encryption type that distinguishes it from the other keys. The tickets that clients present are also marked with a key version number and encryption type to tell the server process which key to use to decrypt it. The <i>KeyFileExt</i> file must always include a key with the same key version number and encryption type and contents as the key currently listed for the &quot;afs/<i>cell</i>&quot; principal in the associated Kerberos v5 realm. (The principal &quot;afs&quot; may be used if the cell and realm names are the same, but adding the cell name to the principal is recommended even in this case.) Keys in the <i>KeyFile</i> must be DES keys; keys of stronger encryption types (such as those used by the rxkad-k5 extension) are contained in the <i>KeyFileExt</i>.</p>
<p>The <i>KeyFileExt</i> file is in binary format, so always use the <b>asetkey</b> command to administer it:</p>
<ul> <li>The <b>asetkey add</b> command to add a new key.</li> <li>The <b>asetkey list</b> command to display the keys.</li> <li>The <b>asetkey delete</b> command to remove a key from the file.</li>
</ul>
<p>The <b>asetkey</b> commands must be run on the same server as the <i>KeyFileExt</i> file to update. Normally, new keys should be added from a Kerberos v5 keytab using <b>asetkey add</b>.</p>
<p>The file should be edited on each server machine.</p> <h2>CAUTIONS</h2>
<p>The most common error caused by changes to <i>KeyFileExt</i> is to add a key that does not match the corresponding key for the Kerberos v5 principal or Authentication Server database entry. Both the key and the key version number must match the key for the corresponding principal, either &quot;afs/<i>cell</i>&quot; or &quot;afs&quot;, in the Kerberos v5 realm. Using <b>asetkey</b>(8) to add rxkad-k5 keys to the <i>KeyFileExt</i> also requires specifying a krb5 encryption type number. Since the encryption type must be specified by its number (not a symbolic or string name), care must be taken to determine the correct encryption type to add.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>asetkey</b>(8),</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation, 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved. Massachusetts Institute of Technology, 2015.</p>
