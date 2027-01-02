---
title: "Text::Lorem(3)"
name: "text-lorem"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-lorem/"
description: "Text::Lorem – Generate random Latin looking text"
---

<p>Text::Lorem – Generate random Latin looking text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Lorem;
    my $text = Text::Lorem-&gt;new();
    # Generate a string of text with 5 words
    $words = $text-&gt;words(5);
    # Generate a list of 5 words
    @words = $text-&gt;words(5);
    # Generate a string of text with 2 sentences
    $sentences = $text-&gt;sentences(2);
    # Generate a list of 2 sentences
    @sentences = $text-&gt;sentences(2);
    # Generate a string of text with 3 paragraphs
    $paragraphs = $text-&gt;paragraphs(3);
    # Generate a list of 3 paragraphs
    @paragraphs = $text-&gt;paragraphs(3);</code></pre><h2>DESCRIPTION</h2>
<p>Often when developing a website or other application it's important to have placeholders for content. This module generates prescribed amounts of fake Latin text.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new()&quot;</dt> 
<dd>The default constructor, &quot;new()&quot; takes no arguments and returns a Text::Lorem object.</dd>
</dl> <h2>METHODS</h2>
<p>All methods below will return a string in scalar context or list in list context.</p>
<dl> 
<dt>&quot;words( INTEGER )&quot;</dt> 
<dd>Returns INTEGER fake Latin words.</dd> 
<dt>&quot;sentences( INTEGER )&quot;</dt> 
<dd>Returns INTEGER sentences in fake Latin.</dd> 
<dt>&quot;paragraphs( INTEGER )&quot;</dt> 
<dd>Returns INTEGER paragraphs of fake Latin text.</dd>
</dl> <h2>THANKS</h2>
<p>Thanks to the guys who pushed me off the cliff called comfort and into the scary world of Perl: James Duncan, Leon Brocard.</p> <h2>AUTHOR</h2>
<p>Adeola Awoyemi (adeola@cpan.org)</p> <h2>SEE ALSO</h2>
<pre>  L&lt;WWW::Lipsum&gt; and L&lt;http://lipsum.com/&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 by Adeola Awoyemi. This software is released under the same license as Perl itself.</p>
