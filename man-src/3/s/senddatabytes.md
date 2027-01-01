---
title: "SendDataBytes(3)"
name: "senddatabytes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-senddatabytes/"
description: "SendDataBytes – write data"
---

<p>SendDataBytes – write data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendDataBytes(int board_desc, const void *data, long count, int eot_mode);</code></pre><h2>DESCRIPTION</h2>
<p>SendDataBytes() writes data to the bus. One or more devices must have already been addressed as listener (and the board as talker) before calling this function. Addressing may be accomplished with the SendSetup() function.</p>
<p><i>count</i> bytes are written from the array specified by <i>data</i>. The <i>eot_mode</i> argument specifies how the message should be terminated, and may be any of the following values:</p>
<p><b>Table 12. eot modes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>description</b></td> </tr> <tr> <td>NULLend</td> <td>0</td> <td>Do not assert EOI or add a newline at the end of the write.</td> </tr> <tr> <td>DABend</td> <td>1</td> <td>Assert EOI with the last byte of the write.</td> </tr> <tr> <td>NLend</td> <td>2</td> <td>Append a newline, and assert EOI with the newline at the end of the write.</td> </tr>
</table>

<p>You may find it simpler to use the slightly higher level functions <br/> Send() or SendList(), since they does not require addressing and writing of data to be performed separately.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
