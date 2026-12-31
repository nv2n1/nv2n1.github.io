---

title: "axgetput(1)"
name: "axgetput"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axgetput/"
description: "axgetput – upload or download files via AX.25 / axspawn Linux login session."
---

<p>axgetput – upload or download files via AX.25 / axspawn Linux login session.</p> <h2>SYNOPSIS</h2>
<pre><code>axgetput [-b blocksize] [-i] [-v] [-h] [?] filename
axgetput [-b blocksize] [-i] -s [-v] [-h] [?] [filename]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-b blocksize</b></dt> 
<dd>Set the blocksize (frame length) of transmitted data. Defaults to 256 bytes which matches typical AX.25 network confurations best.</dd> 
<dt><b>-i</b></dt> 
<dd>Compute CRC checksum only.</dd> 
<dt><b>.B -s</b></dt> 
<dd>Indicates input from a stream. This option is available only if STDIN is a pipe. The filename argument may be omitted if -s is given. The length of the file need not to be known.</dd> 
<dt><b>-v</b></dt> 
<dd>print version and exit.</dd> 
<dt><b>-h, ?</b></dt> 
<dd>print usage and exit.</dd>
</dl>
<p><b>axgetput</b> is the actual name of the program. You execute for e.g. <b>bget</b> or <b>bput</b> while axgetput is the common program to which bget and bput are linked to. axgetput autodetermines which operation mode the user desires.</p>
<p>axgetput sets the pty to be 8bit clean (thus enables binary mode for the file transfer). It requires that the user is logged in through <a href="/docs/linux/man/8-axspawn/">axspawn</a>(8).</p>
<p><b>I. #BIN Protocol</b></p>
<p><b>bget</b> is used for downloading a file on this system from the unix login shell via his ax25 session to his packet-radio terminal program. The download &quot;protocol&quot; is the &quot;#BIN&quot; standard known from packet radio mailboxes.</p>
<p><b>bput</b> does it the other way around: with this command, the user may upload a file to this computer.</p>
<p>The #BIN protocol provides a CRC consistency check after the file is transferred. The transfer of the file modification time is part of the #BIN protocol.</p>

<p><b>II. YAPP Protocol</b></p>
<p><b>yget</b> or <b>yput</b> is reserved for the yapp protocol, which is not supported in this version.</p>

<p><b>II. DIDADIT Protocol</b></p>
<p><b>rget</b> or <b>rput</b> is reserved for the didadit protocol, which is not supported in this version.</p>
<p>Anyone like to implement yapp and didadit protcols?</p> <h2>AUTHOR</h2>
<p>Thomas Osterried DL9SAU &lt;thomas@x-berg.in-berlin.de&gt; Ralf Baechle DL5RB &lt;ralf@linux-mips.org&gt;</p>
