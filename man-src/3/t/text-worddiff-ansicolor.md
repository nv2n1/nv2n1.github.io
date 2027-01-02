---
title: "Text::WordDiff::ANSIColor(3)"
name: "text-worddiff-ansicolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-worddiff-ansicolor/"
description: "Text::WordDiff::ANSIColor – ANSI colored formatting for Text::WordDiff"
---

<p>Text::WordDiff::ANSIColor - ANSI colored formatting for Text::WordDiff</p> <h2>Synopsis</h2>
<pre><code>    use Text::WordDiff;
    my $diff = word_diff 'file1.txt', 'file2.txt';
    my $diff = word_diff \$string1,   \$string2,   { STYLE =&gt; 'ANSIColor' };
    my $diff = word_diff \*FH1,       \*FH2;       \%options;
    my $diff = word_diff \&amp;reader1,   \&amp;reader2;
    my $diff = word_diff \@records1,  \@records2;
    # May also mix input types:
    my $diff = word_diff \@records1,  'file_B.txt';</code></pre><h2>Description</h2>
<p>This class subclasses Text::WordDiff::Base to provide a formatting class for Text::WordDiff that uses ANSI-standard terminal escape sequences to highlight deleted and inserted text. This formatting class is the default class used by Text::WordDiff; see its documentation for details on its interface. This class should never be used directly.</p>
<p>Text::WordDiff::ANSIColor formats word diffs for viewing in an ANSI-standard terminal session. The diff content is highlighted as follows:</p>
<dl> 
<dt>Deletes</dt> 
<dd>Deleted words will display in bold-faced red. The ANSI standard for strikethrough is also used, but since it is not supported by most terminals, likely will not show up.</dd> 
<dt>Inserts</dt> 
<dd>Inserted words will display in bold-faced, underlined green.</dd>
</dl>
<p>All other content is simply returned.</p> <h2>See Also</h2>
<dl> 
<dt>Text::WordDiff</dt> 
 
<dt>Text::WordDiff::HTML</dt> 

</dl> <h2>Support</h2>
<p>This module is stored in an open repository at the following address:</p>
<p>&lt;https://svn.kineticode.com/Text-WordDiff/trunk/&gt;</p>
<p>Patches against Text::WordDiff are welcome. Please send bug reports to &lt;bug-text-worddiff@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David Wheeler &lt;david@kineticode.com&gt;</p>
<p>Currently maintained by the developers of The Perl Shop &lt;tps@cpan.org&gt;.</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2005-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
