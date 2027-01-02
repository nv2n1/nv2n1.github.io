---
title: "iox-introspection-client(1)"
name: "iox-introspection-client"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iox-introspection-client/"
description: "iox-introspection-client – Iceoryx debugging and monitoring client"
---

<p>iox-introspection-client – Iceoryx debugging and monitoring client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iox-introspection-client</code></td> <td>[<b>-t</b> <i>PERIOD</i>] [<i>SUBSCRIPTION</i>]</td> </tr>
</table><h2>OPTIONS</h2> <h3>Subscription</h3>
<dl> 
<dt><b>--all</b></dt> 
<dd>subscribe to all available introspection data</dd> 
<dt><b>--mempool</b></dt> 
<dd>subscribe to mempool introspection data</dd> 
<dt><b>--port</b></dt> 
<dd>subscribe to port introspection data</dd> 
<dt><b>--process</b></dt> 
<dd>subscribe to process introspection data</dd>
</dl> <h3>Other</h3>
<dl> 
<dt><b>-t</b><i>PERIOD</i><b>, </b>--time<b><i>PERIOD</i></b></dt> 
<dd>Update period in millseconds. Valid values range from 500 to 10000. Default is 1000.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>iox-roudi</b>(1)</p> <h2>NOTE</h2>
<p>This manual page was written for Debian by Timo Röhling and may be used without restriction.</p>
