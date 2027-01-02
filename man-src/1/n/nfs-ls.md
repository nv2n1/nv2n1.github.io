---
title: "nfs-ls(1)"
name: "nfs-ls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfs-ls/"
description: "nfs-ls – Utility to list NFS servers, exports and directories"
---

<p>nfs-ls – Utility to list NFS servers, exports and directories</p> <h2>SYNOPSIS</h2>
<p>nfs-ls [ OPTIONS ] &lt;NFS-URL&gt;</p><p>nfs-ls [-R --recursive] [-s --summary] [-D --discovery] [-? --help] [--usage]</p><h2>DESCRIPTION</h2>
<p>nfs-ls is a utility to list NFS servers, exports or directories.</p>
<p>Example: List the content of a directory on the NFS server</p>
 <pre>$ nfs-ls nfs://127.0.0.1/data/tmp
-rwxrwxr-x  1  1000  1000      1190802 a.out
-rwxr-xr-x  1  1000  1000           13 foo123.copy
-rwxrwxrwx  1  1000  1000            8 foo123.writtenx
      </pre>  <h2>OPTIONS</h2>
<p>-s --summary</p>
<p>Print a summary line at the end of output.</p>
<p>-R --recursive</p>
<p>Recursive listing of the specified URL.</p>
<p>-D --discovery;</p>
<p>This option is used to discover local NFS servers and to list the exports for specific servers.</p><p>When used with the 'nfs://' URL the command will try to detect all local NFS servers and will list their IPs.</p>
<p>When used with a 'nfs://server' the command will list all the exports on the specified server.</p>
<p>Example: Discover and list all local NFS servers</p>
 <pre>$ nfs-ls -D nfs://
nfs://10.10.10.10
nfs://10.0.0.10
	    </pre> <p>Example: List the exports for a server</p>
 <pre>$ nfs-ls -D nfs://10.10.10.10
nfs://10.10.10.10/foo
nfs://10.10.10.10/bar
	    </pre>  <p>-? --help</p>
<p>Display basic help text.</p>
<p>--usage</p>
<p>Display basic usage text.</p> <h2>SEE ALSO</h2>
<p><b>http://github.com/sahlberg/libnfs</b></p>
