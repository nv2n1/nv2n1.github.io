---
title: "ThisCell(5)"
name: "thiscell"
section: "5"
letter: "t"
url: "/docs/linux/man/5-thiscell/"
description: "ThisCell – Defines the local cell name"
---

<p>ThisCell – Defines the local cell name</p> <h2>DESCRIPTION</h2>
<p>The <i>ThisCell</i> file defines the local cell name. There are two versions of this file, one for a AFS client and one for an AFS server.</p> <h3>Client ThisCell</h3>
<p>The client version of the <i>ThisCell</i> file defines the complete Internet domain-style name (for example, &quot;example.com&quot;) of the cell to which the local client machine belongs. It must reside in the <i>/etc/openafs</i> directory on every AFS client machine. To change a client machine's cell membership, edit the file and reboot the machine.</p>
<p>The file is in ASCII format and contains a character string on a single line. The <i>OpenAFS Quick Start Guide</i> instructs the administrator to create it during the installation of each client machine.</p>
<p>The client machine's cell membership determines three defaults important to its functioning:</p>
<dl> 
<dt>•</dt> 
<dd>The cell in which the machine's users authenticate by default. The effect is two-fold:</dd>
</dl> <ul> <li>The AFS-modified login utilities and the klog command interpreter contact an Authentication Server in the cell named in the <i>ThisCell</i> file (unless <b>-cell</b> argument to the <b>klog</b> command specifies an alternate cell).</li> <li>The command interpreters combine the cell name with the password that the user provides, generating an encryption key from the combination. For authentication to succeed, both the cell name and password must match the ones used to generate the user's encryption key stored in the Authentication Database.</li>
</ul> 
<ul> <li>The cell the Cache Manager considers its local, or home, cell. By default, the Cache Manager allows programs that reside in its home cell to run with setuid permission, but not programs from foreign cells. For more details, see the <b>fs getcellstatus</b> and <b>fs setcell</b> reference pages.</li> <li>Which AFS server processes the local AFS command interpreters contact by default as they execute commands issued on the machine.</li>
</ul>
<p>The client version of the <i>ThisCell</i> file is distinct from the server version, which resides in the <i>/etc/openafs/server</i> directory on each AFS server machine. If a server machine also runs as a client, it is acceptable for the server and client versions of the file on the same machine to name different cells. However, the behavior that results from this configuration can be more confusing than useful.</p> <h3>Server ThisCell</h3>
<p>The server version of the <i>ThisCell</i> file defines the complete Internet domain-style name (for example, &quot;example.com&quot;) of the cell to which the server machine belongs. It must reside in the <i>/etc/openafs/server</i> directory on every AFS server machine.</p>
<p>The file is in ASCII format and contains a character string on a single line. The initial version of the file is created with the <b>bos</b> <b>setcellname</b> command during the installation of the cell's first file server machine, and the <i>OpenAFS Quick Start Guide</i> includes instructions for copying it over to additional server machine during their installation.</p>
<p>The only reason to edit the file is as part of changing the cell's name, which is strongly discouraged because of the large number of configuration changes involved. In particular, changing the cell name requires rebuilding the entire Authentication Database, because the Authentication Server combines the cell name it finds in this file with each user and server password and converts the combination into an encryption key before recording it in the Database.</p> <h2>SEE ALSO</h2>
<p><b>bos_setcellname</b>(8), <b>fs_getcellstatus</b>(1), <b>fs_setcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
