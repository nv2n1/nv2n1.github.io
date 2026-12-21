---
title: "tipc-media(8)"
name: "tipc-media"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-media/"
description: "tipc-media – list or modify media properties"
---

<p>tipc-media – list or modify media properties</p>
 <h2>SYNOPSIS</h2>
<p>tipc media set { priority PRIORITY | tolerance TOLERANCE | window WINDOW } media MEDIA</p><p>tipc media get { priority | tolerance | window } media MEDIA</p><p>tipc media list</p><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc media --help</b> will show media help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.</dd>
</dl> <h2>DESCRIPTION</h2> <h3>Media properties</h3>
<dl> 
<dt><b>priority</b></dt> 
<dd>Default link priority inherited by all bearers subsequently enabled on a media. For more info about link priority see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd> 
<dt><b>tolerance</b></dt> 
<dd>Default link tolerance inherited by all bearers subsequently enabled on a media. For more info about link tolerance see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd> 
<dt><b>window</b></dt> 
<dd>Default link window inherited by all bearers subsequently enabled on a media. For more info about link window see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
