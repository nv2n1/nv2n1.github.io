---
title: "Text::Xslate::Bridge::Star(3)"
name: "text-xslate-bridge-star"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-bridge-star/"
description: "Text::Xslate::Bridge::Star – Selection of common utilities for templates"
---

<p>Text::Xslate::Bridge::Star – Selection of common utilities for templates</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new(
        module =&gt; ['Text::Xslate::Bridge::Star'],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a selection of utilities for templates.</p> <h2>FUNCTIONS</h2> <h3>lc($str)</h3>
<p>Returns a lower-cased version of <i>$str</i><i></i>. The same as CORE::lc(), but returns undef if <i></i><i>$str</i><i></i> is undef.</p>
<p>See &quot;lc&quot; in perldoc for details.</p> <h3>uc($str)</h3>
<p>Returns a upper-cased version of <i>$str</i><i></i>. The same as CORE::uc(), but returns undef if <i></i><i>$str</i><i></i> is undef.</p>
<p>See &quot;uc&quot; in perldoc for details.</p> <h3>&quot;substr($str, $offset, $len)&quot;</h3>
<p>Extracts a substring out of <i>$str</i><i></i> and returns it. The same as CORE::substr(), but returns undef if <i></i><i>$str</i><i></i> is undef.</p>
<p>See &quot;substr&quot; in perldoc for details.</p> <h3>&quot;sprintf($fmt, args...)&quot;</h3>
<p>Returns a string formatted by the CORE::sprintf(). $fmt must be a defined value.</p>
<p>See &quot;sprintf&quot; in perldoc for details.</p> <h3>rx($regex_pattern)</h3>
<p>Compiles <i>$regex_patter</i><i></i> as a regular expression and return the regex object. You can pass a regex object to match() or replace() described below. The same as &quot;qr//&quot; operator in Perl.</p> <h3>&quot;match($str, $pattern)&quot;</h3>
<p>Tests if <i>$str</i><i></i> matches <i></i><i>$pattern</i><i></i>. <i></i><i>$pattern</i><i></i> may be a string or a regex object.</p>
<p>Like &quot;$str =~ $pattern&quot; in Perl but you have to pass a regex object explicitly if you can use regular expressions.</p>
<p>Examples:</p>

<pre>    : match(&quot;foo bar baz&quot;, &quot;foo&quot;)     ? &quot;true&quot; : &quot;false&quot; # true
    : match(&quot;foo bar baz&quot;, &quot;f..&quot;)     ? &quot;true&quot; : &quot;false&quot; # false
    : match(&quot;foo bar baz&quot;, rx(&quot;f..&quot;)) ? &quot;true&quot; : &quot;false&quot; # true
</pre> <h3>&quot;replace($str, $pattern, $replacement)&quot;</h3>
<p>Replaces all the <i>$pattern</i><i></i>s in <i></i><i>$str</i><i></i> with <i></i><i>$replacement</i><i></i>s. Like as &quot;$str =~ s/$pattern/$replacement/g&quot; but you have to pass a regex object explicitly if you can use regular expressions.</p> <h3>&quot;split($str [, $pattern [, $limit]])&quot;</h3>
<p>Splits the string <i>$str</i><i></i> into a list of strings and returns the list.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Bridge</p>
<p>perlfunc</p>
