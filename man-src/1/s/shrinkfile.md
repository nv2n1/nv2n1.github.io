---

title: "shrinkfile(1)"
name: "shrinkfile"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shrinkfile/"
description: "shrinkfile – Shrink files on line boundaries"
---

<p>shrinkfile – Shrink files on line boundaries</p> <h2>SYNOPSIS</h2>
<pre><code>shrinkfile [-nv] [-m maxsize] [-s size] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>shrinkfile</b> program shrinks files to at most a given <i>size</i> when their size is larger than <i>maxsize</i>, preserving the data at the end of the file. Truncation is performed on line boundaries, where a line is a series of bytes ending with a newline (&quot;\n&quot;). There is no line length restriction and files may contain any binary data.</p>
<p>If the first line is longer than the absolute value of <i>size</i>, the file will be truncated to zero length.</p>
<p>The maximum file size <b>shrinkfile</b> can handle is 2,147,483,647 bytes.</p>
<p>Temporary files are created in the <i>pathtmp</i> directory as set in <i>inn.conf</i>. The &quot;TMPDIR&quot; environment variable may be used to specify a different directory.</p>
<p>A newline will be added to any non-empty file that does not end with a newline, if naturally the resulting file size does not exceed <i>size</i> by this addition.</p>
<p>This program is currently used by only <a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> <i>maxsize</i></dt> 
<dd>This option sets the maximum size allowed before truncation occurs. <p>By default, <i>maxsize</i> is the same as <i>size</i> (as set with the <b>-s</b> flag). If <i>maxsize</i> is less than <i>size</i>, <i>maxsize</i> is reset to <i>size</i>.</p> <p>This parameter may end with a &quot;k&quot;, &quot;m&quot; or &quot;g&quot;, indicating kilobyte (1,024 bytes), megabyte (1,048,576 bytes) or gigabyte (1,073,741,824 bytes) lengths. Uppercase letters are also allowed.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>This flag is used to determine if any file is too large. No files will be altered in this mode. <p>Exits with status code &quot;0&quot; if any file is larger than <i>maxsize</i> (as set with the <b>-m</b> flag), and exits with status code &quot;1&quot; otherwise.</p> </dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd>By default, <i>size</i> is assumed to be zero and files are truncated to zero bytes. This flag may be used to change the truncation size. Because the program truncates only on line boundaries, the final size may be smaller than the specified truncation size. <p>This parameter may end with a &quot;k&quot;, &quot;m&quot; or &quot;g&quot;, indicating kilobyte (1,024 bytes), megabyte (1,048,576 bytes) or gigabyte (1,073,741,824 bytes) lengths. Uppercase letters are also allowed.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Prints to standard output a status line if a file was shrunk.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example usage:</p>

<pre>    shrinkfile -s 4m curds
    shrinkfile -s 1g -v whey
    shrinkfile -s 500k -m 4m -v curds whey
    if shrinkfile -n -s 100m whey; then echo &quot;whey is way too big&quot;; fi
</pre>
<p>The first command shrinks <i>curds</i> to 4 MB if bigger than this size. The second command shrinks <i>whey</i> to 1 GB and outputs a log line if the file is bigger than this size. The third command shrinks both <i>curds</i> and <i>whey</i> to 500 kB if bigger than 4 MB, and outputs a log line for the files it has shrunk. The fourth command just prints a sentence if &quot;whey&quot; is bigger than 100 MB, without shrinking it.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8).</p>
