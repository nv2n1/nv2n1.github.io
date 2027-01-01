---
title: "Bio::SeqIO::FTHelper(3)"
name: "bio-seqio-fthelper"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-fthelper/"
description: "Bio::SeqIO::FTHelper – Helper class for EMBL/Genbank feature tables"
---

<p>Bio::SeqIO::FTHelper – Helper class for EMBL/Genbank feature tables</p> <h2>SYNOPSIS</h2>
<pre><code>Used by Bio::SeqIO::EMBL,Bio::SeqIO::genbank, and Bio::SeqIO::swiss to help process the Feature Table</code></pre><h2>DESCRIPTION</h2>
<p>Represents one particular Feature with the following fields</p>

<pre>      key - the key of the feature
      loc - the location string of the feature
      &lt;other fields&gt; - other fields
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_generic_seqfeature</h3>
<pre> Title   : _generic_seqfeature
 Usage   : $fthelper-&gt;_generic_seqfeature($annseq, &quot;GenBank&quot;)
 Function: processes fthelper into a generic seqfeature
 Returns : TRUE on success and otherwise FALSE
 Args    : The Bio::Factory::LocationFactoryI object to use for parsing
           location strings. The ID (e.g., display_id) of the sequence on which
           this feature is located, optionally a string indicating the source
           (GenBank/EMBL/SwissProt)
</pre> <h3>from_SeqFeature</h3>
<pre> Title   : from_SeqFeature
 Usage   : @fthelperlist = Bio::SeqIO::FTHelper::from_SeqFeature($sf,
                                                     $context_annseq);
 Function: constructor of fthelpers from SeqFeatures
         :
         : The additional annseq argument is to allow the building of FTHelper
         : lines relevant to particular sequences (ie, when features are spread over
         : enteries, knowing how to build this)
 Returns : an array of FThelpers
 Args    : seq features
</pre> <h3>key</h3>
<pre> Title   : key
 Usage   : $obj-&gt;key($newval)
 Function:
 Example :
 Returns : value of key
 Args    : newvalue (optional)
</pre> <h3>loc</h3>
<pre> Title   : loc
 Usage   : $obj-&gt;loc($newval)
 Function:
 Example :
 Returns : value of loc
 Args    : newvalue (optional)
</pre> <h3>field</h3>
<pre> Title   : field
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>add_field</h3>
<pre> Title   : add_field
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre>
