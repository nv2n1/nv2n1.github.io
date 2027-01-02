---
title: "Bio::Biblio::IO::medlinexml(3)"
name: "bio-biblio-io-medlinexml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-io-medlinexml/"
description: "Bio::Biblio::IO::medlinexml – a converter of XML files with MEDLINE citations"
---

<p>Bio::Biblio::IO::medlinexml – a converter of XML files with MEDLINE citations</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Do not use this object directly, it is recommended to access it and use it through the Bio::Biblio::IO module:</p><pre><code>  use Bio::Biblio::IO;
  my $io = Bio::Biblio::IO-&gt;new(-format =&gt; 'medlinexml');</code></pre><h2>DESCRIPTION</h2>
<p>This object reads bibliographic citations in XML/MEDLINE format and converts them into <i>Bio::Biblio::RefI</i> objects. It is an implementation of methods defined in <i>Bio::Biblio::IO</i>.</p>
<p>The main documentation details are to be found in Bio::Biblio::IO.</p> <h2>METHODS</h2> <h3>next_bibref</h3> <h2>FUNCTIONS</h2> <h3>handle_doc_start</h3> <h3>handle_doc_end</h3> <h3>handle_char</h3> <h3>handle_start</h3> <h3>handle_end</h3> <h2>INTERNAL METHODS</h2> <h3>_initialize</h3> <h3>_parse</h3> <h3>_process_citation</h3>
<p>What to do when we have the whole $citation ready</p> <h3>_add_element</h3>
<p>Add $element into an array named $key to the top object at @ObjectStack; if $element is empty, take it from @PCDataStack</p> <h3>_data2obj</h3>
<p>Remove top of @PCDataStack and put it into top object at @ObjectStack under name $key</p> <h3>_obj2obj</h3>
<p>Remove top of @ObjectStack and put it into now-top at @ObjectStack under name $key</p> <h3>_eq_hash_elem</h3>
<p>Check if a $key exists in a ref-hash $rh and if it is equal to $value</p> <h3>_debug_object_stack</h3>
<p>--- only for debugging</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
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
