---

title: "xdelta3(1)"
name: "xdelta3"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdelta3/"
description: "xdelta3 – VCDIFF (RFC 3284) binary diff tool"
---

<p>xdelta3 – VCDIFF (RFC 3284) binary diff tool</p> <h2>SYNOPSIS</h2>
<pre><code>xdelta3 [command] [options] [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xdelta3</b> is a binary diff tool that uses the VCDIFF (RFC 3284) format and compression.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>config</b></dt> 
<dd>prints xdelta3 configuration</dd> 
<dt><b>decode</b></dt> 
<dd>decompress the input, also set by -d</dd> 
<dt><b>encode</b></dt> 
<dd>compress the input, also set by -e (default)</dd> 
<dt><b>test</b></dt> 
<dd>run the builtin tests</dd> 
<dt><b>printdelta</b></dt> 
<dd>print information about the entire delta</dd> 
<dt><b>printhdr</b></dt> 
<dd>print information about the first window</dd> 
<dt><b>printhdrs</b></dt> 
<dd>print information about all windows</dd> 
<dt><b>recode</b></dt> 
<dd>encode with new application/secondary settings  </dd>
</dl> <h2>OPTIONS</h2>
<p>standard options:</p>
<dl> 
<dt><b>-0 .. -9</b></dt> 
<dd>compression level</dd> 
<dt><b>-c</b></dt> 
<dd>use stdout</dd> 
<dt><b>-d</b></dt> 
<dd>decompress</dd> 
<dt><b>-e</b></dt> 
<dd>compress</dd> 
<dt><b>-f</b></dt> 
<dd>force overwrite</dd> 
<dt><b>-h</b></dt> 
<dd>show help</dd> 
<dt><b>-q</b></dt> 
<dd>be quiet</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose (max 2)</dd> 
<dt><b>-V</b></dt> 
<dd>show version  </dd> 
<dt>memory options:</dt> 
 
<dt><b>-B</b></dt> 
<dd>bytes source window size</dd> 
<dt><b>-W</b></dt> 
<dd>bytes input window size</dd> 
<dt><b>-P</b></dt> 
<dd>size compression duplicates window</dd> 
<dt><b>-I</b></dt> 
<dd>size instruction buffer size (0 = unlimited)  </dd> 
<dt>compression options:</dt> 
 
<dt><b>-s</b></dt> 
<dd>source source file to copy from (if any)</dd> 
<dt><b>-S </b><i>[djw|fgk|lzma|none]</i></dt> 
<dd>enable/disable secondary compression</dd> 
<dt><b>-N</b></dt> 
<dd>disable small string-matching compression</dd> 
<dt><b>-D</b></dt> 
<dd>disable external decompression (encode/decode)</dd> 
<dt><b>-R</b></dt> 
<dd>disable external recompression (decode)</dd> 
<dt><b>-n</b></dt> 
<dd>disable checksum (encode/decode)</dd> 
<dt><b>-C</b></dt> 
<dd>soft config (encode, undocumented)</dd> 
<dt><b>-A </b><i>[apphead]</i></dt> 
<dd>disable/provide application header (encode)</dd> 
<dt><b>-J</b></dt> 
<dd>disable output (check/compute only)</dd> 
<dt><b>-T</b></dt> 
<dd>use alternate code table (test)  </dd>
</dl> <h2>NOTES</h2>
<p>The <b>XDELTA</b> environment variable may contain extra args:</p>

<p>XDELTA=&quot;-s source-x.y.tar.gz&quot; \
<br/>
tar --use-compress-program=xdelta3 -cf \
<br/>
target-x.z.tar.gz.vcdiff target-x.y/</p> <h2>EXAMPLES</h2>
<p>Compress the differences between SOURCE and TARGET, yielding OUT, using &quot;djw&quot; secondary compression:</p>
<p>xdelta3 -S djw -s SOURCE TARGET OUT</p>
<p>Do the same, using standard input and output:</p>
<p>xdelta3 -S djw -s SOURCE &lt; TARGET &gt; OUT</p>
<p>To decompress OUT, using SOURCE, yielding TARGET:</p>
<p>xdelta3 -d -s SOURCE OUT TARGET</p>
 <h2>AUTHOR</h2>
<p>xdelta3 was written by Josh MacDonald &lt;josh.macdonald@gmail.com&gt;.</p>
<p>This manual page was written by Leo 'costela' Antunes &lt;costela@debian.org&gt; for the Debian project (but may be used by others).</p>
