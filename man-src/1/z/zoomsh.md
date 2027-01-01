---
title: "zoomsh(1)"
name: "zoomsh"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zoomsh/"
description: "zoomsh – ZOOM shell"
---

<p>zoomsh – ZOOM shell</p> <h2>SYNOPSIS</h2>
<pre><code>zoomsh [-a apdufile] [-e] [-v loglevel] [commands...]</code></pre><h2>DESCRIPTION</h2>
<p><b>zoomsh</b> is a ZOOM client with a simple command line interface. The client demonstrates the ZOOM API and is useful for testing targets.</p>
<p>You may pass one or more commands to <b>zoomsh</b>. These commands are invoked first.</p> <h2>OPTIONS</h2>
<p>-a <i>apdufile</i></p>
<p>Logs protocol packages into apdufile (APDU log).</p>
<p>-e</p>
<p>Makes zoomsh stop processing commands as soon as an error occur. The exit code of zoomsh is 1 if error occurs; 0 otherwise.</p>
<p>-v <i>loglevel</i></p>
<p>Sets YAZ log level to <i>loglevel</i>.</p> <h2>EXAMPLES</h2>
<p>If you start the <b>yaz-ztest</b> in one console you can use the ZOOM shell as follows:</p>
 <pre>$ zoomsh
ZOOM&gt;connect localhost:9999
ZOOM&gt;search computer
localhost:9999: 7 hits
ZOOM&gt;show 0 1
1 Default USmarc
001    11224466
003 DLC
005 00000000000000.0
008 910710c19910701nju           00010 eng
010    $a    11224466
040    $a DLC $c DLC
050 00 $a 123-xyz
100 10 $a Jack Collins
245 10 $a How to program a computer
260 1  $a Penguin
263    $a 8710
300    $a p. cm.
ZOOM&gt;quit
    </pre> <p>You can also achieve the same result by passing the commands as arguments on a single command line:</p>
<p>$ zoomsh &quot;connect localhost:9999&quot; &quot;search computer&quot; &quot;show 0 1&quot; quit</p> <h2>COMMANDS</h2>
<p>connect <i>zurl</i></p>
<p>Connects to the target given by <i>zurl</i>.</p>
<p>close [<i>zurl</i>]</p>
<p>Closes connection to target given by <i>zurl</i> or all targets if <i>zurl</i> was omitted.</p>
<p>show [<i>start</i> [<i>count</i>]]</p>
<p>Displays count records starting at offset given by <i>start</i>. First records has offset 0 (unlike the Z39.50 protocol).</p>
<p>quit</p>
<p>Quits <b>zoomsh</b>.</p>
<p>set <i>name</i> [<i>value</i>]</p>
<p>Sets option <i>name</i> to <i>value</i>.</p>
<p>get <i>name</i></p>
<p>Prints value of option <i>name</i>.</p>
<p>help</p>
<p>Prints list of available commands.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7), <b>yaz-ztest</b>(8),</p>
<p>Section &quot;Building clients with ZOOM&quot; in the YAZ manual.</p>
<p><b>ZOOM home page</b>[1].</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ZOOM home page</dd>
</dl>
<p>http://zoom.z3950.org/</p>
