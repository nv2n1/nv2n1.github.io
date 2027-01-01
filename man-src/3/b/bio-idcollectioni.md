---
title: "Bio::IdCollectionI(3)"
name: "bio-idcollectioni"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-idcollectioni/"
description: "Bio::IdCollectionI – interface for objects with multiple identifiers"
---

<p>Bio::IdCollectionI – interface for objects with multiple identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    # to test this is an identifiable collection object
    $obj-&gt;isa("Bio::IdCollectionI") ||
      $obj-&gt;throw("$obj does not implement the Bio::IdCollectionI interface");
    # accessors
    @authorities = $obj-&gt;id_authorities();
    @ids         = $obj-&gt;ids();
    $id          = $obj-&gt;ids($authority);</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes methods expected on objects that have multiple identifiers, each of which is controlled by a different authority.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email lstein@cshl.org</p> <h2>Implementation Specific Functions</h2>
<p>These functions are the ones that a specific implementation must define.</p> <h3>id_authorities</h3>
<pre> Title   : id_authorities
 Usage   : @array    = $obj-&gt;id_authorities()
 Function: Return the authorities which have names for this object.
           The authorities can then be used to select ids.
 Returns : An array
 Status  : Virtual
</pre> <h3>ids</h3>
<pre> Title   : ids
 Usage   : @ids    = $obj-&gt;ids([$authority1,$authority2...])
 Function: return a list of Bio::IdentifiableI objects, optionally
           filtered by the list of authorities.
 Returns : A list of Bio::IdentifiableI objects.
 Status  : Virtual
</pre>
