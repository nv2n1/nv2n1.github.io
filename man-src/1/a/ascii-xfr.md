---

title: "ascii-xfr(1)"
name: "ascii-xfr"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii-xfr/"
description: "ascii-xfr – upload/download files using the ASCII protocol"
---

<p>ascii-xfr – upload/download files using the ASCII protocol</p> <h2>SYNOPSIS</h2>
<pre><code>ascii-xfr -s|-r [-ednv] [-l linedelay] [-c characterdelay] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>Ascii-xfr</b> Transfers files in ASCII mode. This means no flow control, no checksumming and no file-name negotiation. It should <i>only</i> be used if the remote system doesn't understand anything else.</p>
<p>The ASCII protocol transfers files line-by-line. The EOL (End-Of-Line) character is transmitted as CRLF. When receiving, the CR character is stripped from the incoming file. The Control-Z (ASCII 26) character signals End-Of-File, if option -e is specified (unless you change it to Control-D (ASCII 4) with -d).</p>
<p><b>Ascii-xfr</b> reads from <i>stdin</i> when receiving, and sends data on <i>stdout</i> when sending. Some form of input or output redirection to the modem device is thus needed when downloading or uploading, respectively.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Send a file.</dd> 
<dt><b>-r</b></dt> 
<dd>Receive a file. One of <b>-s</b> or <b>-r</b> <i>must</i> be present.</dd> 
<dt><b>-e</b></dt> 
<dd>Send the End-Of-File character (Control-Z, ASCII 26 by default) when uploading has finished.</dd> 
<dt><b>-d</b></dt> 
<dd>Use the Control-D (ASCII 4) as End-Of-File character.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not translate CR to CRLF and vice versa.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose: show transfer statistics on the stderr output.</dd> 
<dt><b>-l</b> <i>milliseconds</i></dt> 
<dd>When transmitting, pause for this delay after each line.</dd> 
<dt><b>-c</b> <i>milliseconds</i></dt> 
<dd>When transmitting, pause for this delay after each character.</dd> 
<dt><i>file</i></dt> 
<dd>Name of the file to send or receive. When receiving, any existing file by this name will be truncated.</dd>
</dl> <h2>USAGE WITH MINICOM</h2>
<p>If you want to call this program from <b><a href="/docs/linux/man/1-minicom/">minicom</a>(1)</b>, start minicom and go to the <b>O</b>ptions menu. Select <i>File transfer protocols</i>. Add the following lines, for example as protocols <b>I</b> and <b>J</b>.</p>

<pre>I  Ascii    /usr/bin/ascii-xfr -sv   Y   U   N   Y
J  Ascii    /usr/bin/ascii-xfr -rv   Y   D   N   Y</pre> <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg, miquels@cistron.nl <br/> Jukka Lahtinen, walker@netsonic.fi</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-minicom/">minicom</a>(1)</p>
