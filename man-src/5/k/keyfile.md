---
title: "KeyFile(5)"
name: "keyfile"
section: "5"
letter: "k"
url: "/docs/linux/man/5-keyfile/"
description: "KeyFile – Defines AFS server encryption keys"
---

<p>KeyFile – Defines AFS server encryption keys</p> <h2>DESCRIPTION</h2>
<p>The <i>KeyFile</i> file defines the server encryption keys that the AFS server processes running on the machine use to decrypt the tickets presented by clients during the mutual authentication process. AFS server processes perform privileged actions only for clients that possess a ticket encrypted with one of the keys from the file. The file must reside in the <i>/etc/openafs/server</i> directory on every server machine. For more detailed information on mutual authentication and server encryption keys, see the <i>OpenAFS Administration Guide</i>.</p>
<p>Each key has a corresponding a key version number that distinguishes it from the other keys. The tickets that clients present are also marked with a key version number to tell the server process which key to use to decrypt it. The <i>KeyFile</i> file must always include a key with the same key version number and contents as the key currently listed for the &quot;afs/<i>cell</i>&quot; principal in the associated Kerberos v5 realm or Authentication Database. (The principal &quot;afs&quot; may be used if the cell and realm names are the same, but adding the cell name to the principal is recommended even in this case. &quot;afs&quot; must be used as the principal name if the cell uses the Authentication Server rather than a Kerberos v5 realm.) The key must be a DES key; no stronger encryption type is supported.</p>
<p>The <i>KeyFile</i> file is in binary format, so always use either the <b>asetkey</b> command or the appropriate commands from the <b>bos</b> command suite to administer it:</p>
<ul> <li>The <b>asetkey add</b> or <b>bos addkey</b> command to add a new key.</li> <li>The <b>asetkey list</b> or <b>bos listkeys</b> command to display the keys.</li> <li>The <b>asetkey delete</b> or <b>bos removekey</b> command to remove a key from the file.</li>
</ul>
<p>The <b>asetkey</b> commands must be run on the same server as the <i>KeyFile</i> file to update. The <b>bos</b> commands may be run remotely. Normally, new keys should be added from a Kerberos v5 keytab using <b>asetkey add</b>. <b>bos addkey</b> is normally only used if the Authentication Server is in use instead of a Kerberos v5 realm.</p>
<p>In cells that use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory, it is customary to edit only the copy of the file stored on the system control machine. Otherwise, edit the file on each server machine individually.</p> <h2>CAUTIONS</h2>
<p>The most common error caused by changes to <i>KeyFile</i> is to add a key that does not match the corresponding key for the Kerberos v5 principal or Authentication Server database entry. Both the key and the key version number must match the key for the corresponding principal, either &quot;afs/<i>cell</i>&quot; or &quot;afs&quot;, in the Kerberos v5 realm or Authentication Database. For a Kerberos v5 realm, that principal must only have DES encryption types in the Kerberos KDC.</p>
<p>In the unusual case of using <b>bos addkey</b> to add a key with a known password matching a password used to generate Kerberos v5 keys, the keys in the Kerberos v5 KDC database must use &quot;afs3&quot; salt, not the default Kerberos v5 salt. The salt doesn't matter for the more normal procedure of extracting a keytab and then adding the key using <b>asetkey</b>.</p> <h2>SEE ALSO</h2>
<p><b>asetkey</b>(8), <b>bos_addkey</b>(8), <b>bos_listkeys</b>(8), <b>bos_removekey</b>(8), <b>kas_setpassword</b>(8), <b>upclient</b>(8), <b>upserver</b>(8)</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
