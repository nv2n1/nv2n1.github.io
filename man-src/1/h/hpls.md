---

title: "hpls(1)"
name: "hpls"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpls/"
description: "hpls – list the contents of a directory on an HFS+ volume"
---

<p>hpls – list the contents of a directory on an HFS+ volume</p> <h2>SYNOPSIS</h2>
<pre><code>hpls [options] [hfs-path ...]</code></pre><h2>Description</h2>
<p><b>hpls</b> is used to list files and directories on an HFS+ volume. If one or more arguments are given, each file or directory is shown; otherwise, the contents of the current working directory are displayed.</p>
 <h2>Options</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Each entry appears on a line by itself. This is the default if standard output is not a terminal.  </dd> 
<dt><b>-a</b></dt> 
<dd>All entries are shown, including &quot;invisible&quot; files. The default is to omit invisible files.  </dd> 
<dt><b>-c</b></dt> 
<dd>Sort and display entries by their creation date, rather than their modification date.  </dd> 
<dt><b>-d</b></dt> 
<dd>List directory entries themselves rather than their contents. Normally the contents are shown for named directories on the command-line.  </dd> 
<dt><b>-i</b></dt> 
<dd>Show the catalogue ID for each entry. Every file and directory on an HFS+ volume has a unique catalogue ID.  </dd> 
<dt><b>-l</b></dt> 
<dd>Display entries in long format. This format shows the entry type (&quot;d&quot; for directory, &quot;f&quot; for file, &quot;F&quot; for locked file), flags (&quot;i&quot; for invisible), type and creator (four-character strings) for files only, size (number of items in a directory or resource and data bytes of a file, respectively), date of last modification (or creation if the <b>-c</b> 	 flag is given), and name.  </dd> 
<dt><b>-m</b></dt> 
<dd>Display entries in a continuous format separated by commas.  </dd> 
<dt><b>-q</b></dt> 
<dd>Replace special and non-printable characters in displayed filenames with question marks (?). This is the default when standard output is a terminal.  </dd> 
<dt><b>-r</b></dt> 
<dd>Sort entries in reverse order before displaying.  </dd> 
<dt><b>-s</b></dt> 
<dd>Show the file size for each entry in 1K block units. The size includes blocks used for both data and resource forks.  </dd> 
<dt><b>-t</b></dt> 
<dd>Sort and display entries by time. Normally files will be sorted by name. This option uses the last modification date to sort unless <b>-c</b> is also specified.  </dd> 
<dt><b>-x</b></dt> 
<dd>Display entries in column format like <b>-C</b>, but sorted horizontally into rows rather than columns.  </dd> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Format output lines suitable for display in the given width. Normally the width will be determined from your terminal, from the environment variable COLUMNS, or from a default value of 80.  </dd> 
<dt><b>-C</b></dt> 
<dd>Display entries in column format with entries sorted vertically. This is the default output format when standard output is a terminal.  </dd> 
<dt><b>-F</b></dt> 
<dd>Cause certain output filenames to be followed by a single-character flag indicating the nature of the entry; directories are followed by a slash &quot;/&quot; and executable Macintosh applications are followed by an asterisk &quot;*&quot;.  </dd> 
<dt><b>-N</b></dt> 
<dd>Cause all filenames to be output verbatim without question-mark substitution.  </dd> 
<dt><b>-R</b></dt> 
<dd>For each directory that is encountered in a listing, recursively descend into and display its contents.  </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/7-hfsplus/">hfsplus</a>(7), <a href="/docs/linux/man/1-hpmount/">hpmount</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hprm/">hprm</a>(1), <a href="/docs/linux/man/1-hpmkdir/">hpmkdir</a>(1), <a href="/docs/linux/man/1-hpcopy/">hpcopy</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
