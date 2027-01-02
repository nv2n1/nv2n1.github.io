---
title: "bts-srcpkg(1)"
name: "bts-srcpkg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bts-srcpkg/"
description: "bts-srcpkg – query bugs.debian.org for bugs in a source package"
---

<p>bts-srcpkg – query bugs.debian.org for bugs in a source package</p> <h2>SYNOPSIS</h2>
<pre><code>bts-srcpkg [-a] [-f] [-h] [-m] [-c] [-t] [source package name]</code></pre><h2>DESCRIPTION</h2>
<p><b>bts-srcpkg</b> queries the Debian BTS for bugs in a <i>source package</i>.</p>
<p>The <i>source package name</i> can be passed as a command line parameter. By default, it is read from <i>debian/control</i> in the current directory.</p>
<p>If you are in a Debian source directory, you can just type <b>bts-srcpkg</b> to get a list of the open bugs of the package you are working on.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>source package name</b></dt> 
<dd>Name of the source package to query bugs for. By default, the name is taken from <i>debian/control</i> in the current directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> Show all bugs of a source package.</dt> 
<dd>Also show done or archived bugs. By default, only open bugs are shown.</dd> 
<dt><b>-f</b> Show all fields of a bug.</dt> 
<dd>Also show less relevant fields. By default, only bug_num, originator, subject, severity, forwarded, and tags are shown.</dd> 
<dt><b>-c</b> Disable colored output.</dt> 
<dd>Don't colorize output. By default, output uses colors, unless STDOUT is not a tty or the environment variables CLICOLOR or NO_COLOR are set to false or true, respectively.</dd> 
<dt><b>-t</b> Disable title.</dt> 
<dd>Don't output the title with the packagename. Might be convenient when called from another script.</dd> 
<dt><b>-h</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-m</b></dt> 
<dd>Show full manpage.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-bts/">bts</a></b>(1)</dt> 
 
<dt>https://www.debian.org/Bugs/</dt> 
 
<dt>https://wiki.debian.org/DebbugsSoapInterface</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011, 2016, 2021, 2022, 2026, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>This program is free software. You may distribute it under the same terms as Perl.</p>
