---
title: "hls(1)"
name: "hls"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hls/"
description: "hls – list files in an HFS directory"
---

<p>hls – list files in an HFS directory</p> <h2>SYNOPSIS</h2>
<pre><code>hls [options] [hfs-path ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>hls</b> lists files and directories contained in an HFS volume. If one or more arguments are given, each specified file or directory is shown; otherwise, the contents of the current working directory are shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-1</dt> 
<dd>Output is formatted such that each entry appears on a single line. This is the default when stdout is not a terminal.</dd> 
<dt>-a</dt> 
<dd>All files and directories are shown, including &quot;invisible&quot; files, as would be perceived by the Macintosh Finder. Normally invisible files are omitted from directory listings.</dd> 
<dt>-b</dt> 
<dd>Special characters are displayed in an escaped backslash notation. Normally special or non-printable characters in filenames are replaced by a question mark (?).</dd> 
<dt>-c</dt> 
<dd>Sort and display entries by their creation date, rather than their modification date.</dd> 
<dt>-d</dt> 
<dd>List directory entries themselves rather than their contents. Normally the contents are shown for named directories on the command-line.</dd> 
<dt>-f</dt> 
<dd>Do not sort directory contents; list them in the order they appear in the directory. This option effectively enables -a and -U and disables -l, -s, and -t.</dd> 
<dt>-i</dt> 
<dd>Show the catalog IDs for each entry. Every file and directory on an HFS volume has a unique catalog ID.</dd> 
<dt>-l</dt> 
<dd>Display entries in long format. This format shows the entry type (&quot;d&quot; for directory or &quot;f&quot; for file), flags (&quot;i&quot; for invisible), file type and creator (four-character strings for files only), size (number of directory sub-contents or file resource and data bytes, respectively), date of last modification (or creation, with -c flag), and pathname. Macintosh &quot;locked&quot; files are indicated by &quot;F&quot; in place of &quot;f&quot;.</dd> 
<dt>-m</dt> 
<dd>Display entries in a continuous format separated by commas.</dd> 
<dt>-q</dt> 
<dd>Replace special and non-printable characters in displayed filenames with question marks (?). This is the default when stdout is connected to a terminal.</dd> 
<dt>-r</dt> 
<dd>Sort entries in reverse order before displaying.</dd> 
<dt>-s</dt> 
<dd>Show the file size for each entry in 1K block units. The size includes blocks used for both data and resource forks.</dd> 
<dt>-t</dt> 
<dd>Sort and display entries by time. Normally files will be sorted by name. This option uses the last modification date to sort unless -c is also specified.</dd> 
<dt>-x</dt> 
<dd>Display entries in column format like -C, but sorted horizontally into rows rather than columns.</dd> 
<dt>-w <i>width</i></dt> 
<dd>Format output lines suitable for display in the given <i>width</i>. Normally the width will be determined from your terminal, from the environment variable COLUMNS, or from a default value of 80.</dd> 
<dt>-C</dt> 
<dd>Display entries in column format with entries sorted vertically. This is the default output format when stdout is connected to a terminal.</dd> 
<dt>-F</dt> 
<dd>Cause certain output filenames to be followed by a single-character flag indicating the nature of the entry; directories are followed by a colon (:) and executable Macintosh applications are followed by an asterisk (*).</dd> 
<dt>-N</dt> 
<dd>Cause all filenames to be output verbatim without any escaping or question-mark substitution.</dd> 
<dt>-Q</dt> 
<dd>Cause all filenames to be enclosed within double-quotes (&quot;) and special/non-printable characters to be properly escaped.</dd> 
<dt>-R</dt> 
<dd>For each directory that is encountered in a listing, recursively descend into and display its contents.</dd> 
<dt>-S</dt> 
<dd>Sort and display entries by size. For files, the combined resource and data lengths are used to compute a file's size.</dd> 
<dt>-U</dt> 
<dd>Do not sort directory contents; list them in the order they appear in the directory. On HFS volumes, this is usually an alphabetical case-insensitive ordering, although there are some idiosyncrasies to the Macintosh implementation of ordering. This option does not affect -a, -l, or -s.</dd>
</dl> <h2>SEE ALSO</h2>
<p>hfsutils(1), hcd(1), hpwd(1), hdir(1), hcopy(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
