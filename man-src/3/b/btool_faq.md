---
title: "btool_faq(3)"
name: "btool_faq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-btool_faq/"
description: "btool_faq – Frequently-Asked Questions about btparse and Text::BibTeX"
---

<p>btool_faq – Frequently-Asked Questions about btparse and Text::BibTeX</p> <h2>DESCRIPTION</h2>
<p>This document attempts to address questions that I have been asked several times, and are easy to answer -- but not by perusing the documentation. For various reasons, the answers tend to be thinly distributed across several man pages, making it difficult to figure out what's going on. Hence, this man page will attempt to tie together various strands of thought, providing quick, focused, &quot;How do I do X?&quot; answers as opposed to lengthy descriptions of the capabilities and conventions of the btOOL libraries.</p> <h2>PERL LIBRARY</h2>
<p>This section covers questions that users of &quot;Text::BibTeX&quot;, the Perl component of <b>btOOL</b>, have asked.</p> <h3>Why aren't the BibTeX &quot;month&quot; macros defined?</h3>
<p>Because they're bibliography-specific, and &quot;Text::BibTeX&quot; by default doesn't impose any assumptions about a particular type of database or data-processing domain on your entries. The problem arises when you parse entries from a file, say <i>foo.bib</i> that quite sensibly use the month macros (&quot;jan&quot;, &quot;feb&quot;, etc.) provided by the BibTeX standard style files:</p>

<pre>   $bibfile = Text::BibTeX::File-&gt;new('foo.bib')    # open file
      or die &quot;foo.bib: $!\n&quot;;
   $entry = Text::BibTeX::Entry-&gt;new($bibfile);     # parse first entry
</pre>
<p>Using this code, you might get an &quot;undefined macro&quot; warning for every entry parsed from <i>foo.bib</i>. Apart from the superficial annoyance of all those warning messages, the undefined macros are expanded as empty strings, meaning you lose any information about them---not good.</p>
<p>You could always kludge it and forcibly define the month macros yourself. Prior to release 0.30, this had to be done by parsing a set of fake entries, but now &quot;Text::BibTeX&quot; provides a direct interface to the underlying macro table. You <i>could</i> just do this before parsing any entries:</p>

<pre>   use Text::BibTeX qw(:macrosubs);
   # ...
   my %month = (jan =&gt; 'January', feb =&gt; 'February', ... );
   add_macro_text ($macro, $value) 
      while (($macro, $value) = each %month);
</pre>
<p>But there's a better way that's more in keeping with how things are done under BibTeX (where default macros are defined in the style file): use &quot;Text::BibTeX&quot;'s object-oriented analogue to style files, called structure modules. &quot;Text::BibTeX&quot; provides a structure module, &quot;Text::BibTeX::Bib&quot;, that (partially) emulates the standard style files of BibTeX 0.99, including the definition of month macros. Structure modules are specified on a per-file basis by using the &quot;set_structure&quot; method on a &quot;Text::BibTeX::File&quot; object. It's quite simple to tell &quot;Text::BibTeX&quot; that entries from $bibfile are expected to conform to the &quot;Bib&quot; structure (which is implemented by the &quot;Text::BibTeX::Bib&quot; module, but you don't really need to know that):</p>

<pre>   $bibfile = Text::BibTeX::File-&gt;new('foo.bib')
      or die &quot;foo.bib: $!\n&quot;;
   $bibfile-&gt;set_structure ('Bib');
</pre>
<p>You probably shouldn't hardcode the name of a particular structure in your programs, though, as there will eventually be a multitude of structure modules to choose from (just as there are a multitude of BibTeX style files to choose from). My preferred approach is to make the structure a command-line option which defaults to &quot;Bib&quot; (since that's the only structure actually implemented as of this writing).</p> <h3>How do I append to a BibTeX file?</h3>
<p>Just open it in append mode, and write entries to it as usual. Remember, a &quot;Text::BibTeX::File&quot; object is mainly a wrapper around an &quot;IO::File&quot; object, and the &quot;Text::BibTeX::File::open&quot; method (and thus &quot;new&quot; as well) is just a front-end to &quot;IO::File::open&quot;. &quot;IO::File::open&quot;, in turn, is a front-end either to Perl's builtin &quot;open&quot; (if called with one argument) or &quot;sysopen&quot; (two or three arguments). To save you the trouble of going off and reading all those man pages, here's the trick: if you pass just a filename to &quot;Text::BibTeX::File&quot;'s &quot;new&quot; method, then it's treated just like a filename passed to Perl's builtin &quot;open&quot;:</p>

<pre>   my $append_file = Text::BibTeX::File-&gt;new(&quot;&gt;&gt;$filename&quot;)
      or die &quot;couldn't open $filename for appending: $!\n&quot;;
</pre>
<p>opens $filename for appending. If, later on, you have an entry from another file (say $entry), then you can append it to $append_file by just writing it as usual:</p>

<pre>   $entry-&gt;write ($append_file);
</pre>
<p>See &quot;append_entries&quot; in the <i>examples/</i> subdirectory of the &quot;Text::BibTeX&quot; distribution for a complete example.</p> <h2>C LIBRARY</h2>
<p>This section covers frequently-asked questions about <b>btparse</b>, the C component of <b>btOOL</b>.</p> <h3>Is there a Python binding for <b>btparse</b> yet?</h3>
<p>Not that I know of. I haven't written one. If you do so, please let me know about it.</p> <h2>SEE ALSO</h2>
<p>btparse, Text::BibTeX</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
