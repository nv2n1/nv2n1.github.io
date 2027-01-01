---
title: "Bio::Factory::AnalysisI(3)"
name: "bio-factory-analysisi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-analysisi/"
description: "Bio::Factory::AnalysisI – An interface to analysis tool factory"
---

<p>Bio::Factory::AnalysisI – An interface to analysis tool factory</p> <h2>SYNOPSIS</h2>
<p>This is an interface module - you do not instantiate it. Use Bio::Tools::Run::AnalysisFactory module:</p><pre><code>  use Bio::Tools::Run::AnalysisFactory;
  my $list = Bio::Tools::Run::AnalysisFactory-&gt;new-&gt;available_analyses;</code></pre><h2>DESCRIPTION</h2>
<p>This interface contains all public methods for showing available analyses and for creating objects representing them.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Martin Senger (martin.senger@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Martin Senger and EMBL-EBI. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>http://www.ebi.ac.uk/Tools/webservices/soaplab/guide</dd>
</dl> <h2>APPENDIX</h2>
<p>This is actually the main documentation...</p>
<p>If you try to call any of these methods directly on this &quot;Bio::Factory::AnalysisI&quot; object you will get a <i>not implemented</i> error message. You need to call them on a &quot;Bio::Tools::Run::AnalysisFactory&quot; object instead.</p> <h3>available_categories</h3>
<pre> Usage   : $factory-&gt;available_categories;
 Returns : an array reference with the names of
           available categories
 Args    : none
</pre>
<p>The analysis tools may be grouped into categories by their functional similarity, or by the similar data types they deal with. This method shows all available such categories.</p> <h3>available_analyses</h3>
<pre> Usage   : $factory-&gt;available_analyses;
           $factory-&gt;available_analyses ($category);
 Returns : an array reference with the names of
           all available analyses, or the analyses
           available in the given '$category'
 Args    : none || category_name
</pre>
<p>Show available analyses. Their names usually consist of category analysis names, separated by &quot;::&quot;.</p> <h3>create_analysis</h3>
<pre> Usage   : $factory-&gt;create_analysis ($name);
 Returns : a Bio::Tools::Run::Analyis object
 Args    : analysis name
</pre>
<p>A real <i>factory</i> method creating an analysis object. The created object gets all access and location information from the factory object.</p>
