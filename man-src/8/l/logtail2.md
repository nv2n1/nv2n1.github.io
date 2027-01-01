---
title: "logtail2(8)"
name: "logtail2"
section: "8"
letter: "l"
url: "/docs/linux/man/8-logtail2/"
description: "logtail2 – print log file lines that have not been read"
---

<p>logtail2 – print log file lines that have not been read</p> <h2>SYNOPSIS</h2>
<pre><code>logtail2 [-t] -flogfile [-ooffsetfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>logtail2</b> reads a specified file (usually a log file) and writes to the standard output that part of it which has not been read by previous runs of <b>logtail2</b>. It prints the appropriate number of bytes from the end of <i>logfile</i>, assuming that all changes that are made to it are to add new characters to it.</p>
<p><i>logfile</i> must be a plain file. A symlink is not allowed.</p>
<p><b>logtail2</b> stores the information about how much of it has already been read in a separate file called <i>offsetfile</i>. <i>offsetfile</i> can be omitted. If omitted, the file named <i>logfile.offset</i> in the same directory which contains <i>logfile</i> is used by default.</p>
<p>If <i>offsetfile</i> is not empty, the inode of <i>logfile</i> is checked. If the inode is changed, <b>logtail2</b> uses the heuristics stored in <i>/usr/share/logtail/detectrotate/</i> to find a file that might be the rotated <i>logfile</i> and prints it starting with the stored offset. It then proceeds to simply print the entire new <i>file</i> and generates a new <i>offsetfile.</i> If the inode is not changed but <i>logfile</i> is shorter than it was at the last run of <b>logtail2</b>, it writes a warning message to the standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd><i>logfile</i> to be read after offset</dd> 
<dt><b>-o</b></dt> 
<dd><i>offsetfile</i> stores offset of previous run</dd> 
<dt><b>-t</b></dt> 
<dd>test mode - do not change offset in <i>offsetfile</i></dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt>0</dt> 
<dd>successful</dd> 
<dt>65</dt> 
<dd>cannot get the size of <i>logfile</i></dd> 
<dt>66</dt> 
<dd>general file or directory access issue</dd> 
<dt>73</dt> 
<dd>cannot write <i>offsetfile</i></dd>
</dl> <h2>AUTHOR</h2>
<p>The original <b>logtail</b> was written in C by Craig H. Rowland &lt;crowland@psionic.com&gt;. This version of <b>logtail</b> is a modification of Paul Slootman's re-implementation in perl. enhanced by the Debian Logcheck Team &lt;logcheck@packages.debian.org&gt;.</p>
<p>This manual was written by Oohara Yuuma &lt;oohara@libra.interq.or.jp&gt; and enhanced by the Debian Logcheck Team &lt;logcheck@packages.debian.org&gt;..</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-logcheck/">logcheck</a></b>(8)</p>
