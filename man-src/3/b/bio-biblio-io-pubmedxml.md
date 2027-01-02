---
title: "Bio::Biblio::IO::pubmedxml(3)"
name: "bio-biblio-io-pubmedxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-io-pubmedxml/"
description: "Bio::Biblio::IO::pubmedxml – a converter of XML files with PUBMED citations"
---

<p>Bio::Biblio::IO::pubmedxml – a converter of XML files with PUBMED citations</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Do not use this object directly, it is recommended to access it and use it through the Bio::Biblio::IO module:</p><pre><code>  use Bio::Biblio::IO;
  my $io = Bio::Biblio::IO-&gt;new(-format =&gt; 'pubmedxml');</code></pre><h2>DESCRIPTION</h2>
<p>This object reads bibliographic citations in XML/MEDLINE format and converts them into <i>Bio::Biblio::RefI</i> objects. It is an implementation of methods defined in <i>Bio::Biblio::IO</i>.</p>
<p>The main documentation details are to be found in Bio::Biblio::IO.</p> <h2>FUNCTIONS</h2> <h3>handle_start</h3> <h3>handle_end</h3> <h2>INTERNAL METHODS</h2> <h3>_initialize</h3> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;senger@ebi.ac.uk&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
