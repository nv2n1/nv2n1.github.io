---

title: "stat(1)"
name: "stat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stat/"
description: "stat – display file or file system status"
---

<p>stat – display file or file system status</p> <h2>SYNOPSIS</h2>
<pre><code>stat [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Display file or file system status.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-L, --dereference</b></dt> 
<dd>follow links</dd> 
<dt><b>-f, --file-system</b></dt> 
<dd>display file system status instead of file status</dd> 
<dt><b>--cached=MODE</b></dt> 
<dd>specify how to use cached attributes; useful on remote file systems. See MODE below</dd> 
<dt><b>-c, --format=FORMAT</b></dt> 
<dd>use the specified FORMAT instead of the default; output a newline after each use of FORMAT</dd> 
<dt><b>--printf=FORMAT</b></dt> 
<dd>like <b>--format</b>, but interpret backslash escapes, and do not output a mandatory trailing newline; if you want a newline, include \n in FORMAT</dd> 
<dt><b>-t, --terse</b></dt> 
<dd>print the information in terse form</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The MODE argument of <b>--cached</b> can be: always, never, or default. 'always' will use cached attributes if available, while 'never' will try to synchronize with the latest attributes, and 'default' will leave it up to the underlying file system.</p>
<p>The valid format sequences for files (without <b>--file-system</b>):</p>
<dl> 
<dt>%a</dt> 
<dd>permission bits in octal (see '#' and '0' printf flags)</dd> 
<dt>%A</dt> 
<dd>permission bits and file type in human readable form</dd> 
<dt>%b</dt> 
<dd>number of blocks allocated (see %B)</dd> 
<dt>%B</dt> 
<dd>the size in bytes of each block reported by %b</dd> 
<dt>%C</dt> 
<dd>SELinux security context string</dd> 
<dt>%d</dt> 
<dd>device number in decimal (st_dev)</dd> 
<dt>%D</dt> 
<dd>device number in hex (st_dev)</dd> 
<dt>%Hd</dt> 
<dd>major device number in decimal</dd> 
<dt>%Ld</dt> 
<dd>minor device number in decimal</dd> 
<dt>%f</dt> 
<dd>raw mode in hex</dd> 
<dt>%F</dt> 
<dd>file type</dd> 
<dt>%g</dt> 
<dd>group ID of owner</dd> 
<dt>%G</dt> 
<dd>group name of owner</dd> 
<dt>%h</dt> 
<dd>number of hard links</dd> 
<dt>%i</dt> 
<dd>inode number</dd> 
<dt>%m</dt> 
<dd>mount point</dd> 
<dt>%n</dt> 
<dd>file name</dd> 
<dt>%N</dt> 
<dd>quoted file name with dereference if symbolic link</dd> 
<dt>%o</dt> 
<dd>optimal I/O transfer size hint</dd> 
<dt>%s</dt> 
<dd>total size, in bytes</dd> 
<dt>%r</dt> 
<dd>device type in decimal (st_rdev)</dd> 
<dt>%R</dt> 
<dd>device type in hex (st_rdev)</dd> 
<dt>%Hr</dt> 
<dd>major device type in decimal, for character/block device special files</dd> 
<dt>%Lr</dt> 
<dd>minor device type in decimal, for character/block device special files</dd> 
<dt>%t</dt> 
<dd>major device type in hex, for character/block device special files</dd> 
<dt>%T</dt> 
<dd>minor device type in hex, for character/block device special files</dd> 
<dt>%u</dt> 
<dd>user ID of owner</dd> 
<dt>%U</dt> 
<dd>user name of owner</dd> 
<dt>%w</dt> 
<dd>time of file birth, human-readable; - if unknown</dd> 
<dt>%W</dt> 
<dd>time of file birth, seconds since Epoch; 0 if unknown</dd> 
<dt>%x</dt> 
<dd>time of last access, human-readable</dd> 
<dt>%X</dt> 
<dd>time of last access, seconds since Epoch</dd> 
<dt>%y</dt> 
<dd>time of last data modification, human-readable</dd> 
<dt>%Y</dt> 
<dd>time of last data modification, seconds since Epoch</dd> 
<dt>%z</dt> 
<dd>time of last status change, human-readable</dd> 
<dt>%Z</dt> 
<dd>time of last status change, seconds since Epoch</dd>
</dl>
<p>Valid format sequences for file systems:</p>
<dl> 
<dt>%a</dt> 
<dd>free blocks available to non-superuser</dd> 
<dt>%b</dt> 
<dd>total data blocks in file system</dd> 
<dt>%c</dt> 
<dd>total file nodes in file system</dd> 
<dt>%d</dt> 
<dd>free file nodes in file system</dd> 
<dt>%f</dt> 
<dd>free blocks in file system</dd> 
<dt>%i</dt> 
<dd>file system ID in hex</dd> 
<dt>%l</dt> 
<dd>maximum length of filenames</dd> 
<dt>%n</dt> 
<dd>file name</dd> 
<dt>%s</dt> 
<dd>block size (for faster transfers)</dd> 
<dt>%S</dt> 
<dd>fundamental block size (for block counts)</dd> 
<dt>%t</dt> 
<dd>file system type in hex</dd> 
<dt>%T</dt> 
<dd>file system type in human readable form</dd>
</dl> <h3>--terse is equivalent to the following FORMAT:</h3>
<dl> 
 
<dd>%n %s %b %f %u %g %D %i %h %t %T %X %Y %Z %W %o %C</dd>
</dl> <h3>--terse --file-system is equivalent to the following FORMAT:</h3>
<dl> 
 
<dd>%n %i %l %t %s %S %b %f %a %c %d</dd>
</dl>
<p>Your shell may have its own version of stat, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h2>AUTHOR</h2>
<p>Written by Michael Meskes.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/stat&gt; <br/> or available locally via: info '(coreutils) stat invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
