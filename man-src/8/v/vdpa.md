---
title: "vdpa(8)"
name: "vdpa"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdpa/"
description: "vdpa – vdpa management tool"
---

<p>vdpa – vdpa management tool</p> <h2>SYNOPSIS</h2>
<pre><code>vdpa [ OPTIONS ] { dev|mgmtdev } {
    COMMAND | help }</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b> --Version</b></dt> 
<dd>Print the version of the <b>vdpa</b> utility and exit.  </dd> 
<dt><b>-j</b>,<b> --json</b></dt> 
<dd>Generate JSON output.  </dd> 
<dt><b>-p</b>,<b> --pretty</b></dt> 
<dd>When combined with -j generate pretty JSON output.  </dd>
</dl> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>dev</b></dt> 
<dd>- vdpa device.  </dd> 
<dt><b>mgmtdev</b></dt> 
<dd>- vdpa management device.  </dd>
</dl> <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. It is possible to <b>show</b> (or <b>list</b> ) objects. The <b>help</b> command is available for all objects. It prints out a list of available commands and argument syntax conventions.</p>
<p>If no command is given, some default command is assumed. Usually it is <b>show</b> or, if the objects of this class cannot be listed, <b>help</b>.</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vdpa-dev/">vdpa-dev</a></b>(8), <b><a href="/docs/linux/man/8-vdpa-mgmtdev/">vdpa-mgmtdev</a></b>(8),</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Parav Pandit &lt;parav@nvidia.com&gt;</p>
