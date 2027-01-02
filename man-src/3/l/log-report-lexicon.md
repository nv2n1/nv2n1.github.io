---
title: "Log::Report::Lexicon(3)"
name: "log-report-lexicon"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon/"
description: "Log::Report::Lexicon – translation component of Log::Report"
---

<p>Log::Report::Lexicon – translation component of Log::Report</p>  <h2>DESCRIPTION</h2>
<p>This module is the main extry point for the distribution, but has currently no further use. This distribution contains all components of Log::Report which handle translations.</p>
<p>If you do not need translations, you do not need to install this module. When you use Log::Report and need to add translations, it may be very little work: when you nicely wrote texts in the advised message format like</p>

<pre>  print __x&quot;Greetings to you, {name}&quot;, name =&gt; $name;
  fault __x&quot;cannot open file {filename}&quot;, filename =&gt; $fn;
</pre>
<p>then all is in perfect condition to introduce translations: it requires very little to no additions to the existing code!</p>
<p>In this distribution:</p>
<ul> <li>Log::Report::Extract <p>Logic used by the <i>xgettext-perl</i> binary (also included here) to extract msgid's from perl scripts and (website) templates.</p> </li> <li>Log::Report::Lexicon::Table <p>Translation table administration, in PO or MO format.</p> </li> <li>Log::Report::Lexicon::Index <p>Translation table file file administration, understanding locales, domains, and attributes in the filenames.</p> </li> <li>Log::Report::Translator <p>The run-time component of translations.</p> </li>
</ul> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 

</dl> <h3>Accessors</h3> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
