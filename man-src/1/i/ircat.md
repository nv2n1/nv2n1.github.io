---

title: "ircat(1)"
name: "ircat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ircat/"
description: "ircat – print strings when pressing buttons"
---

<p>ircat – print strings when pressing buttons</p> <h2>SYNOPSIS</h2>
<pre><code>ircat [options] &lt;prog&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program prints config strings to standard output. It can be used to provide remote control input to scripts and to debug your .lircrc file.</p>
<p>The argument to the program is the program name, as it appears in the prog entries in .lircrc.</p>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-c</b> <b>--config=</b>&lt;<i>file</i>&gt;</dt> 
<dd>Set config file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If .lircrc contains:</p>

<pre>begin
        prog = myprog
        button = KEY_CHANNELUP
        config = next_file
end</pre>
<p>then</p>

<pre>$ ircat myprog</pre>
<p>will print &quot;next_file&quot; (followed by newline) every time the button bound to KEY_CHANNELUP is pressed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LIRC_SOCKET_PATH</b></dt> 
<dd>The <b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b> output socket used to retrieve data. Defaults to /var/run/lirc/lircd  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
