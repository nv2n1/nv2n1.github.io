---
title: "nfsdclnts(8)"
name: "nfsdclnts"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsdclnts/"
description: "nfsdclnts – print various nfs client information for knfsd server."
---

<p>nfsdclnts – print various nfs client information for knfsd server.</p> <h2>SYNOPSIS</h2>
<pre><code>nfsdclnts [-h] [-t type] [--clientinfo] [--hostname] [-q]</code></pre><h2>DESCRIPTION</h2>
<p>The nfsdclnts(8) command parses the content present in /proc/fs/nfsd/clients/ directories. nfsdclnts(8) displays files which are open, locked, delegated by the nfs-client. It also prints useful client information such as hostname, clientID, NFS version mounted by the nfs-client.</p> <h2>OPTIONS</h2>
<p><b>-t, --type</b>=TYPE</p>
<p>Specify the type of file to be displayed. Takes only one TYPE at a time.</p><p><i>open</i>, <i>lock</i>, <i>deleg</i>, <i>layout</i>, or <i>all</i></p>
<p>open: displays the open files by nfs-client(s).</p>
<p>lock: displays the files locked by nfs-client(s).</p>
<p>layout: displays the files for which layout is given.</p>
<p>deleg: displays delegated files information and delegation type.</p>
<p>all: prints all the above type.</p> <p><b>--clientinfo</b></p>
<p>displays various nfs-client info fields such as version of nfs mounted at nfs-client and clientID.</p>
<p><b>--hostname</b></p>
<p>Print hostname of nfs-client instead of ip-address.</p>
<p><b>-q, --quiet</b></p>
<p>Hide the header information.</p>
<p><b>-v, --verbose</b></p>
<p>Verbose operation, show debug messages.</p>
<p><b>-f, --file</b></p>
<p>Instead of processing all client directories under /proc/fs/nfsd/clients, one can provide a specific states file to process. One should make sure that info file resides in the same directory as states file. If the info file is not valid or present the fields would be marked as &quot;N/A&quot;.</p>
<p><b>-h, --help</b></p>
<p>Print help explaining the command line options.</p> <h2>EXAMPLES</h2>
<p><b>nfsdclnts --type open</b></p>
<p>List all files with open type only.</p>
 <pre>Inode number | Type   | Access | Deny | ip address            | Filename
33823232     | open   | r-     | --   | [::1]:757             | testfile</pre> <p><b>nfsdclnts --type deleg</b></p>
<p>List all files with deleg type only.</p>
 <pre>Inode number | Type   | Access | ip address            | Filename
33823232     | deleg  | r      | [::1]:757             | testfile</pre> <p><b>nfsdclnts --hostname</b></p>
<p>Print hostname instead of ip-address.</p>
 <pre>Inode number | Type   | Access | Deny | Hostname              | Filename
33823232     | open   | r-     | --   | nfs-server            | testfile
33823232     | deleg  | r      |      | nfs-server            | testfile</pre> <p><b>nfsdclnts --clientinfo</b></p>
<p>Print client information.</p>
 <pre>Inode number | Type   | Access | Deny | ip address            | Client ID           | vers | Filename
33823232     | open   | r-     | --   | [::1]:757             | 0xc79a009f5eb65e84  | 4.2  | testfile
33823232     | deleg  | r      |      | [::1]:757             | 0xc79a009f5eb65e84  | 4.2  | testfile</pre> <p><b>nfsdclnts --file /proc/fs/nfsd/clients/3/states -t open</b></p>
<p>Process specific states file.</p>
 <pre>Inode number | Type   | Access | Deny | ip address            | Client ID           | vers | Filename
33823232     | open   | r-     | --   | [::1]:757             | 0xc79a009f5eb65e84  | 4.2  | testfile</pre> <p><b>nfsdclnts --quiet --hostname</b></p>
<p>Hide the header information.</p>
 <pre>33823232     | open   | r-     | --   | nfs-server            | testfile
33823232     | deleg  | r      |      | nfs-server            | testfile</pre> <h2>FILES</h2>
<p><b>/proc/fs/nfsd/clients/</b></p>
<p>Displays basic information about each NFSv4 client.</p>
<p><b>/proc/fs/nfsd/clients/#/info</b></p>
<p>Displays information about all the opens held by the given client, including open modes, device numbers, inode numbers, and open owners.</p>
<p><b>/proc/fs/nfsd/clients/#/states</b></p> <h2>NOTES</h2>
<p>/proc/fs/nfsd/clients/ support was initially introduced in 5.3 kernel and is only implemented for mount points using NFSv4.</p> <h2>BUGS</h2>
<p>Please report any BUGs to <i></i> &lt;linux-nfs@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nfsd/">nfsd</a></b>(8), <b><a href="/docs/linux/man/8-exportfs/">exportfs</a></b>(8), <b><a href="/docs/linux/man/8-idmapd/">idmapd</a></b>(8), <b><a href="/docs/linux/man/8-statd/">statd</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Achilles Gaikwad &lt;agaikwad@redhat.com&gt; and Kenneth D'souza &lt;kdsouza@redhat.com&gt;</p>
