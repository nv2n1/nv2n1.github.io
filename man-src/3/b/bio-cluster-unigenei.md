---
title: "Bio::Cluster::UniGeneI(3)"
name: "bio-cluster-unigenei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-cluster-unigenei/"
description: "Bio::Cluster::UniGeneI – abstract interface of UniGene object"
---

<p>Bio::Cluster::UniGeneI – abstract interface of UniGene object</p> <h2>SYNOPSIS</h2>
<pre><code>  #</code></pre><h2>DESCRIPTION</h2>
<p>This is the general interface for a UniGene cluster representation in Bioperl. You cannot use this module directly, use an implementation instead.</p>
<p>You can create UniGene cluster objects yourself by instantiating Bio::Cluster::UniGene. If you read UniGene clusters from a ClusterIO parser, you will get objects implementing this interface, most likely instances of said UniGene class.</p>
<p>Bio::Cluster::UniGeneI inherits from Bio::ClusterI, so you can use it wherever a cluster object is expected.</p> <h2>FEEDBACK</h2>
<pre>  #
</pre> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Andrew Macgregor</h2>
<p>Email andrew at cbbc.murdoch.edu.au</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a &quot;_&quot;.</p> <h3>unigene_id</h3>
<pre> Title   : unigene_id
 Usage   : unigene_id();
 Function: Returns the unigene_id associated with the object.
 Example : $id = $unigene-&gt;unigene_id or $unigene-&gt;unigene_id($id)
 Returns : A string
 Args    : None or an id
</pre> <h3>title</h3>
<pre> Title   : title
 Usage   : title();
 Function: Returns the title associated with the object.
 Example : $title = $unigene-&gt;title or $unigene-&gt;title($title)
 Returns : A string
 Args    : None or a title
</pre> <h3>gene</h3>
<pre> Title   : gene
 Usage   : gene();
 Function: Returns the gene associated with the object.
 Example : $gene = $unigene-&gt;gene or $unigene-&gt;gene($gene)
 Returns : A string
 Args    : None or a gene
</pre> <h3>cytoband</h3>
<pre> Title   : cytoband
 Usage   : cytoband();
 Function: Returns the cytoband associated with the object.
 Example : $cytoband = $unigene-&gt;cytoband or $unigene-&gt;cytoband($cytoband)
 Returns : A string
 Args    : None or a cytoband
</pre> <h3>mgi</h3>
<pre> Title   : mgi
 Usage   : mgi();
 Function: Returns the mgi associated with the object.
 Example : $mgi = $unigene-&gt;mgi or $unigene-&gt;mgi($mgi)
 Returns : A string
 Args    : None or a mgi
</pre> <h3>locuslink</h3>
<pre> Title   : locuslink
 Usage   : locuslink();
 Function: Returns or stores a reference to an array containing locuslink data.
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>homol</h3>
<pre> Title   : homol
 Usage   : homol();
 Function: Returns the homol entry associated with the object.
 Example : $homol = $unigene-&gt;homol or $unigene-&gt;homol($homol)
 Returns : A string
 Args    : None or a homol entry
</pre> <h3>restr_expr</h3>
<pre> Title   : restr_expr
 Usage   : restr_expr();
 Function: Returns the restr_expr entry associated with the object.
 Example : $restr_expr = $unigene-&gt;restr_expr or $unigene-&gt;restr_expr($restr_expr)
 Returns : A string
 Args    : None or a restr_expr entry
</pre> <h3>gnm_terminus</h3>
<pre> Title   : gnm_terminus
 Usage   : gnm_terminus();
 Function: Returns the gnm_terminus associated with the object.
 Example : $gnm_terminus = $unigene-&gt;gnm_terminus or $unigene-&gt;gnm_terminus($gnm_terminus)
 Returns : A string
 Args    : None or a gnm_terminus
</pre> <h3>scount</h3>
<pre> Title   : scount
 Usage   : scount();
 Function: Returns the scount associated with the object.
 Example : $scount = $unigene-&gt;scount or $unigene-&gt;scount($scount)
 Returns : A string
 Args    : None or a scount
</pre> <h3>express</h3>
<pre> Title   : express
 Usage   : express();
 Function: Returns or stores a reference to an array containing tissue expression data.
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>chromosome</h3>
<pre> Title   : chromosome
 Usage   : chromosome();
 Function: Returns or stores a reference to an array containing chromosome lines
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>sts</h3>
<pre> Title   : sts
 Usage   : sts();
 Function: Returns or stores a reference to an array containing sts lines
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>txmap</h3>
<pre> Title   : txmap
 Usage   : txmap();
 Function: Returns or stores a reference to an array containing txmap lines
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>protsim</h3>
<pre> Title   : protsim
 Usage   : protsim();
 Function: Returns or stores a reference to an array containing protsim lines
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>sequence</h3>
<pre> Title   : sequence
 Usage   : sequence();
 Function: Returns or stores a reference to an array containing sequence data
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>species</h3>
<pre> Title   : species
 Usage   : $obj-&gt;species($newval)
 Function: Get the species object for this Unigene cluster.
 Example :
 Returns : value of species (a L&lt;Bio::Species&gt; object)
 Args    :
</pre> <h2>Methods inherited from Bio::ClusterI</h2> <h3>display_id</h3>
<pre> Title   : display_id
 Usage   :
 Function: Get/set the display name or identifier for the cluster
 Returns : a string
 Args    : optional, on set the display ID ( a string)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : Bio::ClusterI-&gt;description(&quot;POLYUBIQUITIN&quot;)
 Function: get/set for the consensus description of the cluster
 Returns : the description string
 Args    : Optional the description string
</pre> <h3>size</h3>
<pre> Title   : size
 Usage   : Bio::ClusterI-&gt;size();
 Function: get/set for the size of the family,
           calculated from the number of members
 Returns : the size of the family
 Args    :
</pre> <h3>cluster_score</h3>
<pre> Title   : cluster_score
 Usage   : $cluster -&gt;cluster_score(100);
 Function: get/set for cluster_score which
           represent the score in which the clustering
           algorithm assigns to this cluster.
 Returns : a number
</pre> <h3>get_members</h3>
<pre> Title   : get_members
 Usage   : Bio::ClusterI-&gt;get_members(($seq1, $seq2));
 Function: retrieve the members of the family by some criteria, for
           example :
           $cluster-&gt;get_members(-species =&gt; 'homo sapiens');
           Will return all members if no criteria are provided.
 Returns : the array of members
 Args    :
</pre>
