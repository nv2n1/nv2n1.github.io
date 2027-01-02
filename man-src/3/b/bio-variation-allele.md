---
title: "Bio::Variation::Allele(3)"
name: "bio-variation-allele"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-allele/"
description: "Bio::Variation::Allele – Sequence object with allele-specific attributes"
---

<p>Bio::Variation::Allele – Sequence object with allele-specific attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  $allele1 = Bio::Variation::Allele-&gt;new ( -seq =&gt; 'A',
                                           -id  =&gt; 'AC00001.1',
                                           -alphabet =&gt; 'dna',
                                           -is_reference =&gt; 1
                                         );</code></pre><h2>DESCRIPTION</h2>
<p>List of alleles describe known sequence alternatives in a variable region. Alleles are contained in Bio::Variation::VariantI complying objects. See Bio::Variation::VariantI for details.</p>
<p>Bio::Varation::Alleles are PrimarySeqI complying objects which can contain database cross references as specified in Bio::DBLinkContainerI interface, too.</p>
<p>A lot of the complexity with dealing with Allele objects are caused by null alleles; Allele objects that have zero length sequence string.</p>
<p>In addition describing the allele by its sequence , it possible to give describe repeat structure within the sequence. This done using methods repeat_unit (e.g. 'ca') and repeat_count (e.g. 7).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>is_reference</h3>
<pre> Title   : is_reference
 Usage   : $obj-&gt;is_reference()
 Function: sets and returns boolean values. 
           Unset values return false.
 Example : $obj-&gt;is_reference()
 Returns : boolean
 Args    : optional true of false value
</pre> <h3>add_DBLink</h3>
<pre> Title   : add_DBLink
 Usage   : $self-&gt;add_DBLink($ref)
 Function: adds a link object
 Example :
 Returns : 
 Args    :
</pre> <h3>each_DBLink</h3>
<pre> Title   : each_DBLink
 Usage   : foreach $ref ( $self-&gt;each_DBlink() )
 Function: gets an array of DBlink of objects
 Example :
 Returns : 
 Args    :
</pre> <h3>repeat_unit</h3>
<pre> Title   : repeat_unit
 Usage   : $obj-&gt;repeat_unit('ca');
 Function: 
            Sets and returns the sequence of the repeat_unit the
            allele is composed of.
 Example : 
 Returns : string
 Args    : string
</pre> <h3>repeat_count</h3>
<pre> Title   : repeat_count
 Usage   : $obj-&gt;repeat_count();
 Function: 
            Sets and returns the number of repeat units in the allele.
 Example : 
 Returns : string
 Args    : string
</pre> <h3>count</h3>
<pre> Title   : count
 Usage   : $obj-&gt;count();
 Function: 
            Sets and returns the number of times this allele was observed.
 Example : 
 Returns : string
 Args    : string
</pre> <h3>frequency</h3>
<pre> Title   : frequency
 Usage   : $obj-&gt;frequency();
 Function: 
            Sets and returns the frequency of the allele in the observed
            population.
 Example : 
 Returns : string
 Args    : string
</pre>
