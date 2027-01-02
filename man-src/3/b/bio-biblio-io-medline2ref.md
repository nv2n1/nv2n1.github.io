---
title: "Bio::Biblio::IO::medline2ref(3)"
name: "bio-biblio-io-medline2ref"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-io-medline2ref/"
description: "Bio::Biblio::IO::medline2ref – a converter of a raw hash to MEDLINE citations"
---

<p>Bio::Biblio::IO::medline2ref – a converter of a raw hash to MEDLINE citations</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code> # to be written</code></pre><h2>DESCRIPTION</h2>
<pre> # to be written
</pre> <h2>METHODS</h2> <h3>new</h3> <h3>convert</h3> <h2>INTERNAL METHODS</h2> <h3>_load_instance</h3> <h3>_new_instance</h3>
<p>Load a module (given as a real module name, e.g. 'Bio::Biblio::MedlineJournalArticle'), call <b>new()</b> method on it, and return the instance returned by the <b>new()</b> method</p> <h3>_convert_date</h3>
<p>See OpenBQS specification (http://www.ebi.ac.uk/~senger/openbqs/) how a date should be coded; TBD: this can be improved - checking is missing, timezones, <br/> converting to UTC... Also note that this routine does not convert 'medline_date' - it is stored in a separate attribute without ant conversion.</p> <h3>_convert_personal_name</h3>
<p>$person is a hash with persons attributes - we need to create and return a Bio::Biblio::Person object</p> <h3>_convert_journal_article</h3>
<p>Takes journal article related attributes from $article and convert them into $result and at the end call _convert_article (which is shared with book article)</p> <h3>_convert_book_article</h3>
<p>Takes book article related attributes from $article and convert them into $result and at the end call _convert_article (which is shared with journal article)</p> <h3>_convert_article</h3>
<p>Takes from $source article related attributes and convert them into $article (these attributes are the same both for journal and book articles</p> <h3>_convert_providers</h3>
<p>Takes a ref-array of providers - they can be persons or organisations, and returns an array of converted providers</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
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
