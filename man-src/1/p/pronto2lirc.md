---
title: "pronto2lirc(1)"
name: "pronto2lirc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pronto2lirc/"
description: "pronto2lirc – convert pronto-encoded data to lircd.conf format"
---

<p>pronto2lirc – convert pronto-encoded data to lircd.conf format</p> <h2>SYNOPSIS</h2>
<pre><code>pronto2lirc &lt;inputfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Converts an input file to a lircd.conf formatted file. Inputfile can be:</p>
<ul> <li>An xml file output by CCFTools/CCFDecompiler.</li> <li>Text file where each line contains the name of the button and all codes associated with it: <pre>         Button1:0000 00ac 000b 00de ...
<i>pronto2lirc</i> writes the result as a lircd.conf file  to the current
directory containing all the Pronto codes extracted from the input file.
    </pre> </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a>(5)</p>
