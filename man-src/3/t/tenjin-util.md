---
title: "Tenjin::Util(3)"
name: "tenjin-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tenjin-util/"
description: "Tenjin::Util – Utility methods for Tenjin."
---

<p>Tenjin::Util – Utility methods for Tenjin.</p> <h2>SYNOPSIS</h2>
<pre><code>        # in your templates:
        # encode a URL
        [== encode_url('http://www.google.com/search?q=tenjin&amp;ie=utf-8&amp;oe=utf-8&amp;aq=t') =]
        # returns http%3A//www.google.com/search%3Fq%3Dtenjin%26ie%3Dutf-8%26oe%3Dutf-8%26aq%3Dt
        # escape a string of lines of HTML code
        &lt;?pl    my $string = '&lt;h1&gt;You &amp; Me&lt;/h1&gt;\n&lt;h2&gt;Me &amp; You&lt;/h2&gt;'; ?&gt;
        [== text2html($string) =]
        # returns &amp;lt;h1&amp;gt;You &amp;amp; Me&amp;lt;/h1&amp;gt;&lt;br /&gt;\n&amp;lt;h2&amp;gt;Me &amp;amp; You&amp;lt;/h2&amp;gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few utility functions which can be used in your templates for your convenience. These include functions to (un)escape and (en/de)code URLs.</p> <h2>METHODS</h2> <h3>expand_tabs( $str, [$tabwidth] )</h3>
<p>Receives a string that might contain tabs in it, and replaces those tabs with spaces, each tab with the number of spaces defined by $tabwidth, or, if $tabwidth was not passed, with 8 spaces.</p> <h3>escape_xml( $str )</h3>
<p>Receives a string of XML (or (x)HTML) code and converts the characters &lt;&gt;&amp;\' to HTML entities. This is the method that is invoked when you use [= $expression =] in your templates.</p> <h3>unescape_xml( $str )</h3>
<p>Receives a string of escaped XML (or (x)HTML) code (for example, a string that was escaped with the <b>escape_xml()</b> function, and 'unescapes' all HTML entities back to their actual characters.</p> <h3>encode_url( $url )</h3>
<p>Receives a URL and encodes it by escaping 'non-standard' characters.</p> <h3>decode_url( $url )</h3>
<p>Does the opposite of <b>encode_url()</b>.</p> <h3>checked( $val )</h3>
<p>Receives a value of some sort, and if it is a true value, returns the string ' checked=&quot;checked&quot;' which can be appended to HTML checkboxes.</p> <h3>selected( $val )</h3>
<p>Receives a value of some sort, and if it is a true value, returns the string ' selected=&quot;selected&quot;' which can be used in an option in an HTML select box.</p> <h3>disabled( $val )</h3>
<p>Receives a value of some sort, and if it is a true value, returns the string ' disabled=&quot;disabled&quot;' which can be used in an HTML input.</p> <h3>nl2br( $text )</h3>
<p>Receives a string of text containing lines delimited by newline characters (\n, or possibly \r\n) and appends an HTML line break (&lt;br /&gt;) to every line (the newline character is left untouched).</p> <h3>text2html( $text )</h3>
<p>Receives a string of text containing lines delimited by newline characters, and possibly some XML (or (x)HTML) code, escapes that code with <b>escape_xml()</b> and then appends an HTML line break to every line with <b>nl2br()</b>.</p> <h3>tagattr( $name, $expr, [$value] )</h3> <h3>tagattrs( %attrs )</h3> <h3>new_cycle( @items )</h3>
<p>Creates a subroutine reference that can be used for cycling through the items of the @items array. So, for example, you can:</p>

<pre>        my $cycle = new_cycle(qw/red green blue/);
        print $cycle-&gt;(); # prints 'red'
        print $cycle-&gt;(); # prints 'green'
        print $cycle-&gt;(); # prints 'blue'
        print $cycle-&gt;(); # prints 'red' again
</pre> <h2>INTERNAL(?) METHODS</h2> <h3>_p( $expression )</h3>
<p>Wraps a Perl expression in a customized wrapper which will be processed by the Tenjin preprocessor and replaced with the standard [== $expression =].</p> <h3>_P( $expression )</h3>
<p>Wrap a Perl expression in a customized wrapper which will be processed by the Tenjin preprocessor and replaced with the standard [= $expression =], which means the expression will be escaped.</p> <h3>_decode_params( $s )</h3> <h2>SEE ALSO</h2>
<p>Tenjin, Tenjin::Template, Tenjin::Context.</p> <h2>AUTHOR, LICENSE AND COPYRIGHT</h2>
<p>See Tenjin.</p>
