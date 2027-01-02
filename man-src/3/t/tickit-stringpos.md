---
title: "Tickit::StringPos(3)"
name: "tickit-stringpos"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-stringpos/"
description: "\"Tickit::StringPos\" – store string position counters"
---

<p>&quot;Tickit::StringPos&quot; – store string position counters</p> <h2>SYNOPSIS</h2>
<pre><code> use Tickit::StringPos;
 use Tickit::Utils qw( string_count );
 my $pos = Tickit::StringPos-&gt;zero;
 string_count( "Here is a message", $pos );
 print "The message consumes ", $pos-&gt;columns, " columns\n";</code></pre><h2>DESCRIPTION</h2>
<p>Instances in this object class store four position counters that relate to counting strings.</p>
<p>The &quot;bytes&quot; member counts UTF-8 bytes which encode individual codepoints. For example the Unicode character U+00E9 is encoded by two bytes 0xc3, 0xa9; it would increment the bytes counter by 2 and the &quot;codepoints&quot; counter by 1.</p>
<p>The &quot;codepoints&quot; member counts individual Unicode codepoints.</p>
<p>The &quot;graphemes&quot; member counts whole composed graphical clusters of codepoints, where combining accents which count as individual codepoints do not count as separate graphemes. For example, the codepoint sequence U+0065 U+0301 would increment the &quot;codepoint&quot; counter by 2 and the &quot;graphemes&quot; counter by 1.</p>
<p>The &quot;columns&quot; member counts the number of screen columns consumed by the graphemes. Most graphemes consume only 1 column, but some are defined in Unicode to consume 2.</p>
<p>Instances are also used to store count limits, where any member may be set to -1 to indicate no limit in that counter.</p> <h2>CONSTRUCTORS</h2> <h3>zero</h3>
<pre>   $pos = Tickit::StringPos-&gt;zero
</pre>
<p>Returns a new instance with all counters set to zero.</p> <h3>limit_bytes</h3> <h3>limit_codepoints</h3> <h3>limit_graphemes</h3> <h3>limit_columns</h3>
<pre>   $pos = Tickit::StringPos-&gt;limit_bytes( $bytes )
   $pos = Tickit::StringPos-&gt;limit_codepoints( $codepoints )
   $pos = Tickit::StringPos-&gt;limit_graphemes( $graphemes )
   $pos = Tickit::StringPos-&gt;limit_columns( $columns )
</pre>
<p>Return a new instance with one counter set to the given limit and the other three counters set to -1.</p> <h2>METHODS</h2> <h3>bytes</h3> <h3>codepoints</h3> <h3>graphemes</h3> <h3>columns</h3>
<pre>   $bytes = $pos-&gt;bytes
   $codepoints = $pos-&gt;codepoints
   $graphemes = $pos-&gt;graphemes
   $columns = $pos-&gt;columns
</pre>
<p>Return the current value the counters.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
