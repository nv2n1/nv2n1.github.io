---
title: "Bio::SeqFeature::Gene::ExonI(3)"
name: "bio-seqfeature-gene-exoni"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-exoni/"
description: "Bio::SeqFeature::Gene::ExonI – Interface for a feature representing an exon"
---

<p>Bio::SeqFeature::Gene::ExonI – Interface for a feature representing an exon</p> <h2>SYNOPSIS</h2>
<pre><code>See documentation of methods.</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing an exon. An exon in this definition is transcribed and at least for one particular transcript not spliced out of the pre-mRNA. However, it does not necessarily code for amino acid.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp@gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>is_coding</h3>
<pre> Title   : is_coding
 Usage   : if($exon-&gt;is_coding()) {
                   # do something
           }
 Function: Whether or not the exon codes for amino acid.
 Returns : TRUE if the object represents a feature translated into protein,
           and FALSE otherwise.
 Args    :
</pre> <h3>cds</h3>
<pre> Title   : cds()
 Usage   : $cds = $exon-&gt;cds();
 Function: Get the coding sequence of the exon as a sequence object.
           The returned sequence object must be in frame 0, i.e., the first
           base starts a codon.
           An implementation may return undef, indicating that a coding
           sequence does not exist, e.g. for a UTR (untranslated region).
 Returns : A L&lt;Bio::PrimarySeqI&gt; implementing object.
 Args    :
</pre>
