---

title: "mimeopen(1)"
name: "mimeopen"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mimeopen/"
description: "mimeopen – Open files by mimetype"
---

<p>mimeopen – Open files by mimetype</p> <h2>SYNOPSIS</h2>
<pre><code>mimeopen [options] [-] files</code></pre><h2>DESCRIPTION</h2>
<p>This script tries to determine the mimetype of a file and open it with the default desktop application. If no default application is configured the user is prompted with an &quot;open with&quot; menu in the terminal.</p>
<p>To use this script you need the freedesktop mime-info database and the freedesktop desktop-file-utils package. See <b>File::MimeInfo::Applications</b>(3) for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--ask</b></dt> 
<dd>Do not execute the default application but ask which application to run. This does not change the default application.</dd> 
<dt><b>-d</b>, <b>--ask-default</b></dt> 
<dd>Let the user choose a new default program for given files.</dd> 
<dt><b>-n</b>, <b>--no-ask</b></dt> 
<dd>Don't ask the user which program to use. Choose the default program or the first program known to handle the file mimetype. This does not set the default application.</dd> 
<dt><b>-M</b>, <b>--magic-only</b></dt> 
<dd>Do not check for extensions, globs or inode type, only look at the content of the file. This is particularly useful if for some reason you don't trust the name or the extension a file has.</dd> 
<dt><b>--database</b>=<i>mimedir</i>:<i>mimedir</i>:...</dt> 
<dd>Force the program to look in these directories for the shared mime-info database. The directories specified by the basedir specification are ignored.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Print debug information about how the mimetype was determined.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>Print a help message and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version of the program and exit.</dd>
</dl> <h2>DEPRECATED OPTIONS</h2>
<dl> 
<dt><b>-L</b>, <b>--dereference</b></dt> 
<dd>Follow symbolic links. Deprecated because this is the logical default for this command. Ignored silently.</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs, please file them in our Github issue tracker at &lt;https://codeberg.org/michielb/File-MimeInfo/issues&gt;.</p>
<p>See <b>File::MimeInfo::Applications</b>(3) and <b>File::DesktopEntry</b>(3) for some limitations.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mimetype/">mimetype</a></b>(1), <b><a href="/docs/linux/man/1-update-mime-database/">update-mime-database</a></b>(1), <b><a href="/docs/linux/man/1-update-desktop-database/">update-desktop-database</a></b>(1), <b>File::MimeInfo</b>(3), <b>File::MimeInfo::Applications</b>(3)</p>
