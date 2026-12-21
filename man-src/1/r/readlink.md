---

title: "readlink(1)"
name: "readlink"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readlink/"
description: "readlink – print resolved symbolic links or canonical file names"
---

<p>readlink – print resolved symbolic links or canonical file names</p> <h2>SYNOPSIS</h2>
<pre><code>readlink [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1) is a better command for canonicalization functionality.</p>
<p>Print value of a symbolic link or canonical file name</p>
<dl> 
<dt><b>-f, --canonicalize</b></dt> 
<dd>canonicalize by following every symlink in every component of the given name recursively; all but the last component must exist</dd> 
<dt><b>-e, --canonicalize-existing</b></dt> 
<dd>canonicalize by following every symlink in every component of the given name recursively; all components must exist</dd> 
<dt><b>-m, --canonicalize-missing</b></dt> 
<dd>canonicalize by following every symlink in every component of the given name recursively, without requirements on components existence</dd> 
<dt><b>-n, --no-newline</b></dt> 
<dd>do not output the trailing delimiter</dd>
</dl>
<p><b>-q, --quiet</b></p>
<dl> 
<dt><b>-s, --silent</b></dt> 
<dd>suppress most error messages (on by default if POSIXLY_CORRECT is not set)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>report error messages (on by default if POSIXLY_CORRECT is set)</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Dmitry V. Levin.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/readlink&gt; <br/> or available locally via: info '(coreutils) readlink invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
