---
title: "Bio::Cluster::SequenceFamily(3)"
name: "bio-cluster-sequencefamily"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-cluster-sequencefamily/"
description: "Bio::Cluster::SequenceFamily – Sequence Family object"
---

<p>Bio::Cluster::SequenceFamily – Sequence Family object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqIO;
  use Bio::Cluster::SequenceFamily;
  use File::Spec;
  my $file =  File::Spec-&gt;catfile('t','data','swiss.dat');
  my $seqio= Bio::SeqIO-&gt;new(-format =&gt; 'swiss',
                            -file =&gt; $file);
  my @mem;
  while(my $seq = $seqio-&gt;next_seq){
    push @mem, $seq;
  }
  #create the family
  my $family = Bio::Cluster::SequenceFamily-&gt;new(
          -family_id=&gt;"Family_1",
          -description=&gt;"Family Description Here",
          -annotation_score=&gt;"100",
          -members=&gt;\@mem);
  #access the family
  foreach my $mem ($family-&gt;get_members){
    print $mem-&gt;display_id."\t".$mem-&gt;desc."\n";
  }
  #select members if members have a Bio::Species Object
  my @mem = $family-&gt;get_members(-binomial=&gt;"Homo sapiens");
  @mem = $family-&gt;get_members(-ncbi_taxid =&gt; 9606);
  @mem = $family-&gt;get_members(-common_name=&gt;"Human");
  @mem = $family-&gt;get_members(-species=&gt;"sapiens");
  @mem = $family-&gt;get_members(-genus=&gt;"Homo");</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple Family object that may hold any group of object. For more specific families, one should derive from FamilyI.</p> <h2>FEEDBACK</h2>
<p>Email bioperl-l@bioperl.org for support and feedback.</p> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Shawn Hoon</h2>
<p>Email shawnh@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a &quot;_&quot;.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $family = Bio::Cluster::SequenceFamily-&gt;new(
                             -family_id=&gt;&quot;Family_1&quot;,
                             -description=&gt;&quot;Family Description Here&quot;,
                             -annotation_score=&gt;&quot;100&quot;,
                             -members=&gt;\@mem);
 Function: Constructor for SequenceFamily object
 Returns : Bio::Cluster::SequenceFamily object
</pre>
<p>See Bio::Cluster::SequenceFamily.</p> <h3>version</h3>
<pre> Title   : version
 Usage   : $family-&gt;version(&quot;1.0&quot;);
 Function: get/set for version
 Returns : a string version of the family generated.
</pre> <h3>annotation_score</h3>
<pre> Title   : annotation_score
 Usage   : $family-&gt;annotation_score(100);
 Function: get/set for annotation_score which
           represent the confidence in which the
           consensus description has been assigned
           to the family.
 Returns : Bio::SimpleAlign
</pre>
<p>See Bio::SimpleAlign</p> <h3>alignment</h3>
<pre> Title   : alignment
 Usage   : $family-&gt;alignment($align);
 Function: get/set for an alignment object representing
           the multiple alignment of the members of the family.
 Returns : Bio::SimpleAlign
</pre>
<p>See Bio::SimpleAlign</p> <h3>tree</h3>
<pre> Title   : tree
 Usage   : $family-&gt;tree($tree);
 Function: get/set for an tree object representing
           the phylogenetic tree of the family.
 Returns : Bio::Tree
</pre>
<p>See Bio::Tree</p> <h2>Bio::Cluster::FamilyI methods</h2> <h3>family_score</h3>
<pre> Title   : family_score
 Usage   : Bio::Cluster::FamilyI-&gt;family_score(95);
 Function: get/set for the score of algorithm used to generate
           the family if present
           This is aliased to cluster_score().
 Returns : the score
 Args    : the score
</pre> <h3>family_id</h3>
<pre> Title   : family_id
 Usage   : $family-&gt;family_id(&quot;Family_1&quot;);
 Function: get/set for family id
           This is aliased to display_id().
 Returns : a string specifying identifier of the family
</pre> <h2>Bio::ClusterI methods</h2> <h3>display_id</h3>
<pre> Title   : display_id
 Usage   :
 Function: Get/set the display name or identifier for the cluster
 Returns : a string
 Args    : optional, on set the display ID ( a string)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $fam-&gt;description(&quot;POLYUBIQUITIN&quot;)
 Function: get/set for the consensus description of the cluster
 Returns : the description string
 Args    : Optional the description string
</pre> <h3>get_members</h3>
<pre> Title   : get_members
 Usage   : Valid criteria:
           -common_name
           -binomial
           -ncbi_taxid
           -organelle
           -genus
           $family-&gt;get_members(-common_name =&gt;&quot;human&quot;);
           $family-&gt;get_members(-species     =&gt;&quot;homo sapiens&quot;);
           $family-&gt;get_members(-ncbi_taxid  =&gt; 9606);
           For now, multiple critieria are ORed.
           Will return all members if no criteria are provided.
 Function: get members using methods from L&lt;Bio::Species&gt;
           the phylogenetic tree of the family.
 Returns : an array of objects that are member of this family.
</pre> <h3>size</h3>
<pre> Title   : size
 Usage   : $fam-&gt;size();
 Function: get/set for the size of the family,
           calculated from the number of members
 Returns : the size of the family
 Args    :
</pre> <h3>cluster_score</h3>
<pre> Title   : cluster_score
 Usage   : $fam-&gt;cluster_score(100);
 Function: get/set for cluster_score which
           represent the score in which the clustering
           algorithm assigns to this cluster.
 Returns : a number
</pre> <h2>Implementation specific methods</h2>
<pre>  These are mostly for adding/removing/changing.
</pre> <h3>add_members</h3>
<pre> Title   : add_members
 Usage   : $fam-&gt;add_member([$seq1,$seq1]);
 Function: add members to a family
 Returns :
 Args    : the member(s) to add, as an array or arrayref
</pre> <h3>remove_members</h3>
<pre> Title   : remove_members
 Usage   : $fam-&gt;remove_members();
 Function: remove all members from a family
 Returns : the previous array of members
 Args    : none
</pre> <h3>members</h3>
<pre> Title   : members
 Usage   : $members = $fam-&gt;members([$seq1,$seq1]);
 Function: Deprecated. Use add_members() or get_members() instead
</pre>
