---
title: "Text::WordDiff::HTML(3)"
name: "text-worddiff-html"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-worddiff-html/"
description: "Text::WordDiff::HTML – XHTML formatting for Text::WordDiff"
---

<p>Text::WordDiff::HTML - XHTML formatting for Text::WordDiff</p> <h2>Synopsis</h2>
<pre><code>    use Text::WordDiff;
    my $diff = word_diff 'file1.txt', 'file2.txt'; { STYLE =&gt; 'HTML' };
    my $diff = word_diff \$string1,   \$string2,    { STYLE =&gt; 'HTML' };
    my $diff = word_diff \*FH1,       \*FH2,        { STYLE =&gt; 'HTML' };
    my $diff = word_diff \&amp;reader1,   \&amp;reader2,    { STYLE =&gt; 'HTML' };
    my $diff = word_diff \@records1,  \@records2,   { STYLE =&gt; 'HTML' };
    # May also mix input types:
    my $diff = word_diff \@records1,  'file_B.txt', { STYLE =&gt; 'HTML' };</code></pre><h2>Description</h2>
<p>This class subclasses Text::WordDiff::Base to provide a XHTML formatting for Text::WordDiff. See Term::WordDiff for usage details. This class should never be used directly.</p>
<p>Text::WordDiff::HTML formats word diffs for viewing in a Web browser. The diff content is highlighted as follows:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;&lt;div class=&quot;file&quot;&gt;&quot; <p>This element contains the entire contents of the diff &quot;file&quot; returned by &quot;word_diff()&quot;. All of the following elements are subsumed by this one.</p> </dd>
</dl> <ul> <li>&quot;&lt;span class=&quot;fileheader&quot;&gt;&quot; <p>The header section for the files being &quot;diff&quot;ed, usually something like:</p>  <pre>  --- in.txt    Thu Sep  1 12:51:03 2005
  +++ out.txt   Thu Sep  1 12:52:12 2005
    </pre> <p>This element immediately follows the opening &quot;file&quot; &quot;&lt;div&gt;&quot; element, but will not be present if Text::WordDif cannot deterimine the file names for both files being compared.</p> </li> <li>&quot;&lt;span class=&quot;hunk&quot;&gt;&quot; <p>This element contains a single diff &quot;hunk&quot;. Each hunk may contain the following elements:</p> </li>
</ul> <ul> <li>&quot;&lt;ins&gt;&quot; <p>Inserted content.</p> </li> <li>&quot;&lt;del&gt;&quot; <p>Deleted content.</p> </li>
</ul>  
<p>You may do whatever you like with these elements and classes; I highly recommend that you style them using CSS. You'll find an example CSS file in the <i>eg</i> directory in the Text-WordDiff distribution.</p> <h2>See Also</h2>
<dl> 
<dt>Text::WordDiff</dt> 
 
<dt>Text::WordDiff::ANSIColor</dt> 

</dl> <h2>Support</h2>
<p>This module is stored in an open repository at the following address:</p>
<p>&lt;https://svn.kineticode.com/Text-WordDiff/trunk/&gt;</p>
<p>Patches against Text::WordDiff are welcome. Please send bug reports to &lt;bug-text-worddiff@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David Wheeler &lt;david@kineticode.com&gt;</p>
<p>Currently maintained by the developers of The Perl Shop &lt;tps@cpan.org&gt;.</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2005-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
