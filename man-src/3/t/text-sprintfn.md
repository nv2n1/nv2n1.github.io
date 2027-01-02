---
title: "Text::sprintfn(3)"
name: "text-sprintfn"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-sprintfn/"
description: "Text::sprintfn – Drop-in replacement for sprintf(), with named parameter support"
---

<p>Text::sprintfn – Drop-in replacement for sprintf(), with named parameter support</p> <h2>VERSION</h2>
<p>This document describes version 0.090 of Text::sprintfn (from Perl distribution Text-sprintfn), released on 2019-11-19.</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::sprintfn; # by default exports sprintfn() and printfn()
 # with no hash, behaves just like printf
 printfn '&lt;%04d&gt;', 1, 2; # &lt;0001&gt;
 # named parameter
 printfn '&lt;%(v1)-4d&gt;', {v1=&gt;-2}; # &lt;-2  &gt;
 # mixed named and positional
 printfn '&lt;%d&gt; &lt;%(v1)d&gt; &lt;%d&gt;', {v1=&gt;1}, 2, 3; # &lt;2&gt; &lt;1&gt; &lt;3&gt;
 # named width
 printfn "&lt;%(v1)(v2).1f&gt;", {v1=&gt;3, v2=&gt;4}; # &lt;   3&gt;
 # named precision
 printfn "&lt;%(v1)(v2).(v2)f&gt;", {v1=&gt;3, v2=&gt;4}; # &lt;3.0000&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides <b>sprintfn()</b> and <b>printfn()</b>, which are like <b>sprintf()</b> and <b>printf()</b>, with the exception that they support named parameters from a hash.</p> <h2>RATIONALE</h2>
<p>There exist other CPAN modules for string formatting with named parameter support. Two of such modules are String::Formatter and Text::Sprintf::Named. This module is far simpler to use and retains all of the features of Perl's <b>sprintf()</b> (which we like, or perhaps hate, but nevertheless are familiar with).</p>
<p>String::Formatter requires you to create a new formatter function first. Text::Sprintf::Named also accordingly requires you to instantiate an object first. There is currently no way to mix named and positional parameters. And you don't get the full features of <b>sprintf()</b>.</p> <h2>HOW IT WORKS</h2>
<p>Text::sprintfn works by converting the format string into sprintf format, i.e. replacing the named parameters like &quot;%(foo)s&quot; to something like &quot;%11$s&quot;.</p> <h2>DOWNSIDES</h2>
<p>Currently the main downside is speed. &quot;sprintfn()&quot; is about 2-3 orders of magnitude slower than &quot;sprintf()&quot;. See Bencher::Scenario::Textsprintfn for benchmarks.</p> <h2>TIPS AND TRICKS</h2> <h3>Common mistake 1</h3>
<p>Writing</p>

<pre> %(var)
</pre>
<p>instead of</p>

<pre> %(var)s
</pre> <h3>Common mistake 2 (a bit more newbish)</h3>
<p>Writing</p>

<pre> sprintfn $format, %hash, ...;
</pre>
<p>instead of</p>

<pre> sprintfn $format, \%hash, ...;
</pre> <h3>Alternative hashes</h3>
<p>You have several hashes (%h1, %h2, %h3) which should be consulted for values. You can either merge the hash first:</p>

<pre> %h = (%h1, %h2, %h3); # or use some hash merging module
 printfn $format, \%h, ...;
</pre>
<p>or create a tied hash which can consult hashes for you:</p>

<pre> tie %h, 'Your::Module', \%h1, \%h2, \%h3;
 printfn $format, \%h, ...;
</pre> <h2>FUNCTIONS</h2> <h3>sprintfn $fmt, \%hash, ...</h3>
<p>If first argument after format is not a hash, <b>sprintfn()</b> will behave exactly like <b>sprintf()</b>.</p>
<p>If hash is given, <b>sprintfn()</b> will look for named parameters in argument and supply the values from the hash. Named parameters are surrounded with parentheses, i.e. &quot;(NAME)&quot;. They can occur in format parameter index:</p>

<pre> %2$d        # sprintf version, take argument at index 2
 %(two)d     # $ is optional
 %(two)$d    # same
</pre>
<p>or in width:</p>

<pre> %-10d       # sprintf version, use (minimum) width of 10
 %-(width)d  # like sprintf, but use width from hash key 'width'
 %(var)-(width)d  # format hash key 'var' with width from hash key 'width'
</pre>
<p>or in precision:</p>

<pre> %6.2f       # sprintf version, use precision of 2 decimals
 %6.(prec)f  # like sprintf, but use precision from hash key 'prec'
 %(width).(prec)f
 %(var)(width).(prec)f
</pre>
<p>The existence of formats using hash keys will not affect indexes of the rest of the argument, example:</p>

<pre> sprintfn &quot;&lt;%(v1)s&gt; &lt;%2$d&gt; &lt;%d&gt;&quot;, {v1=&gt;10}, 0, 1, 2; # &quot;&lt;10&gt; &lt;2&gt; &lt;0&gt;&quot;
</pre>
<p>Like <b>sprintf()</b>, if format is unknown/erroneous, it will be printed as-is.</p>
<p>There is currently no way to escape &quot;)&quot; in named parameter, e.g.:</p>

<pre> %(var containing ))s
</pre> <h3>printfn $fmt, ...</h3>
<p>Equivalent to: print sprintfn($fmt, ...).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Text-sprintfn&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Text-sprintfn&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Text-sprintfn&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p><b>sprintf()</b> section on perlfunc</p>
<p>String::Formatter</p>
<p>Text::Sprintf::Named</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2015, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
