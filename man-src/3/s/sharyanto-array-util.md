---
title: "SHARYANTO::Array::Util(3)"
name: "sharyanto-array-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-array-util/"
description: "SHARYANTO::Array::Util – Array-related utilities"
---

<p>SHARYANTO::Array::Util – Array-related utilities</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::Array::Util (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use SHARYANTO::Array::Util qw(match_array_or_regex split_array);
 match_array_or_regex('bar',  ['foo', 'bar', qr/[xyz]/]); # true, matches string
 match_array_or_regex('baz',  ['foo', 'bar', qr/[xyz]/]); # true, matches regex
 match_array_or_regex('oops', ['foo', 'bar', qr/[xyz]/]); # false
 my @res = split_array('--', [qw/--opt1 --opt2 -- foo bar -- --val/]);
 # -&gt; ([qw/--opt1 --opt2/],  [qw/foo bar/],  [qw/--val/])
 my @res = split_array(qr/--/, [qw/--opt1 --opt2 -- foo bar -- --val/], 2);
 # -&gt; ([qw/--opt1 --opt2/],  [qw/foo bar -- --val/])
 my @res = split_array(qr/(--)/, [qw/--opt1 --opt2 -- foo bar -- --val/], 2);
 # -&gt; ([qw/--opt1 --opt2/],  [qw/--/],  [qw/foo bar -- --val/])
 my @res = split_array(qr/(-)(-)/, [qw/--opt1 --opt2 -- foo bar -- --val/], 2);
 # -&gt; ([qw/--opt1 --opt2/],  [qw/- -/],  [qw/foo bar -- --val/])</code></pre> <h2>FUNCTIONS</h2> <h3>match_array_or_regex($needle, $haystack) -&gt; any</h3>
<p>Check whether an item matches (list of) values/regexes.</p>
<p>Examples:</p>

<pre> match_array_or_regex(&quot;abc&quot;, [&quot;abc&quot;, &quot;abd&quot;]); # -&gt; 1
 match_array_or_regex(&quot;abc&quot;, qr/ab./); # -&gt; 1
 match_array_or_regex(&quot;abc&quot;, [qr/ab./, &quot;abd&quot;]); # -&gt; 1
This routine can be used to match an item against a regex or a list of
strings/regexes, e.g. when matching against an ACL.
</pre>
<p>Since the smartmatch (&quot;~~&quot;) operator can already match against a list of strings or regexes, this function is currently basically equivalent to:</p>

<pre> if (ref($haystack) eq 'ARRAY') {
     return $needle ~~ @$haystack;
 } else {
     return $needle =~ /$haystack/;
 }
</pre>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>haystack</b>* =&gt; <i>re|str|array[re|str]</i></li> <li><b>needle</b>* =&gt; <i>str</i></li>
</ul>
<p>Return value: (any)</p> <h3>match_regex_or_array($needle, $haystack) -&gt; any</h3>
<p>Alias for match_array_or_regex.</p>
<p>Examples:</p>

<pre> match_regex_or_array(&quot;abc&quot;, [&quot;abc&quot;, &quot;abd&quot;]); # -&gt; 1
 match_regex_or_array(&quot;abc&quot;, qr/ab./); # -&gt; 1
 match_regex_or_array(&quot;abc&quot;, [qr/ab./, &quot;abd&quot;]); # -&gt; 1
This routine can be used to match an item against a regex or a list of
strings/regexes, e.g. when matching against an ACL.
</pre>
<p>Since the smartmatch (&quot;~~&quot;) operator can already match against a list of strings or regexes, this function is currently basically equivalent to:</p>

<pre> if (ref($haystack) eq 'ARRAY') {
     return $needle ~~ @$haystack;
 } else {
     return $needle =~ /$haystack/;
 }
</pre>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>haystack</b>* =&gt; <i>re|str|array[re|str]</i></li> <li><b>needle</b>* =&gt; <i>str</i></li>
</ul>
<p>Return value: (any)</p> <h3>split_array($str_or_re, \@array[, $limit]) =&gt; LIST</h3>
<p>Like the &quot;split()&quot; builtin Perl function, but applies on an array instead of a scalar. It loosely follows the &quot;split()&quot; semantic, with some exceptions.</p> <h3>replace_array_content($aryref, @elems) =&gt; $aryref</h3>
<p>Replace elements in &lt;$aryref&gt; with @elems. Return $aryref. Do not create a new arrayref object (i.e. it is different from: &quot;$aryref = [&quot;new&quot;, &quot;content&quot;]&quot;).</p>
<p>Do not use this function. In Perl you can just use: &quot;splice(@$aryref, 0, length(@$aryref), @elems)&quot; or even easier: &quot;@$aryref = @elems&quot;. I put the function here for reminder.</p> <h2>SEE ALSO</h2>
<p>SHARYANTO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
