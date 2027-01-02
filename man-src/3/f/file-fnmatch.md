---
title: "File::FnMatch(3)"
name: "file-fnmatch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fnmatch/"
description: "File::FnMatch – simple filename and pathname matching"
---

<p>File::FnMatch – simple filename and pathname matching</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::FnMatch qw(:fnmatch);    # import everything
  # shell-style: match "/a/bc", but not "/a/.bc" nor "/a/b/c"
  fnmatch("/a/*", $fn, FNM_PATHNAME|FNM_PERIOD);
  # find our A- executables only
  grep { fnmatch("A-*.exe", $_) } readdir SOMEDIR;</code></pre><h2>DESCRIPTION</h2>
<p><b>File::FnMatch::fnmatch()</b> provides simple, shell-like pattern matching.</p>
<p>Though considerably less powerful than regular expressions, shell patterns are nonetheless useful and familiar to a large audience of end-users.</p> <h3>Functions</h3>
<dl> 
<dt>fnmatch ( PATTERN, STRING [, FLAGS] )</dt> 
<dd>Returns true if <i>PATTERN</i> matches <i>STRING</i>, undef otherwise. <i>FLAGS</i> may be the bitwise OR'ing of any supported FNM_* constants (see below).</dd>
</dl> <h3>Constants</h3>
<dl> 
<dt>FNM_NOESCAPE</dt> 
<dd>Do not treat a backslash ('\') in <i>PATTERN</i> specially. Otherwise, a backslash escapes the following character.</dd> 
<dt>FNM_PATHNAME</dt> 
<dd>Prohibit wildcards from matching a slash ('/').</dd> 
<dt>FNM_PERIOD</dt> 
<dd>Prohibit wildcards from matching a period ('.') at the start of a string and, if FNM_PATHNAME is also given, immediately after a slash.</dd>
</dl>
<p>Other possibilities include at least FNM_CASEFOLD (compare &quot;qr//i&quot;), FNM_LEADING_DIR to restrict matching to everything before the first '/', FNM_FILE_NAME as a synonym for FNM_PATHNAME, and the rather more exotic FNM_EXTMATCH. Consult your system documentation for details.</p> <h3>EXPORT</h3>
<p>None by default. The export tag &quot;:fnmatch&quot; exports the fnmatch function and all available FNM_* constants.</p> <h2>PATTERN SYNTAX</h2>
<p>Wildcards are the question mark ('?') to match any single character and the asterisk ('*') to match zero or more characters. FNM_PATHNAME and FNM_PERIOD restrict the scope of the wildcards, notably supporting the UNIX convention of concealing &quot;dotfiles&quot;:</p>
<p>Bracket expressions, enclosed by '[' and ']', match any of a set of characters specified explicitly (&quot;[abcdef]&quot;), as a range (&quot;[a-f0-9]&quot;), or as the combination these (&quot;[a-f0-9XYZ]&quot;). Additionally, many implementations support named character classes such as &quot;[[:xdigit:]]&quot;. Character sets may be negated with an initial '!' (&quot;[![:space:]]&quot;).</p>
<p>Locale influences the meaning of <b>fnmatch()</b> patterns.</p> <h2>CAVEATS</h2>
<p>Most UNIX-like systems provide an fnmatch implementation. This module will not work on platforms lacking an implementation, most notably Win32.</p> <h2>SEE ALSO</h2>
<p>File::Glob, POSIX::setlocale, <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael J. Pomraning</p>
<p>Please report bugs to &lt;mjp-perl AT pilcrow.madison.wi.us&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by Michael J. Pomraning</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
