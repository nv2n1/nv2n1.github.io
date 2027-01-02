---
title: "Bio::Biblio::Ref(3)"
name: "bio-biblio-ref"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-ref/"
description: "Bio::Biblio::Ref – representation of a bibliographic reference"
---

<p>Bio::Biblio::Ref – representation of a bibliographic reference</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Bio::Biblio::Ref-&gt;new(-type  =&gt; 'Letter',
                                 -title =&gt; 'Onegin to Tatiana');
  #--- OR ---
    $obj = Bio::Biblio::Ref-&gt;new();
    $obj-&gt;type ('Letter');</code></pre><h2>DESCRIPTION</h2>
<p>A storage object for a general bibliographic reference (a citation). See its place in the class hierarchy in http://www.ebi.ac.uk/~senger/openbqs/images/bibobjects_perl.gif</p> <h3>Attributes</h3>
<p>The following attributes are specific to this class, and they are inherited by all citation types.</p>

<pre>  author_list_complete            values: 'Y'  (default) or 'N'
  authors                         type:   array ref of Bio::Biblio::Provider's
  cross_references                type:   array ref of Bio::Annotation::DBLink's
  cross_references_list_complete  values: 'Y' (default) or 'N'
  abstract
  abstract_language
  abstract_type
  codes                           type:   hash ref
  contributors                    type:   array ref of Bio::Biblio::Provider's
  date
  date_completed
  date_created
  date_revised
  format
  identifier
  keywords
  language
  last_modified_date
  publisher                       type:   Bio::Biblio::Provider
  repository_subset
  rights
  spatial_location
  subject_headings                type:   hash ref
  subject_headings_source
  temporal_period
  title
  toc
  toc_type
  type
</pre> <h2>METHODS</h2> <h3>add_cross_reference</h3>
<pre> Usage   : $self-&gt;add_cross_reference
               (Bio::Annotation::DBLink-&gt;new(-database   =&gt; 'EMBL',
                                             -primary_id =&gt; 'V00808');
 Function: adding a link to a database entry
 Returns : new value of 'cross_references'
 Args    : an object of type Bio::Annotation::DBLink
</pre> <h3>add_author</h3>
<pre> Usage   : $self-&gt;add_author (Bio::Biblio::Person-&gt;new(-lastname =&gt; 'Novak');
 Function: adding an author to a list of authors
 Returns : new value of 'authors' (a full list)
 Args    : an object of type Bio::Biblio::Provider
</pre> <h3>add_contributor</h3>
<pre> Usage   : $self-&gt;add_contributor (Bio::Biblio::Person-&gt;new(-lastname =&gt; 'Novak');
 Function: adding a contributor to a list of contributors
 Returns : new value of 'contributors' (a full list)
 Args    : an object of type Bio::Biblio::Provider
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
