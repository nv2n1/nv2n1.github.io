---
title: "elbpcom(1)"
name: "elbpcom"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elbpcom/"
description: "elbpcom – Communicate with Mesa ethernet cards"
---

<p>elbpcom – Communicate with Mesa ethernet cards</p> <h2>SYNOPSIS</h2>
<p>Common options:</p><table> <tr> <td><code>elbpcom</code></td> <td><b>[--ip=</b><i>IP</i><b>]</b> <b>[--port=</b><i>PORT</i><b>]</b> <b>[--timeout=</b><i>TIMEOUT</i><b>]</b> <b>[--space=</b><i>MEMSPACE</i><b>]</b> <b>[--size=</b><i>TRANSFER_SIZE</i><b>]</b></td> </tr>
</table><p>Reading data:</p><table> <tr> <td><code>elbpcom</code></td> <td><b>[</b><i>common options</i><b>]</b> <b>[--info]</b> <b>--address=</b><i>ADDRESS</i> <b>--read=</b><i>LENGTH</i></td> </tr>
</table><p>Writing data:</p><table> <tr> <td><code>elbpcom</code></td> <td><b>[</b><i>common options</i><b>]</b> <b>--address=</b><i>ADDRESS</i> <b>--write=</b><i>HEXDATA</i></td> </tr>
</table><p>Read and decode memory space info area:</p><table> <tr> <td><code>elbpcom</code></td> <td><b>[--space=</b><i>MEMSPACE</i><b>]</b> <b>--read-info</b></td> </tr>
</table><p>Sending arbitrary packets:</p><table> <tr> <td><code>elbpcom</code></td> <td><b>[</b><i>common options</i><b>]</b> <i>HEXDATA</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Read or write data from a Mesa ethernet card that uses the LBP16 protocol, such as the 7I80. This can be useful for performing certain low-level tasks.</p>
<p>For more information about the meaning of each address space, see the card documentation. Incorrect use of this utility can have negative effects such as changing the board's IP address or even corrupting the FPGA bitfile in the eeprom. For some tasks, such as updating FPGA bitfiles and setting IP addresses, <b>mesaflash</b>(1) is a more appropriate tool.</p>
<p>If not specified, the default values are</p>
<p><b>--ip=</b><i>192.168.1.121</i> <b>--port=</b><i>27181</i> <b>--timeout=</b><i>.2</i> <b>--space=</b><i>0</i> <b>--size=</b><i>0</i></p>
<p>If the <b>--size</b> argument <i>TRANSFER_SIZE</i> is 0, elbpcom will look up the preferred transfer size of the space in the space's info area.</p>
<p>This example demonstrates reading the HOSTMOT2 identifying string from the IDROM in space 0:</p> <pre>$ elbpcom --address 0x104 --read 8
&gt; 82420401
&lt; 484f53544d4f5432
      HOSTMOT2</pre><p>First the request is shown in hex. Then the response (if any) is shown in hex. Finally, the response is shown in ASCII, with &quot;.&quot; replacing any non-ASCII characters. This is similar to the following invocations of mesaflash:</p><pre>$ ./mesaflash  --device 7i80 --rpo 0x104
54534F48
$ ./mesaflash  --device 7i80 --rpo 0x108
32544F4D</pre><p>but notice its different treatment of byte order.</p> <h2>SEE ALSO</h2>
<p><b>mesaflash</b>(1), <b>hostmot2</b>(9), <b>hm2_eth</b>(9), <a href="http://www.mesanet.com">Mesa's documentation for the Anything I/O boards</a>.</p>
