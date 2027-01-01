---
title: "atNetworkPath(3)"
name: "atnetworkpath"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atnetworkpath/"
description: "atNetworkPath, atLocalPath – network path handling"
---

<p>atNetworkPath, atLocalPath – network path handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
char* atNetworkPath (Af_key *aso);
char* atLocalPath (char *networkPath);</code></pre><h2>DESCRIPTION</h2>
<p><i>atNetworkPath</i> returns a network wide unique pathname for <i>aso</i>. The pathname has the following structure <br/> <b>&lt;hostname&gt;:&lt;canonical_pathname&gt;@&lt;version&gt;</b>. <br/> Hostname is the name of the host controlling the device, where <i>aso</i> is stored. the canonical pathname is the real pathname (without symbolic links), where the object is located on that host. The version number, including the introducing at-sign (@) is optional. For busy versions, it may be missing or the string busy<i></i></p>
<p><i>atLocalPath</i> maps a network path name to a local path name. When the host information in the network path denotes a remote host, atLocalPath looks up /etc/mtab for a mapping of the network canonical pathname to a local path. The resulting pathname is a local pathname in bound notation <br/> <b>&lt;pathname&gt;[version]</b> <br/> with the version number added in brackets. It may be converted into an ASO descriptor by calling atBindVersion (manual page atbind(3)).</p> <h2>RETURN VALUE</h2>
<p>Both functions return the resulting string in static memory. The result will be overwritten on a subsequent call. On failure, a null pointer is returned.</p> <h2>SEE ALSO</h2>
<p>atbind(3)</p> <h2>FILES</h2>
<p>/etc/mtab</p>
