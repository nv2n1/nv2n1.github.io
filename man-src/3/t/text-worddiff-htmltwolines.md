---
title: "Text::WordDiff::HTMLTwoLines(3)"
name: "text-worddiff-htmltwolines"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-worddiff-htmltwolines/"
description: "Text::WordDiff::HTMLTwoLines – XHTML formatting for Text::WordDiff with content on two lines"
---

<p>Text::WordDiff::HTMLTwoLines - XHTML formatting for Text::WordDiff with content on two lines</p> <h2>Synopsis</h2>
<pre><code>    use Text::WordDiff;
    my $diff = word_diff 'file1.txt', 'file2.txt';  { STYLE =&gt; 'HTMLTwoLines' };
    my $diff = word_diff \$string1,   \$string2,    { STYLE =&gt; 'HTMLTwoLines' };
    my $diff = word_diff \*FH1,       \*FH2,        { STYLE =&gt; 'HTMLTwoLines' };
    my $diff = word_diff \&amp;reader1,   \&amp;reader2,    { STYLE =&gt; 'HTMLTwoLines' };
    my $diff = word_diff \@records1,  \@records2,   { STYLE =&gt; 'HTMLTwoLines' };
    # May also mix input types:
    my $diff = word_diff \@records1,  'file_B.txt', { STYLE =&gt; 'HTMLTwoLines' };</code></pre><h2>Description</h2>
<p>This class subclasses Text::WordDiff::Base to provide a XHTML formatting for Text::WordDiff. See Term::WordDiff for usage details. This class should never be used directly.</p>
<p>Text::WordDiff::HTMLTwoLines formats word diffs for viewing in a Web browser. The output is similar to that produced by Term::WordDiff::HTML but the two lines (or files, records, etc.) are shown separately, with deleted items highlighted in the first line and inserted items highlighted in the second. HTMLTwoLines puts a span tag around each word or set of words in the diff.</p>
<p>The diff content is highlighted as follows:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;&lt;div class=&quot;file&quot;&gt;&quot; <p>The inputs to &quot;word_diff()&quot; are each contained in a div element of class &quot;file&quot;. All the following results are subsumed by these elements.</p> </dd>
</dl> <ul> <li>&quot;&lt;span class=&quot;fileheader&quot;&gt;&quot; <p>The header section for the files being &quot;diff&quot;ed, usually something like:</p>  <pre>  --- in.txt    Thu Sep  1 12:51:03 2005
    </pre> <p>for the first file, and</p>  <pre>  +++ out.txt   Thu Sep  1 12:52:12 2005
    </pre> <p>for the second.</p> <p>This element immediately follows the opening &quot;file&quot; &quot;&lt;div&gt;&quot; element, but will not be present if Text::WordDiff cannot determine the file names for both files being compared.</p> </li> <li>&quot;&lt;span class=&quot;hunk&quot;&gt;&quot; <p>This element contains a single diff &quot;hunk&quot;. Each hunk may contain the following elements:</p> </li>
</ul> <ul> <li>&quot;&lt;ins&gt;&quot; <p>Inserted content.</p> </li> <li>&quot;&lt;del&gt;&quot; <p>Deleted content.</p> </li>
</ul>  
<p>You may do whatever you like with these elements and classes; I highly recommend that you style them using CSS. You'll find an example CSS file in the <i>eg</i> directory in the Text-WordDiff distribution.</p> <h2>See Also</h2>
<dl> 
<dt>Text::WordDiff</dt> 
 
<dt>Text::WordDiff::ANSIColor</dt> 
 
<dt>Text::WordDiff::ANSIColor</dt> 

</dl> <h2>Author</h2>
<p>Amelia Ireland &lt;join(&quot;.&quot;, $firstname, $lastname) . &quot;@gmail.com&quot;&gt;</p>
<p>Currently maintained by the developers of The Perl Shop &lt;tps@cpan.org&gt;.</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2011 Amelia Ireland. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
