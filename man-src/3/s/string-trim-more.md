---
title: "String::Trim::More(3)"
name: "string-trim-more"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-trim-more/"
description: "String::Trim::More – Various string trimming utilities"
---

<p>String::Trim::More – Various string trimming utilities</p> <h2>VERSION</h2>
<p>This document describes version 0.03 of String::Trim::More (from Perl distribution String-Trim-More), released on 2017-01-27.</p> <h2>DESCRIPTION</h2>
<p>This is an alternative to String::Trim (and similar modules, see &quot;SEE ALSO&quot;). Instead of a single &quot;trim&quot; function, this module provides several from which you can choose on, depending on your needs.</p> <h2>FUNCTIONS</h2> <h3>ltrim($str) =&gt; STR</h3>
<p>Trim whitespaces (including newlines) at the beginning of string. Equivalent to:</p>

<pre> $str =~ s/\A\s+//s;
</pre> <h3>ltrim_lines($str) =&gt; STR</h3>
<p>Trim whitespaces (not including newlines) at the beginning of each line of string. Equivalent to:</p>

<pre> $str =~ s/^\s+//mg;
</pre> <h3>rtrim($str) =&gt; STR</h3>
<p>Trim whitespaces (including newlines) at the end of string. Equivalent to:</p>

<pre> $str =~ s/[ \t]+\z//s;
</pre> <h3>rtrim_lines($str) =&gt; STR</h3>
<p>Trim whitespaces (not including newlines) at the end of each line of string. Equivalent to:</p>

<pre> $str =~ s/[ \t]+$//mg;
</pre> <h3>trim($str) =&gt; STR</h3>
<p>ltrim + rtrim.</p> <h3>trim_lines($str) =&gt; STR</h3>
<p>ltrim_lines + rtrim_lines.</p> <h3>trim_blank_lines($str) =&gt; STR</h3>
<p>Trim blank lines at the beginning and the end. Won't trim blank lines in the middle. Blank lines include lines with only whitespaces in them.</p> <h3>ellipsis($str[, $maxlen, $ellipsis]) =&gt; STR</h3>
<p>Return $str unmodified if $str's length is less than $maxlen (default 80). Otherwise cut $str to ($maxlen - length($ellipsis)) and append $ellipsis (default '...') at the end.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/String-Trim-More&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-String-Trim-More&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=String-Trim-More&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>For trim functions: String::Trim, Text::Trim, String::Strip, String::Util.</p>
<p>For ellipsis/eliding: Text::Elide (elide at word boundaries), String::Elide::Parts (elide with more options).</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
