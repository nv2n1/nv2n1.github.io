---
title: "Bio::Tools::HMMER::Domain(3)"
name: "bio-tools-hmmer-domain"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-hmmer-domain/"
description: "Bio::Tools::HMMER::Domain – One particular domain hit from HMMER"
---

<p>Bio::Tools::HMMER::Domain – One particular domain hit from HMMER</p> <h2>SYNOPSIS</h2>
<pre><code>Read the Bio::Tools::HMMER::Results docs</code></pre><h2>DESCRIPTION</h2>
<p>A particular domain score. We reuse the Homol SeqFeature system here, so this inherits off Homol SeqFeature. As this code originally came from a separate project, there are some backward compatibility stuff provided to keep this working with old code.</p>
<p>Don't forget this inherits off Bio::SeqFeature, so all your usual nice start/end/score stuff is ready for use.</p> <h2>CONTACT</h2>
<p>Ewan Birney, birney@ebi.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_alignment_line</h3>
<pre> Title   : add_alignment_line
 Usage   : $domain-&gt;add_alignment_line($line_from_hmmer_output);
 Function: add an alignment line to this Domain object
 Returns : Nothing
 Args    : scalar
 Adds an alignment line, mainly for storing the HMMER alignments
as flat text which can be reguritated. You're right. This is *not
nice* and not the right way to do it.  C'est la vie.
</pre> <h3>each_alignment_line</h3>
<pre> Title   : each_alignment_line
 Usage   : foreach $line ( $domain-&gt;each_alignment_line )
 Function: reguritates the alignment lines as they were fed in.
           only useful realistically for printing.
 Example :
 Returns :
 Args    : None
</pre> <h3>get_nse</h3>
<pre> Title   : get_nse
 Usage   : $domain-&gt;get_nse()
 Function: Provides a seqname/start-end format, useful
           for unique keys. nse stands for name-start-end
           It is used a lot in Pfam
 Example :
 Returns : A string
 Args    : Optional separator 1 and separator 2 (default / and -)
</pre> <h3>hmmacc</h3>
<pre> Title   : hmmacc
 Usage   : $domain-&gt;hmmacc($newacc)
 Function: set get for HMM accession number. This is placed in the homol
           feature of the HMM
 Example :
 Returns :
 Args    :
</pre> <h3>hmmname</h3>
<pre> Title   : hmmname
 Usage   : $domain-&gt;hmmname($newname)
 Function: set get for HMM accession number. This is placed in the homol
           feature of the HMM
 Example :
 Returns :
 Args    :
</pre> <h3>bits</h3>
<pre> Title   : bits
 Usage   :
 Function: backward compatibility. Same as score
 Example :
 Returns :
 Args    :
</pre> <h3>evalue</h3>
<pre> Title   : evalue
 Usage   :
 Function: $domain-&gt;evalue($value);
 Example :
 Returns :
 Args    :
</pre> <h3>seqbits</h3>
<pre> Title   : seqbits
 Usage   :
 Function: $domain-&gt;seqbits($value);
 Example :
 Returns :
 Args    :
</pre> <h3>seq_range</h3>
<pre> Title   : seq_range
 Usage   :
 Function: Throws an exception to catch scripts which need to upgrade
 Example :
 Returns :
 Args    :
</pre> <h3>hmm_range</h3>
<pre> Title   : hmm_range
 Usage   :
 Function: Throws an exception to catch scripts which need to upgrade
 Example :
 Returns :
 Args    :
</pre>
