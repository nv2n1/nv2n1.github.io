---
title: "Text::Glob(3)"
name: "text-glob"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-glob/"
description: "Text::Glob – match globbing patterns against text"
---

<p>Text::Glob – match globbing patterns against text</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::Glob qw( match_glob glob_to_regex );
 print "matched\n" if match_glob( "foo.*", "foo.bar" );
 # prints foo.bar and foo.baz
 my $regex = glob_to_regex( "foo.*" );
 for ( qw( foo.bar foo.baz foo bar ) ) {
     print "matched: $_\n" if /$regex/;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Text::Glob implements <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) style matching that can be used to match against text, rather than fetching names from a filesystem. If you want to do full file globbing use the File::Glob module instead.</p> <h3>Routines</h3>
<dl> 
<dt>match_glob( $glob, @things_to_test )</dt> 
<dd>Returns the list of things which match the glob from the source list.</dd> 
<dt>glob_to_regex( $glob )</dt> 
<dd>Returns a compiled regex which is the equivalent of the globbing pattern.</dd> 
<dt>glob_to_regex_string( $glob )</dt> 
<dd>Returns a regex string which is the equivalent of the globbing pattern.</dd>
</dl> <h2>SYNTAX</h2>
<p>The following metacharacters and rules are respected.</p>
<dl> 
<dt>&quot;*&quot; - match zero or more characters</dt> 
<dd>&quot;a*&quot; matches &quot;a&quot;, &quot;aa&quot;, &quot;aaaa&quot; and many many more.</dd> 
<dt>&quot;?&quot; - match exactly one character</dt> 
<dd>&quot;a?&quot; matches &quot;aa&quot;, but not &quot;a&quot;, or &quot;aaa&quot;</dd> 
<dt>Character sets/ranges</dt> 
<dd>&quot;example.[ch]&quot; matches &quot;example.c&quot; and &quot;example.h&quot; <p>&quot;demo.[a-c]&quot; matches &quot;demo.a&quot;, &quot;demo.b&quot;, and &quot;demo.c&quot;</p> </dd> 
<dt>alternation</dt> 
<dd>&quot;example.{foo,bar,baz}&quot; matches &quot;example.foo&quot;, &quot;example.bar&quot;, and &quot;example.baz&quot;</dd> 
<dt>leading . must be explicitly matched</dt> 
<dd>&quot;*.foo&quot; does not match &quot;.bar.foo&quot;. For this you must either specify the leading . in the glob pattern (&quot;.*.foo&quot;), or set $Text::Glob::strict_leading_dot to a false value while compiling the regex.</dd> 
<dt>&quot;*&quot; and &quot;?&quot; do not match the separator (i.e. do not match &quot;/&quot;)</dt> 
<dd>&quot;*.foo&quot; does not match &quot;bar/baz.foo&quot;. For this you must either explicitly match the / in the glob (&quot;*/*.foo&quot;), or set $Text::Glob::strict_wildcard_slash to a false value while compiling the regex, or change the separator that Text::Glob uses by setting $Text::Glob::seperator (with the typo, yes) to an alternative value while compiling the regex.</dd>
</dl> <h2>BUGS</h2>
<p>The code uses qr// to produce compiled regexes, therefore this module requires perl version 5.005_03 or newer.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2006, 2007 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Glob, <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3)</p>
