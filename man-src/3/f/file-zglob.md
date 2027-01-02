---
title: "File::Zglob(3)"
name: "file-zglob"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-zglob/"
description: "File::Zglob – Extended globs."
---

<p>File::Zglob – Extended globs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Zglob;
    my @files = zglob('**/*.{pm,pl}');</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNINGS: THIS IS ALPHA VERSION. API MAY CHANGE WITHOUT NOTICE</b></p>
<p>Provides a traditional Unix <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) functionality; returns a list of pathnames that matches the given pattern.</p>
<p>File::Zglob provides extended glob. It supports &quot;**/*.pm&quot; form.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>zglob($pattern) # =&gt; list of matched files</dt> 
<dd> <pre>    my @files = zglob('**/*.[ch]');
    </pre> <p>Unlike shell's glob, if there's no matching pathnames, () is returned.</p> </dd>
</dl> <h2>Special chars</h2>
<p>A glob pattern also consists of components and separator characters. In a component, following characters/syntax have special meanings.</p>
<dl> 
<dt>&quot;*&quot;</dt> 
<dd>When it appears at the beginning of a component, it matches zero or more characters except a period (.). And it won't match if the component of the input string begins with a period. <p>Otherwise, it matches zero or more sequence of any characters.</p> </dd> 
<dt>&quot;**&quot;</dt> 
<dd>If a component is just **, it matches zero or more number of components that match *. For example, src/**/*.h matches all of the following patterns.  <pre>    src/*.h
    src/*/*.h
    src/*/*/*.h
    src/*/*/*/*.h
    ...
    </pre> </dd> 
<dt>&quot;?&quot;</dt> 
<dd>When it appears at the beginning of a component, it matches a character except a period (.). Otherwise, it matches any single character.</dd> 
<dt>&quot;[chars]&quot;</dt> 
<dd>Specifies a character set. Matches any one of the set. The syntax of chars is the same as perl's character set syntax.</dd> 
<dt>&quot;{pm,pl}&quot;</dt> 
<dd>There is alternation. <p>&quot;example.{foo,bar,baz}&quot; matches &quot;example.foo&quot;, &quot;example.bar&quot;, and &quot;example.baz&quot;</p> </dd>
</dl> <h2>zglob and deep recursion</h2>
<p>&quot;**/*&quot; form makes deep recursion by soft link. zglob throw exception if it's deep recursion.</p> <h2>PORTABILITY</h2>
<dl> 
<dt>Win32</dt> 
<dd>Zglob supports Win32. <b>zglob()</b> only uses '/' as a path separator. Since <b>zglob()</b> accepts non-utf8 strings. CP932 contains '\' character as a second byte of multibyte chars.</dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt>File order is not compatible with shells.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF GMAIL COM&gt;</p> <h2>THANKS TO</h2>
<p>Most code was translated from gauche's fileutil.scm.</p>
<p>glob_to_regex function is taken from Text::Glob.</p> <h2>SEE ALSO</h2>
<p>File::DosGlob, Text::Glob, gauche's fileutil.scm</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
