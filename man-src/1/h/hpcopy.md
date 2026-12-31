---

title: "hpcopy(1)"
name: "hpcopy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpcopy/"
description: "hpcopy – copy files from an HFS+ volume"
---

<p>hpcopy – copy files from an HFS+ volume</p> <h2>SYNOPSIS</h2>
<pre><code>hpcopy [-m | -b | -t | -r | -a ] source-path ... target-path</code></pre><h2>Description</h2>
<p><b>hpcopy</b> copies files and directories from an HFS+ volume. If multiple files are to be copied, the target path must be a directory.</p>

<p>Since Macintosh files contain two forks, which are not representably in Unix file systems, copies use one of several translation modes:</p>

<dl> 
<dt><b>-m</b></dt> 
<dd><b>Mac Binary II</b> is a format for binary file transfer. Both forks of the Macintosh file are preserved. This is the recommended mode for transferring arbitrary Macintosh files.  </dd> 
<dt><b>-b</b></dt> 
<dd><b>BinHex</b> also preserves both forks of the Macintosh file. In addition, the encoded file contains only ASCII characters, making it suitable for electronic mail transmission.  </dd> 
<dt><b>-t</b></dt> 
<dd><b>Text</b> copies only the data fork of the Macintosh file, while the contents of the resource fork are lost. In addition, this mode translates end-of-line characters. This translation should be used for text files.  </dd> 
<dt><b>-r</b></dt> 
<dd><b>Raw Data</b> copies only the data fork of the Macintosh file, while the contents of the resource fork are lost.  </dd> 
<dt><b>-a</b></dt> 
<dd><b>Automatic</b> mode applies a set of predefined heuristics to determine the appropriate translation. This is the default if no mode is specified.  </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/7-hfsplus/">hfsplus</a>(7), <a href="/docs/linux/man/1-hpmount/">hpmount</a>(1), <a href="/docs/linux/man/1-hpls/">hpls</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hprm/">hprm</a>(1), <a href="/docs/linux/man/1-hpmkdir/">hpmkdir</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
