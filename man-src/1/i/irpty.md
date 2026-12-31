---

title: "irpty(1)"
name: "irpty"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irpty/"
description: "irpty – Pseudo tty driver."
---

<p><b>irpty</b> - Pseudo tty driver.</p> <h2>SYNOPSIS</h2>
<pre><code>irpty [options] config_file -- program [args ...]</code></pre><h2>DESCRIPTION</h2>
<p>irpty connects to lircd to receive infrared codes and converts them to key strokes. E.g. type irpty ~/.config/lircrc -- workbone to control the CD-player program workbone. Of course you will have to create an appropriate config file for this purpose first. The config string will be passed to the desired application. Note that you can use escape sequences to specify non printable characters. Have a look at the .lircrc file format description for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display usage summary</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>display version</dd> 
<dt><b>-e</b> <b>--no-echo</b></dt> 
<dd>disable echo</dd> 
<dt><b>-i</b> <b>--ignore-eof</b></dt> 
<dd>ignore EOF</dd> 
<dt><b>-n</b> <b>--non-interactive</b></dt> 
<dd>force non-interactive mode</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
