---
title: "Bio::Ontology::OBOterm(3)"
name: "bio-ontology-oboterm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-oboterm/"
description: "Bio::Ontology::OBOterm – representation of OBO terms"
---

<p>Bio::Ontology::OBOterm – representation of OBO terms</p> <h2>SYNOPSIS</h2>
<pre><code>  $term = Bio::Ontology::OBOterm-&gt;new
    ( -identifier       =&gt; "GO:0005623",
      -name        =&gt; "Cell",
      -definition  =&gt; "The basic structural and functional unit ...",
      -is_obsolete =&gt; 0,
      -comment     =&gt; "" );
  $term-&gt;add_reference( @refs );
  $term-&gt;add_secondary_id( @ids );
  $term-&gt;add_synonym( @synonym );
  # etc.</code></pre><h2>DESCRIPTION</h2>
<p>This is data holder class for OBO terms. It is currently a dummy class since we anticipate that the OBO term will become more richer with more features being added to OBO flat-file format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Sohel Merchant</p>
<p>Email: s-merchant@northwestern.edu</p>
<p>Address:</p>

<pre>  Northwestern University
  Center for Genetic Medicine (CGM), dictyBase
  Suite 1206,
  676 St. Clair st
  Chicago IL 60611
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods.</p> <h3>new</h3>
<pre> Title   : new
 Usage   :   $term = Bio::Ontology::OBOterm-&gt;new
     ( -identifier       =&gt; &quot;GO:0005623&quot;,
      -name        =&gt; &quot;Cell&quot;,
      -definition  =&gt; &quot;The basic structural and functional unit ...&quot;,
      -is_obsolete =&gt; 0,
      -comment     =&gt; &quot;&quot; );
 Function: Creates a new Bio::Ontology::OBOterm.
 Returns : A new Bio::Ontology::OBOterm object.
 Args    : -identifier    =&gt; the id of this OBO term [GO:nnnnnnn]
                             integer of seven digits)
           -name          =&gt; the name of this OBO term [scalar]
           -definition    =&gt; the definition of this OBO term [scalar]
           -ontology      =&gt; the ontology for this term (a
                             Bio::Ontology::OntologyI compliant object)
           -version       =&gt; version information [scalar]
           -is_obsolete   =&gt; the obsoleteness of this OBO term [0 or 1]
           -comment       =&gt; a comment [scalar]
</pre>
