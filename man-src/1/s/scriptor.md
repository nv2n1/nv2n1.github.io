---
title: "scriptor(1)"
name: "scriptor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptor/"
description: "scriptor – Perl script to send commands to a smart card"
---

<p>scriptor – Perl script to send commands to a smart card</p> <h2>SYNOPSIS</h2>
<pre><code>scriptor [-h] [-r reader] [-p protocol] [-u] [file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>scriptor</b> command.</p>
<p><b>scriptor</b> is a program that sends commands to a smart card using a batch file or stdin.</p> <h2>OPTIONS</h2>
<p>A description of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-r reader</b></dt> 
<dd>Use the indicated reader. By default the first PC/SC reader is used.</dd> 
<dt><b>-p protocol</b></dt> 
<dd>Use the indicated protocol. Accepted values are T=0 and T=1. By default T=0 is used.</dd> 
<dt><b>-u</b></dt> 
<dd>Use unbuffered stdout.</dd> 
<dt><b>file</b></dt> 
<dd>Use the file instead of stdin to read commands (APDUs) <p>The commands are of the form: <br/> CLA INS P1 P2 Lc [data] [le] <br/> reset <br/> # comment</p> <p>Example:</p> <p> <br/> # reset the card <br/> reset</p> <p> <br/> # Select MF 3F00 <br/> A0 A4 00 00 02 3F 00</p> <p> <br/> # Get Response <br/> # 17 is the value of second SW from the previous command <br/> A0 C0 00 00 17</p> <p> <br/> # Select DF Telecom (7F10) <br/> A0 A4 00 00 02 7F 10</p> <p> <br/> # Get Response <br/> A0 C0 00 00 17</p> <p> <br/> # Select EF_ADN (6F3A) (Abbreviated Dialing Numbers) <br/> A0 A4 00 00 02 6F 3A</p> <p> <br/> # Get Response <br/> A0 C0 00 00 0F</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pcscd/">pcscd</a></b>(8),<b>gscriptor</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ludovic Rousseau &lt;rousseau@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
