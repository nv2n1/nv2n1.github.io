---
title: "Bio::SeqFeature::Tools::IDHandler(3)"
name: "bio-seqfeature-tools-idhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-tools-idhandler/"
description: "Bio::SeqFeature::Tools::IDHandler – maps $seq_feature->primary_tag"
---

<p>Bio::SeqFeature::Tools::IDHandler – maps $seq_feature-&gt;primary_tag</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqIO;
  use Bio::SeqFeature::Tools::IDHandler;</code></pre><h2>DESCRIPTION</h2>
<p>Class to map $seq_feature-&gt;primary_tag</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Mungall</h2>
<p>Email: cjm@fruitfly.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $unflattener = Bio::SeqFeature::Tools::IDHandler-&gt;new();
 Function: constructor
 Example : 
 Returns : a new Bio::SeqFeature::Tools::IDHandler
 Args    : see below
</pre> <h3><b>set_ParentIDs_from_hierarchy()</b></h3>
<pre> Title   : set_ParentIDs_from_hierarchy()
 Usage   : $idhandler-&gt;set_ParentIDs_from_hierarchy($fholder)
 Function: populates tags Parent and ID via holder hierarchy
 Example :
 Returns : 
 Args    : Bio::featureHolderI (either a SeqFeature or a Seq)
</pre>
<p>This is mainly for GFF3 export</p>
<p>GFF3 uses the tags ID and Parent to represent the feature containment hierarchy; it does NOT use the feature holder tree</p>
<p>This method sets Parent (and ID for any parents not set) based on feature holder/containement hierarchy, ready for GFF3 output</p> <h3>create_hierarchy_from_ParentIDs</h3>
<pre> Title   : create_hierarchy_from_ParentIDs
 Usage   : $idhandler-&gt;set_ParentIDs_from_hierarchy($fholder)
 Function: inverse of set_ParentIDs_from_hierarchy
 Example :
 Returns : list of top SeqFeatures
 Args    :
</pre> <h3>generate_unique_persistent_id</h3>
<pre> Title   : generate_unique_persistent_id
 Usage   :
 Function: generates a unique and persistent identifier for this
 Example :
 Returns : value of primary_id (a scalar)
 Args    :
</pre>
<p>Will generate an ID, <b>and</b> set <b>primary_id()</b> (see above)</p>
<p>The ID is a string generated from</p>

<pre>  seq_id
  primary_tag
  start
  end
</pre>
<p>There are three underlying assumptions: that all the above accessors are set; that seq_id is a persistent and unique identifier for the sequence containing this feature; and that</p>

<pre>  (seq_id, primary_tag, start, end)
</pre>
<p>is a &quot;unique constraint&quot; over features</p>
<p>The ID is persistent, so long as none of these values change - if they do, it is considered a separate entity</p>
