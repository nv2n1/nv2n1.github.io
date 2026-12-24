---
title: "lmhosts(5)"
name: "lmhosts"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lmhosts/"
description: "lmhosts – The Samba NetBIOS hosts file"
---

<p>lmhosts – The Samba NetBIOS hosts file</p> <h2>SYNOPSIS</h2>
<pre><code>lmhosts is the samba(7) NetBIOS name to IP address mapping
    file.</code></pre><h2>DESCRIPTION</h2>
<p>This file is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>lmhosts is the <i>Samba </i> NetBIOS name to IP address mapping file. It is very similar to the /etc/hosts file format, except that the hostname component must correspond to the NetBIOS naming format.</p> <h2>FILE FORMAT</h2>
<p>It is an ASCII file containing one line for NetBIOS name. The two fields on each line are separated from each other by white space. Any entry beginning with '#' is ignored. Each line in the lmhosts file contains the following information:</p> 
<p>•IP Address - in dotted decimal format.</p>

<p>•NetBIOS Name - This name format is a maximum fifteen character host name, with an optional trailing '#' character followed by the NetBIOS name type as two hexadecimal digits.</p><p>If the trailing '#' is omitted then the given IP address will be returned for all names that match the given name, whatever the NetBIOS name type in the lookup.</p>  <p>An example follows:</p>
 <pre>#
# Sample Samba lmhosts file.
#
192.9.200.1	TESTPC
192.9.200.20	NTSERVER#20
192.9.200.21	SAMBASERVER</pre> <p>Contains three IP to NetBIOS name mappings. The first and third will be returned for any queries for the names &quot;TESTPC&quot; and &quot;SAMBASERVER&quot; respectively, whatever the type component of the NetBIOS name requested.</p>
<p>The second mapping will be returned only when the &quot;0x20&quot; name type for a name &quot;NTSERVER&quot; is queried. Any other name type will not be resolved.</p>
<p>The default location of the lmhosts file is in the same directory as the <b>smb.conf</b>(5) file.</p> <h2>FILES</h2>
<p>lmhosts is loaded from the configuration directory. This is usually /etc/samba or /usr/local/samba/lib.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-smbclient/">smbclient</a></b>(1), <b>smb.conf</b>(5), and <b><a href="/docs/linux/man/8-smbpasswd/">smbpasswd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
