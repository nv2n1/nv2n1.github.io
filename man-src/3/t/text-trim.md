---
title: "Text::Trim(3)"
name: "text-trim"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-trim/"
description: "Text::Trim – remove leading and/or trailing whitespace from strings"
---

<p>Text::Trim – remove leading and/or trailing whitespace from strings</p> <h2>VERSION</h2>
<p>version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Trim;
    $text = "\timportant data\n";
    $data = trim $text;
    # now $data contains "important data" and $text is unchanged
    
    # or:
    trim $text; # work in-place, $text now contains "important data"
    @lines = &lt;STDIN&gt;;
    rtrim @lines; # remove trailing whitespace from all lines
    # Alternatively:
    @lines = rtrim &lt;STDIN&gt;;
    # Or even:
    while (&lt;STDIN&gt;) {
        trim; # Change $_ in place
        # ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for removing leading and/or trailing whitespace from strings. It is basically a wrapper around some simple regexes with a flexible context-based interface.</p> <h2>EXPORTS</h2>
<p>All functions are exported by default.</p> <h2>CONTEXT HANDLING</h2> <h3>void context</h3>
<p>Functions called in void context change their arguments in-place</p>

<pre>    trim(@strings); # All strings in @strings are trimmed in-place
    ltrim($text);   # remove leading whitespace on $text
    rtrim;          # remove trailing whitespace on $_
</pre>
<p>No changes are made to arguments in non-void contexts.</p> <h3>list context</h3>
<p>Values passed in are changed and returned without affecting the originals.</p>

<pre>    @result = trim(@strings);    # @strings is unchanged
    @result = rtrim;             # @result contains rtrimmed $_
    ($result) = ltrim(@strings); # like $result = ltrim($strings[0]);
</pre> <h3>scalar context</h3>
<p>As list context but multiple arguments are stringified before being returned. Single arguments are unaffected. This means that under these circumstances, the value of $&quot; ($LIST_SEPARATOR) is used to join the values. If you don't want this, make sure you only use single arguments when calling in scalar context.</p>

<pre>    @strings = (&quot;\thello\n&quot;, &quot;\tthere\n&quot;);
    $trimmed = trim(@strings);
    # $trimmed = &quot;hello there&quot;
    local $&quot; = ', ';
    $trimmed = trim(@strings);
    # Now $trimmed = &quot;hello, there&quot;
    $trimmed = rtrim;
    # $trimmed = $_ minus trailing whitespace
</pre> <h3>Undefined values</h3>
<p>If any of the functions are called with undefined values, the behaviour is in general to pass them through unchanged. When stringifying a list (calling in scalar context with multiple arguments) undefined elements are excluded, but if all elements are undefined then the return value is also undefined.</p>

<pre>    $foo = trim(undef);        # $foo is undefined
    $foo = trim(undef, undef); # $foo is undefined
    @foo = trim(undef, undef); # @foo contains 2 undefined values
    trim(@foo)                 # @foo still contains 2 undefined values
    $foo = trim('', undef);    # $foo is ''
</pre> <h2>FUNCTIONS</h2> <h3>trim</h3>
<p>Removes leading and trailing whitespace from all arguments, or $_ if none are provided.</p> <h3>rtrim</h3>
<p>Like &quot;trim()&quot; but removes only trailing (right) whitespace.</p> <h3>ltrim</h3>
<p>Like &quot;trim()&quot; but removes only leading (left) whitespace.</p> <h2>UNICODE</h2>
<p>Because this module is implemented using Perl regular expressions, it is capable of recognising and removing unicode whitespace characters (such as non-breaking spaces) from scalars with the utf8 flag on. See Encode for details about the utf8 flag.</p>
<p>Note that this only applies in the case of perl versions after 5.8.0 or so.</p> <h2>SEE ALSO</h2>
<p>Brent B. Powers' String::Strip performs a similar function in XS.</p> <h2>AUTHORS</h2>
<p><b>Matt Lawrence</b> &lt;mattlaw@cpan.org&gt; - Original author and maintainer</p>
<p><b>Ryan Thompson</b> &lt;rjt@cpan.org&gt; - Co-maintainer, miscellaneous fixes</p> <h2>SUPPORT</h2>
<p>&lt;https://github.com/rjt-pl/Text-Trim/issues&gt;: Bug reports and feature requests</p>
<p>&lt;https://github.com/rjt-pl/Text-Trim.git&gt;: Source repository</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Terrence Brannon &lt;metaperl@gmail.com&gt; for bringing my attention to String::Strip and suggesting documentation changes.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>&lt;http://dev.perl.org/licenses/artistic.html&gt;</p>
