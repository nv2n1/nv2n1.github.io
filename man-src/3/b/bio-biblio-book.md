---
title: "Bio::Biblio::Book(3)"
name: "bio-biblio-book"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-book/"
description: "Bio::Biblio::Book – Representation of a book"
---

<p>Bio::Biblio::Book – Representation of a book</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Bio::Biblio::Book-&gt;new(-identifier =&gt; '123abc',
                                  -editor =&gt; Bio::Biblio::Person-&gt;new
                                            (-lastname =&gt; 'Loukides'),
                                  -isbn  =&gt; '0-596-00068-5');
  #--- OR ---
    $obj = Bio::Biblio::Book-&gt;new();
    $obj-&gt;isbn ('0-596-00068-5');</code></pre><h2>DESCRIPTION</h2>
<p>A storage object for a book. See its place in the class hierarchy in http://www.ebi.ac.uk/~senger/openbqs/images/bibobjects_perl.gif</p> <h3>Attributes</h3>
<p>The following attributes are specific to this class (however, you can also set and get all attributes defined in the parent classes):</p>

<pre>  edition
  editor    type: Bio::Biblio::Provider
  isbn
  series
  title
  volume
</pre> <h2>SEE ALSO</h2>
<ul> <li>OpenBQS home page <p>http://www.ebi.ac.uk/~senger/openbqs/</p> </li> <li>Comments to the Perl client <p>http://www.ebi.ac.uk/~senger/openbqs/Client_perl.html</p> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;senger@ebi.ac.uk&gt;</p>
<p>Heikki Lehvaslaiho &lt;heikki@bioperl.org&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
