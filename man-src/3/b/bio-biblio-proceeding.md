---
title: "Bio::Biblio::Proceeding(3)"
name: "bio-biblio-proceeding"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-proceeding/"
description: "Bio::Biblio::Proceeding – representation of a conference proceeding"
---

<p>Bio::Biblio::Proceeding – representation of a conference proceeding</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Bio::Biblio::Proceeding-&gt;new(-title =&gt; 'JavaONE');
  #--- OR ---
    $obj = Bio::Biblio::Proceeding-&gt;new();
    $obj-&gt;title ('JavaONE');</code></pre><h2>DESCRIPTION</h2>
<p>A storage object for a conference proceeding. See its place in the class hierarchy in http://www.ebi.ac.uk/~senger/openbqs/images/bibobjects_perl.gif</p> <h3>Attributes</h3>
<p>There are no specific attributes in this class (however, you can set and get all attributes defined in the parent classes).</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This class should be probably somewhere else in the class hierarchy because a proceeding is actrually a collection of resources. Perhaps this will be changed in the future.</p> <h2>SEE ALSO</h2>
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
