---
title: "bytes(3)"
name: "bytes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bytes/"
description: "bytes – Perl pragma to expose the individual bytes of characters"
---

<p>bytes – Perl pragma to expose the individual bytes of characters</p> <h2>NOTICE</h2>
<p>Because the bytes pragma breaks encapsulation (i.e. it exposes the innards of how the perl executable currently happens to store a string), the byte values that result are in an unspecified encoding.</p>
<p><b>Use of this module for anything other than debugging purposes is</b> <b>strongly discouraged.</b> If you feel that the functions here within might be useful for your application, this possibly indicates a mismatch between your mental model of Perl Unicode and the current reality. In that case, you may wish to read some of the perl Unicode documentation: perluniintro, perlunitut, perlunifaq and perlunicode.</p> <h2>SYNOPSIS</h2>
<pre><code>    use bytes;
    ... chr(...);       # or bytes::chr
    ... index(...);     # or bytes::index
    ... length(...);    # or bytes::length
    ... ord(...);       # or bytes::ord
    ... rindex(...);    # or bytes::rindex
    ... substr(...);    # or bytes::substr
    no bytes;</code></pre><h2>DESCRIPTION</h2>
<p>Perl's characters are stored internally as sequences of one or more bytes. This pragma allows for the examination of the individual bytes that together comprise a character.</p>
<p>Originally the pragma was designed for the loftier goal of helping incorporate Unicode into Perl, but the approach that used it was found to be defective, and the one remaining legitimate use is for debugging when you need to non-destructively examine characters' individual bytes. Just insert this pragma temporarily, and remove it after the debugging is finished.</p>
<p>The original usage can be accomplished by explicit (rather than this pragma's implicit) encoding using the Encode module:</p>

<pre>    use Encode qw/encode/;
    my $utf8_byte_string   = encode &quot;UTF8&quot;,   $string;
    my $latin1_byte_string = encode &quot;Latin1&quot;, $string;
</pre>
<p>Or, if performance is needed and you are only interested in the UTF-8 representation:</p>

<pre>    utf8::encode(my $utf8_byte_string = $string);
</pre>
<p>&quot;no bytes&quot; can be used to reverse the effect of &quot;use bytes&quot; within the current lexical scope.</p>
<p>As an example, when Perl sees &quot;$x = chr(400)&quot;, it encodes the character in UTF-8 and stores it in $x. Then it is marked as character data, so, for instance, &quot;length $x&quot; returns 1. However, in the scope of the &quot;bytes&quot; pragma, $x is treated as a series of bytes - the bytes that make up the UTF8 encoding - and &quot;length $x&quot; returns 2:</p>

<pre> $x = chr(400);
 print &quot;Length is &quot;, length $x, &quot;\n&quot;;     # &quot;Length is 1&quot;
 printf &quot;Contents are %vd\n&quot;, $x;         # &quot;Contents are 400&quot;
 {
     use bytes; # or &quot;require bytes; bytes::length()&quot;
     print &quot;Length is &quot;, length $x, &quot;\n&quot;; # &quot;Length is 2&quot;
     printf &quot;Contents are %vd\n&quot;, $x;     # &quot;Contents are 198.144 (on
                                          # ASCII platforms)&quot;
 }
</pre>
<p>chr(), ord(), substr(), index() and rindex() behave similarly.</p>
<p>For more on the implications, see perluniintro and perlunicode.</p>
<p>bytes::length() is admittedly handy if you need to know the <b>byte length</b> of a Perl scalar. But a more modern way is:</p>

<pre>   use Encode 'encode';
   length(encode('UTF-8', $scalar))
</pre> <h2>LIMITATIONS</h2>
<p>bytes::substr() does not work as an <b><i>lvalue()</i></b><i></i>.</p> <h2>SEE ALSO</h2>
<p>perluniintro, perlunicode, utf8, Encode</p>
