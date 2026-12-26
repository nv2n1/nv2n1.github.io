---

title: "guards(1)"
name: "guards"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guards/"
description: "guards – select from a list of files guarded by conditions"
---

<p>guards – select from a list of files guarded by conditions</p> <h2>SYNOPSIS</h2>
<pre><code>guards [--prefix=dir] [--path=dir1:dir2:...]
    [--default=&lt;0|1&gt;] [--check|--list] [--invert-match] [--with-guards]
    [--config=&lt;file&gt;] symbol ...</code></pre><h2>DESCRIPTION</h2>
<p>The script reads a configuration file that may contain so-called guards, file names, and comments, and writes those file names that satisfy all guards to standard output. The script takes a list of symbols as its arguments. Each line in the configuration file is processed separately. Lines may start with a number of guards. The following guards are defined:</p>

<p>+<i>xxx</i> Include the file(s) on this line if the symbol <i>xxx</i> is defined.</p><p>-<i>xxx</i> Exclude the file(s) on this line if the symbol <i>xxx</i> is defined.</p>
<p>+!<i>xxx</i> Include the file(s) on this line if the symbol <i>xxx</i> is not defined.</p>
<p>-!<i>xxx</i> Exclude the file(s) on this line if the symbol <i>xxx</i> is not defined.</p>
<p>- Exclude this file. Used to avoid spurious <i>--check</i> messages.</p> <p>The guards are processed left to right. The last guard that matches determines if the file is included. If no guard is specified, the <i>--default</i> setting determines if the file is included.</p>
<p>If no configuration file is specified, the script reads from standard input.</p>
<p>The <i>--check</i> option is used to compare the specification file against the file system. If files are referenced in the specification that do not exist, or if files are not enlisted in the specification file warnings are printed. The <i>--path</i> option can be used to specify which directory or directories to scan. Multiple directories are separated by a colon (&quot;:&quot;) character. The <i>--prefix</i> option specifies the location of the files. Alternatively, the <i>--path=@&lt;file&gt;</i> syntax can be used to specify a file from which the file names will be read.</p>
<p>Use <i>--list</i> to list all files independent of any rules. Use <i>--invert-match</i> to list only the excluded patches. Use <i>--with-guards</i> to also include all inclusion and exclusion rules.</p> <h2>AUTHOR</h2>
<p>Andreas Gruenbacher &lt;agruen@suse.de&gt;, SUSE Labs</p>
