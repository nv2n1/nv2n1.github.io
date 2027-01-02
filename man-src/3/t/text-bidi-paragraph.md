---
title: "Text::Bidi::Paragraph(3)"
name: "text-bidi-paragraph"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi-paragraph/"
description: "Text::Bidi::Paragraph – Run the bidi algorithm on one paragraph"
---

<p>Text::Bidi::Paragraph – Run the bidi algorithm on one paragraph</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Bidi::Paragraph;
    my $par = new Text::Bidi::Paragraph $logical;
    my $offset = 0;
    my $width = 80;
    while ( $offset &lt; $p-&gt;len ) {
        my $v = $p-&gt;visual($offset, $width);
        say $v;
        $offset += $width;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the main interface for applying the bidi algorithm in full generality. In the case where the paragraph can be formatted at once, &quot;log2vis&quot; in Text::Bidi can be used as a shortcut.</p>
<p>A paragraph is processed by creating a Text::Bidi::Paragraph object:</p>

<pre>    $par = new Text::Bidi::Paragraph $logical;
</pre>
<p>Here $logical is the text of the paragraph. This applies the first stages of the bidi algorithm: computation of the embedding levels. Once this is done, the text can be displayed using the &quot;visual&quot; method, which does the reordering.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $par = new Text::Bidi::Paragraph $logical, ...;
</pre>
<p>Create a new object corresponding to a text <b>$logical</b><b></b> in logical order. The other arguments are key-value pairs. The only ones that have a meaning at the moment are <i>bd</i>, which supplies the Text::Bidi object to use, <i>dir</i>, which prescribes the direction of the paragraph, and <i>shape</i>, which determines shaping flags. The value of <i>dir</i> is a constant in &quot;Text::Bidi::Par::&quot; (e.g., $Text::Bidi::Par::RTL; see Text::Bidi::Constants). The value of <i>shape</i> is a constant from <b><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a></b>(3). If it is &quot;undef&quot;, no shaping is done. If it is missing, default shaping will be performed if the paragraph contains Arabic text.</p>
<p>Note that the mere creation of <b>$par</b><b></b> runs the bidi algorithm on the given text <b></b><b>$logical</b><b></b> up to the point of reordering (which is dealt with in &quot;visual&quot;).</p> <h3>par</h3>
<pre>    my $logical = $par-&gt;par;
</pre>
<p>Returns the logical (input) text corresponding to this paragraph.</p> <h3>dir</h3>
<pre>    my $dir = $par-&gt;dir;
</pre>
<p>Returns the direction of this paragraph, a constant in the $Text::Bidi::Par:: namespace.</p> <h3>len</h3>
<pre>    my $len = $par-&gt;len;
</pre>
<p>The length of this paragraph.</p> <h3>types</h3>
<pre>    my $types = $par-&gt;types;
</pre>
<p>The Bidi types of the characters in this paragraph. Each element of @$types is a constant in the $Text::Bidi::Type:: namespace.</p> <h3>levels</h3>
<pre>    my $levels = $par-&gt;levels;
</pre>
<p>The embedding levels for this paragraph. Each element of @$levels is an integer.</p> <h3>bd</h3>
<pre>    my $bd = $par-&gt;bd;
</pre>
<p>The Text::Bidi object used to interface with libfribidi.</p> <h3>map</h3>
<pre>    my $map = $par-&gt;map;
</pre>
<p>The map from the logical text to the visual, i.e., the values in $map are indices in the logical string, so that the $i-th character of the visual string is the character that occurs at &quot;$map-&gt;[$i]&quot; in the logical string.</p>
<p>This is updated on each call to &quot;visual&quot;, so that the map for the full paragraph is correct only after calling &quot;visual&quot; for the whole text.</p> <h3>type_names</h3>
<pre>    @types = $par-&gt;type_names;
</pre>
<p>Returns the list of bidi types as strings</p> <h3>is_rtl</h3>
<pre>    my $rtl = $par-&gt;is_rtl;
</pre>
<p>Returns true if the direction of the paragraph is &quot;RTL&quot; (right to left).</p> <h3>ar_props</h3>
<pre>    $props = $self-&gt;ar_props
</pre>
<p>Return the shaping properties (TODO)</p> <h3>shaped</h3>
<pre>    $shaped = $self-&gt;shaped(flags)
</pre>
<p>Return the shaped paragraph, and fix ar_props (TODO)</p> <h3>visual</h3>
<pre>    my $visual = $par-&gt;visual($offset, $length, $flags);
</pre>
<p>Return the visual representation of the part of the paragraph <b>$par</b><b></b> starting at <b></b><b>$offset</b><b></b> and of length <b></b><b>$length</b><b></b>. <b></b><b>$par</b><b></b> is a Text::Bidi::Paragraph object. All arguments are optional, with <b></b><b>$offset</b><b></b> defaulting to 0 and <b></b><b>$length</b><b></b> to the length till the end of the paragraph (see below from <b></b><b>$flags</b><b></b>).</p>
<p>Note that this method does not take care of right-justifying the text if the paragraph direction is &quot;RTL&quot;. Hence a typical application might look as follows:</p>

<pre>    my $visual = $par-&gt;visual($offset, $width, $flags);
    my $len = length($visual);
    $visual = (' ' x ($width - $len)) . $visual if $par-&gt;is_rtl;
</pre>
<p>Note also that the length of the result might be strictly less than <b>$length</b><b></b>.</p>
<p>The <b>$flags</b><b></b> argument, if defined, should be either a hashref or an integer. If it is a number, its meaning is the same as in <a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a>(3). A hashref is converted to the corresponding values for keys whose value is true. The keys should be the same as the constants in <i>fribidi-types.h</i>, with the prefix &quot;FRIBIDI_FLAGS_&quot; removed.</p>
<p>In addition, the <b>$flags</b><b></b> hashref may contain lower-case keys. The only one recognised at the moment is <i>break</i>. Its value, if given, should be a string at which the line should be broken. Hence, if this key is given, the actual length is potentially reduced, so that the line breaks at the given string (if possible). A typical value for <i>break</i> is ' '.</p> <h2>SEE ALSO</h2>
<p>Text::Bidi</p> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
