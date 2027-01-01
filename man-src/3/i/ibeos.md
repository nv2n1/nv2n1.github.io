---
title: "ibeos(3)"
name: "ibeos"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibeos/"
description: "ibeos – set end-of-string mode (board or device)"
---

<p>ibeos – set end-of-string mode (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibeos(int ud, int eosmode);</code></pre><h2>DESCRIPTION</h2>
<p>ibeos() is used to set the end-of-string character and mode. The least significant 8 bits of <i>eosmode</i> specify the eos character. You may also bitwise-or one or more of the following bits to set the eos mode:</p>
<p><b>Table 7. End-of-String Mode Bits</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value (hexadecimal)</b></td> <td><b>meaning</b></td> </tr> <tr> <td>REOS</td> <td>0x400</td> <td>Enable termination of reads when eos character is received.</td> </tr> <tr> <td>XEOS</td> <td>0x800</td> <td>Assert the EOI line whenever the eos character is sent during writes.</td> </tr> <tr> <td>BIN</td> <td>0x1000</td> <td>Match eos character using all 8 bits (instead of only looking at 	the 7 least significant bits).</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The value of <br/> ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
