---
title: "gensiot(1)"
name: "gensiot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gensiot/"
description: "gensio – Tool for doing gensio connections"
---

<p>gensio – Tool for doing gensio connections</p>
 <h2>SYNOPSIS</h2>
<pre><code>gensiotool [options] io2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gensiotool</b> program allows connections to be made using gensios It creates two gensios called <i>io1</i> and <i>io2.</i> <i>io1</i> is by default the local terminal and io2 must be specified.</p>
<p>By default, <b>gensiotool</b> make two normal gensios and establishes connections to each of them. Any data that comes in on one gensio is transmitted on the other.</p>
<p>For a description of how to specify a gensio, see the gensio documentation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-i|--input io1</i></dt> 
<dd>By default io1 is the local terminal ( <b>/dev/tty</b> ) for a tty stdin, or the program's stdin/stdout for a non-tty stdin. This lets another gensio be specified as the device to hook to io2.</dd> 
<dt><i>-a|--accepter</i></dt> 
<dd>By default io2 makes an outgoing connection. This modifies io2 to be a gensio accepter and waits for an incoming connection. Once the connection comes in, the accepter is closed and operations proceeds as normal.</dd> 
<dt><i>--signature</i></dt> 
<dd>Serial server signature reported to the remote end. If an accepter is specified (currently only a telnet RFC2217 server) the signature given is used instead of &quot;gensiotool&quot;.</dd> 
<dt><i>-d|--debug</i></dt> 
<dd>Generate debugging output. Specifying more than once increases the output.</dd> 
<dt><i>-e|--escchar char</i></dt> 
<dd>Specify a character to use for the escape character. Setting it to -1 disables the escape character. This can either be a decimal or hexadeximal number or ^x to set a control character. By default it is ^\ if io1 is the default and stdin is a tty, or disabled otherwise. See ESCAPES below for more details on the escape character. Only handled on io1.</dd> 
<dt><i>-p|--printacc</i></dt> 
<dd>If <i>-a</i> is specified, print out all the accept addresses chosen by the program.</dd> 
<dt><i>-n|--extra-threads &lt;n&gt;</i></dt> 
<dd>Spawn &lt;n&gt; extra threads to handle gensio operations. Useful for scalabiity with <i>--server.</i></dd> 
<dt><i>--server</i></dt> 
<dd>When an accept happens, don't disable accept, but continue to accept connections, and won't close if all the connections go away.. If this is not specified, it shut down the accepter when a connection comes in and will terminate when that connection closes.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the version number and exit.</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help output  </dd>
</dl> <h2>ESCAPES</h2>
<p>If the escape character is received on io1, the character is not transferred and the program waits for another character. If the other character is also the escape character, a single escape character is sent. If the other character is not recognized as a valid escape, it is ignore and not transferred. Upper and lower case are equivalent.</p>
<p>Escape characters are:</p>
<dl> 
<dt><b>q</b></dt> 
<dd>Quit the program.</dd> 
<dt><b>b</b></dt> 
<dd>Send a break to io2. Ignored if io2 does not support break.</dd> 
<dt><b>d</b></dt> 
<dd>Dump serial data for io2. Ignored if io2 is not a serial gensio.</dd> 
<dt><b>s</b></dt> 
<dd>Set the serial port (baud) rate for io2. Ignored if io2 is not a serial gensio. After this, the serial port speed must be typed, terminated by a new line. Invalid speeds are ignore, use escchar-d to know if you set it right.</dd> 
<dt><b>n, o, e</b></dt> 
<dd>Set the parity on io2 to none, odd, or even. Ignored if io2 is not a serial gensio.</dd> 
<dt><b>5, 6, 7, 8</b></dt> 
<dd>Set the data size on io2 to the number of bits. Ignored if io2 is not a serial gensio.</dd> 
<dt><b>1, 2</b></dt> 
<dd>Set the number of stop bits to 1 or 2 on io2 bits. Ignored if io2 is not a serial gensio.</dd> 
<dt><b>x, r, f</b></dt> 
<dd>Sets flow control to xonxoff, rtscts, or none.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gensio(5)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
