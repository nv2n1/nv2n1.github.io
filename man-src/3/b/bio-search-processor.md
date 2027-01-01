---
title: "Bio::Search::Processor(3)"
name: "bio-search-processor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-processor/"
description: "Bio::Search::Processor – DESCRIPTION of Object"
---

<p>Bio::Search::Processor – DESCRIPTION of Object</p> <h2>SYNOPSIS</h2>
<pre><code>Give standard usage here</code></pre><h2>DESCRIPTION</h2>
<p>Describe the object here</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey</h2>
<p>Email amackey@virginia.edu</p>
<p>Describe contact details here</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $proc = Bio::Search::Processor-&gt;new -file      =&gt; $filename,
                                              -algorithm =&gt; 'Algorithm' ;
 Function: Used to specify and initialize a data processor of search
           algorithm results.
 Returns : A processor specific to the algorithm type, if it exists.
 Args    : -file =&gt; filename
           -algorithm =&gt; algorithm specifier
           -fh =&gt; filehandle to attach to (file or fh required)
</pre>
