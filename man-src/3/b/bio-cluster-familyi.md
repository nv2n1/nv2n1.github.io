---
title: "Bio::Cluster::FamilyI(3)"
name: "bio-cluster-familyi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-cluster-familyi/"
description: "Bio::Cluster::FamilyI – Family Interface"
---

<p>Bio::Cluster::FamilyI – Family Interface</p> <h2>SYNOPSIS</h2>
<pre><code>    # see the implementations of this interface for details
    my $cluster= $cluster-&gt;new(-description=&gt;"POLYUBIQUITIN",
                               -members    =&gt;[$seq1,$seq2]);
    my @members = $cluster-&gt;get_members();
    my @sub_members = $cluster-&gt;get_members(-species=&gt;"homo sapiens");</code></pre><h2>DESCRIPTION</h2>
<p>This interface if for a Family object representing a family of biological objects. A generic implementation for this may be found a Bio::Cluster::Family.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Shawn Hoon</h2>
<p>Email shawnh@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre>  We don't mandate but encourage implementors to support at least the
  following named parameters upon object initialization.
 Arguments          Description
 ---------          -----------
 -family_id         the name of the family
 -description       the consensus description of the family
 -annotation_score  the confidence by which the consensus description is
                    representative of the family
 -members           the members belonging to the family
 -alignment         the multiple alignment of the members
</pre> <h3>family_id</h3>
<pre> Title   : family_id
 Usage   : Bio::Cluster::FamilyI-&gt;family_id(&quot;znfp&quot;);
 Function: get/set for the family id
 Returns : the family id
 Args    : the family id
</pre> <h3>family_score</h3>
<pre> Title   : family_score
 Usage   : Bio::Cluster::FamilyI-&gt;family_score(95);
 Function: get/set for the score of algorithm used to generate
           the family if present
 Returns : the score
 Args    : the score
</pre> <h2>Methods inherited from Bio::ClusterI</h2> <h3>display_id</h3>
<pre> Title   : display_id
 Usage   :
 Function: Get the display name or identifier for the cluster
 Returns : a string
 Args    :
</pre> <h3>get_members</h3>
<pre> Title   : get_members
 Usage   : Bio::Cluster::FamilyI-&gt;get_members();
 Function: get the members of the family
 Returns : the array of members
 Args    : the array of members
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : Bio::Cluster::FamilyI-&gt;description(&quot;Zinc Finger Protein&quot;);
 Function: get/set for the description of the family
 Returns : the description
 Args    : the description
</pre> <h3>size</h3>
<pre> Title   : size
 Usage   : Bio::Cluster::FamilyI-&gt;size();
 Function: get/set for the description of the family
 Returns : size
 Args    :
</pre> <h3>cluster_score</h3>
<pre> Title   : cluster_score
 Usage   : $cluster -&gt;cluster_score(100);
 Function: get/set for cluster_score which
           represent the score in which the clustering
           algorithm assigns to this cluster.
 Returns : a number
</pre>
