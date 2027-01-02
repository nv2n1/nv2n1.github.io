---
title: "Text::Bidi(3)"
name: "text-bidi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi/"
description: "Text::Bidi – Unicode bidi algorithm using libfribidi"
---

<p>Text::Bidi – Unicode bidi algorithm using libfribidi</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>    # Each displayed line is a "paragraph"
    use Text::Bidi qw(log2vis);
    ($par, $map, $visual) = log2vis($logical);
    # or just
    $visual = log2vis(...);
    # For real paragraphs, need to specify the display width
    ($par, $map, $visual) = log2vis($logical, $width);
    # object oriented approach allows one to display line by line
    $p = new Text::Bidi::Paragraph $logical;
    $visual = $p-&gt;visual($off, $len);</code></pre><h2>EXPORT</h2>
<p>The following functions can be exported (nothing is exported by default):</p>
<ul> <li>&quot;log2vis&quot;</li> <li>&quot;is_bidi&quot;</li> <li>&quot;get_mirror_char&quot;</li> <li>&quot;get_bidi_type_name&quot;</li> <li>&quot;fribidi_version&quot;</li> <li>&quot;unicode_version&quot;</li> <li>&quot;fribidi_version_num&quot;</li>
</ul>
<p>All of them can be exported together using the &quot;:all&quot; tag.</p> <h2>DESCRIPTION</h2>
<p>This module provides basic support for the Unicode bidirectional (Bidi) text algorithm, for displaying text consisting of both left-to-right and right-to-left written languages (such as Hebrew and Arabic.) It does so via a <i>swig</i> interface file to the <i>libfribidi</i> library.</p>
<p>The fundamental purpose of the bidi algorithm is to reorder text given in logical order into text in visually correct order, suitable for display using standard printing commands. ``Logical order'' means that the characters are given in the order in which they would be read if printed correctly. The direction of the text is determined by properties of the Unicode characters, usually without additional hints. See &lt;http://www.unicode.org/unicode/reports/tr9/&gt; for more details on the problem and the algorithm.</p> <h3>Standard usage</h3>
<p>The bidi algorithm works in two stages. The first is on the level of a paragraph, where the direction of each character is computed. The second is on the level of the lines to be displayed. The main practical difference is that the first stage requires only the text of the paragraph, while the second requires knowledge of the width of the displayed lines. The module (or the library) does not determine how the text is broken into paragraphs.</p>
<p>The full interface is provided by Text::Bidi::Paragraph, see there for details. This module provides an abbreviation, &quot;log2vis&quot;, which combines creating a paragraph object with calling &quot;visual&quot; in Text::Bidi::Paragraph on it. It is particularly useful in the case that the whole paragraph should be displayed at once, and the display width is known:</p>

<pre>    $visual = log2vis($logical, $width);
</pre>
<p>There are more options (see &quot;log2vis&quot;), but this is essentially it. The rest of this documentation will probably be useful only to people who are familiar with <i>libfribidi</i> and who wish to extend or modify the module.</p> <h3>The object-oriented approach</h3>
<p>All functions here can be called using either a procedural or an object oriented approach. For example, you may do either</p>

<pre>        $visual = log2vis($logical);
</pre>
<p>or</p>

<pre>        $bidi = new Text::Bidi;
        $visual = $bidi-&gt;log2vis($logical);
</pre>
<p>The advantages of the second form is that it is easier to move to a sub-class, and that two or more objects with different parameters can be used simultaneously. If you are interested in deriving from this class, please see &quot;SUBCLASSING&quot;.</p> <h2>FUNCTIONS</h2> <h3>get_bidi_type_name</h3>
<pre>    say $tb-&gt;get_bidi_type_name($Text::Bidi::Type::LTR); # says 'LTR'
</pre>
<p>Return the string representation of a Bidi character type, as in <b><a href="/docs/linux/man/3-fribidi_get_bidi_type_name/">fribidi_get_bidi_type_name</a></b>(3). Note that for the above example, one needs to use Text::Bidi::Constants.</p> <h3>log2vis</h3>
<pre>    ($p, $visual) = log2vis($logical[,$width[,$dir[,$flags]]]);
</pre>
<p>Convert the input paragraph <b>$logical</b><b></b> to visual. This constructs a Text::Bidi::Paragraph object, and calls &quot;visual&quot; in Text::Bidi::Paragraph several times, as required. <b></b><b>$width</b><b></b> is the maximum width of a line, defaulting to the whole length of the paragraph. <b></b><b>$dir</b><b></b> is the base direction of the paragraph, determined automatically if not provided. <b></b><b>$flags</b><b></b> is as in &quot;visual&quot; in Text::Bidi::Paragraph. The paragraph will be justified to the right if it is RTL.</p>
<p>The output consists of the Text::Bidi::Paragraph object <b>$p</b><b></b> and the visual string <b></b><b>$visual</b><b></b>.</p> <h3><b>is_bidi()</b></h3>
<pre>    my $bidi = is_bidi($logical);
</pre>
<p>Returns true if the input <b>$logical</b><b></b> contains bidi characters. Otherwise, the output of the bidi algorithm will be identical to the input, hence this helps if we want to short-circuit.</p> <h3><b>get_mirror_char()</b></h3>
<pre>    my $mir = get_mirror_char('['); # $mir == ']'
</pre>
<p>Return the mirror character of the input, possibly itself.</p> <h3>fribidi_version</h3>
<pre>    say fribidi_version();
</pre>
<p>Returns the version information for the fribidi library</p> <h3>fribidi_version_num</h3>
<pre>    say fribidi_version_num();
</pre>
<p>Returns the version number for the fribidi library</p> <h3>unicode_version</h3>
<pre>    say unicode_version();
</pre>
<p>Returns the Unicode version used by the fribidi library</p> <h2>SUBCLASSING</h2>
<p>The rest of the documentation is only interesting if you would like to derive from this class. The methods listed under &quot;METHODS&quot; are wrappers around the similarly named functions in libfribidi, and may be useful for this purpose.</p>
<p>If you do sub-class this class, and would like the procedural interface to use your functions, put a line like</p>

<pre>        $Text::Bidi::GlobalClass = __PACKAGE__;
</pre>
<p>in your module.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $tb = new Text::Bidi [tie_byte =&gt; ..., tie_long =&gt; ...];
</pre>
<p>Create a new Text::Bidi object. If the <i>tie_byte</i> or <i>tie_long</i> options are given, they should be the names (strings) of the classes used as dual life arrays, most probably derived class of Text::Bidi::Array::Byte and Text::Bidi::Array::Long, respectively.</p>
<p>This method is probably of little interest for standard (procedural) use.</p> <h3>utf8_to_internal</h3>
<pre>    $la = $tb-&gt;utf8_to_internal($str);
</pre>
<p>Convert the Perl string <i>$str</i><i></i> into the representation used by libfribidi. The result will be a Text::Bidi::Array::Long.</p> <h3>internal_to_utf8</h3>
<pre>    $str = $tb-&gt;internal_to_utf8($la);
</pre>
<p>Convert the long array <i>$la</i><i></i>, representing a string encoded in to format used by libfribidi, into a Perl string. The array <i></i><i>$la</i><i></i> can be either a Text::Bidi::Array::Long, or anything that can be used to construct it.</p> <h3>get_bidi_types</h3>
<pre>    $types = $tb-&gt;get_bidi_types($internal);
</pre>
<p>Returns a Text::Bidi::Array::Long with the list of Bidi types of the text given by $internal, a representation of the paragraph text, as returned by <b>utf8_to_internal()</b>. Wraps <b><a href="/docs/linux/man/3-fribidi_get_bidi_types/">fribidi_get_bidi_types</a></b>(3).</p> <h3>get_joining_types</h3>
<pre>    $types = $tb-&gt;get_joining_types($internal);
</pre>
<p>Returns a Text::Bidi::Array::Byte with the list of joining types of the text given by <b>$internal</b><b></b>, a representation of the paragraph text, as returned by &quot;utf8_to_internal&quot;. Wraps <b><a href="/docs/linux/man/3-fribidi_get_joining_types/">fribidi_get_joining_types</a></b>(3).</p> <h3>get_joining_type_name</h3>
<pre>    say $tb-&gt;get_joining_type_name($Text::Bidi::Joining::U); # says 'U'
</pre>
<p>Return the string representation of a joining character type, as in <b><a href="/docs/linux/man/3-fribidi_get_joining_type_name/">fribidi_get_joining_type_name</a></b>(3). Note that for the above example, one needs to use Text::Bidi::Constants.</p> <h3>get_par_embedding_levels</h3>
<pre>   ($odir, $lvl) = $tb-&gt;get_par_embedding_levels($types[, $dir]);
</pre>
<p>Return the embedding levels of the characters, whose types are given by <i>$types</i><i></i>. <i></i><i>$types</i><i></i> is a Text::Bidi::Array::Long of Bidi types, as returned by &quot;get_bidi_types&quot;. <i></i><i>$dir</i><i></i> is the base paragraph direction. If not given, it defaults to &quot;FRIBIDI_PAR_ON&quot; (neutral).</p>
<p>The output is the resolved paragraph direction <i>$odir</i><i></i>, and the Text::Bidi::Array::Byte array <i></i><i>$lvl</i><i></i> of embedding levels.</p> <h3>join_arabic</h3>
<pre>    $props = $tb-&gt;join_arabic($bidi_types, $lvl, $join_types);
</pre>
<p>Returns a Text::Bidi::Array::Byte with <b>$props</b><b></b>, as returned by <b><a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a></b>(3). The inputs are <b></b><b>$bidi_types</b><b></b>, as returned by &quot;get_bidi_types&quot;, <b></b><b>$lvl</b><b></b>, as returned by &quot;get_par_embedding_levels&quot;, and <b></b><b>$join_types</b><b></b> as returned by &quot;get_joining_types&quot;. Wraps <b><a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a></b>(3).</p> <h3>shaped</h3>
<pre>    ($newp, $shaped) = $tb-&gt;shaped($flags, $lvl, $prop, $internal);
</pre>
<p>Returns the internal representation of the paragraph, with shaping applied. The internal representation of the original paragraph (as returned by &quot;utf8_to_internal&quot;) should be passed in <b>$internal</b><b></b>, while the embedding levels (as returned by &quot;get_par_embedding_levels&quot;) should be in <b></b><b>$lvl</b><b></b>. See the documentation of <i>fribidi-arabic.h</i> for <b></b><b>$flags</b><b></b>, but as a special case, a value of &quot;undef&quot; here skips shaping (returning <b>($prop, </b><b>$internal</b><b>)</b>), while any other false value becomes the default. <b></b><b>$prop</b><b></b> is as returned by &quot;join_arabic&quot;. This method wraps <b><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a></b>(3).</p> <h3>mirrored</h3>
<pre>    $mirrored = $tb-&gt;mirrored($lvl, $internal);
</pre>
<p>Returns the internal representation of the paragraph, with mirroring applied. The internal representation of the original paragraph (as returned by &quot;utf8_to_internal&quot;) should be passed in <b>$internal</b><b></b>, while the embedding levels (as returned by &quot;get_par_embedding_levels&quot;) should be in <b></b><b>$lvl</b><b></b>. This method wraps <b><a href="/docs/linux/man/3-fribidi_shape_mirroring/">fribidi_shape_mirroring</a></b>(3).</p> <h3>reorder</h3>
<pre>    $str = $tb-&gt;reorder($in, $map[, $offset[, $len]]);
    say $tb-&gt;reorder([qw(A B C)], [2, 0, 1]); # says CAB
</pre>
<p>View the array ref <b>$map</b><b></b> as a permutation, and permute the list (of characters) <b></b><b>$in</b><b></b> according to it. The result is joined, to obtain a string. If <b></b><b>$offset</b><b></b> and <b></b><b>$len</b><b></b> are given, returns only that part of the resulting string.</p> <h3>reorder_map</h3>
<pre>    ($elout, $mout) = $tb-&gt;reorder_map($types, $offset, $len, $par,
                                       $map, $el, $flags);
</pre>
<p>Compute the reordering map for bidi types given by <b>$types</b><b></b>, for the interval starting with <b></b><b>$offset</b><b></b> of length <b></b><b>$len</b><b></b>. Note that this part of the algorithm depends on the interval in an essential way. <b></b><b>$types</b><b></b> is an array of types, as computed by &quot;get_bidi_types&quot;. The other arguments are optional:</p>
<dl> 
<dt><b>$par</b><b></b></dt> 
<dd>The base paragraph direction. Computed via &quot;get_par_embedding_levels&quot; if not defined.</dd> 
<dt><b>$map</b><b></b></dt> 
<dd>An array ref (or a Text::Bidi::Array::Long) from a previous call (with a different interval). The method is called repeatedly for the same paragraph, with different intervals, and the reordering map is updated for the given interval. If not defined, initialised to the identity map.</dd> 
<dt><b>$el</b><b></b></dt> 
<dd>The embedding levels. If not given, computed by a call to &quot;get_par_embedding_levels&quot;.</dd> 
<dt><b>$flags</b><b></b></dt> 
<dd>A specification of flags, as described in <b><a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a></b>(3). The flags can be given either as a number (using &quot;$Text::Bidi::Flags::..&quot; from Text::Bidi::Constants), or as a hashref of the form &quot;{REORDER_NSM =&gt; 1}&quot;. Defaults to &quot;FRIBIDI_FLAGS_DEFAULT&quot;.</dd>
</dl>
<p>The output consists of the modified map <b>$mout</b><b></b> (a Text::Bidi::Array::Long), and possibly modified embedding levels <b></b><b>$elout</b><b></b>.</p>
<p>method remove_bidi_marks</p>

<pre>    ($v, $to, $from, $levels) = 
        $tb-&gt;remove_bidi_marks($v[, $to[, $from[, $levels]]])
</pre>
<p>Remove the explicit bidi marks from $v. The optional arguments, if given, are the map from the logical to the visual string, the inverse map, and embedding levels, respectively, as returned by &quot;reorder_map&quot;. The inverse map $from can be obtained from the direct one $to by a command like:</p>

<pre>    @$from[@$map] = 0..$#$map
</pre>
<p>Each of the arguments can be &quot;undef&quot;, in which case it will be skipped. This implements step X9, see <b><a href="/docs/linux/man/3-fribidi_remove_bidi_marks/">fribidi_remove_bidi_marks</a></b>(3).</p> <h2>BUGS</h2>
<p>There are no real tests for any of this.</p>
<p>Shaping is not supported (probably), since I don't know what it is. Help welcome!</p> <h2>SEE ALSO</h2>
<p>Text::Bidi::Paragraph</p>
<p>Text::Bidi::Constants</p>
<p>Encode</p>
<p>The fribidi library &lt;http://fribidi.org/&gt;</p>
<p>Swig &lt;http://www.swig.org&gt;</p>
<p>The unicode bidi algorithm &lt;http://www.unicode.org/unicode/reports/tr9/&gt;</p> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
