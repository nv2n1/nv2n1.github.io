---
title: "File::DosGlob(3)"
name: "file-dosglob"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-dosglob/"
description: "File::DosGlob – DOS like globbing and then some"
---

<p>File::DosGlob – DOS like globbing and then some</p> <h2>SYNOPSIS</h2>
<pre><code>    require 5.004;
    # override CORE::glob in current package
    use File::DosGlob 'glob';
    # override CORE::glob in ALL packages (use with extreme caution!)
    use File::DosGlob 'GLOBAL_glob';
    @perlfiles = glob  "..\\pe?l/*.p?";
    print &lt;..\\pe?l/*.p?&gt;;
    # from the command line (overrides only in main::)
    &gt; perl -MFile::DosGlob=glob -e "print &lt;../pe*/*p?&gt;"</code></pre><h2>DESCRIPTION</h2>
<p>A module that implements DOS-like globbing with a few enhancements. It is largely compatible with perlglob.exe (the M$ setargv.obj version) in all but one respect--it understands wildcards in directory components.</p>
<p>For example, &quot;&lt;..\\l*b\\file/*glob.p?&gt;&quot; will work as expected (in that it will find something like '..\lib\File/DosGlob.pm' alright). Note that all path components are case-insensitive, and that backslashes and forward slashes are both accepted, and preserved. You may have to double the backslashes if you are putting them in literally, due to double-quotish parsing of the pattern by perl.</p>
<p>Spaces in the argument delimit distinct patterns, so &quot;glob('*.exe *.dll')&quot; globs all filenames that end in &quot;.exe&quot; or &quot;.dll&quot;. If you want to put in literal spaces in the glob pattern, you can escape them with either double quotes, or backslashes. e.g. &quot;glob('c:/&quot;Program Files&quot;/*/*.dll')&quot;, or &quot;glob('c:/Program\ Files/*/*.dll')&quot;. The argument is tokenized using Text::ParseWords::parse_line(), so see Text::ParseWords for details of the quoting rules used.</p>
<p>Extending it to csh patterns is left as an exercise to the reader.</p> <h2>EXPORTS (by request only)</h2>
<p><b>glob()</b></p> <h2>BUGS</h2>
<p>Should probably be built into the core, and needs to stop pandering to DOS habits. Needs a dose of optimization too.</p> <h2>AUTHOR</h2>
<p>Gurusamy Sarathy &lt;gsar@activestate.com&gt;</p> <h2>HISTORY</h2>
<ul> <li>Support for globally overriding <b>glob()</b> (GSAR 3-JUN-98)</li> <li>Scalar context, independent iterator context fixes (GSAR 15-SEP-97)</li> <li>A few dir-vs-file optimizations result in glob importation being 10 times faster than using perlglob.exe, and using perlglob.bat is only twice as slow as perlglob.exe (GSAR 28-MAY-97)</li> <li>Several cleanups prompted by lack of compatible perlglob.exe under Borland (GSAR 27-MAY-97)</li> <li>Initial version (GSAR 20-FEB-97)</li>
</ul> <h2>SEE ALSO</h2>
<p>perl</p>
<p>perlglob.bat</p>
<p>Text::ParseWords</p>
