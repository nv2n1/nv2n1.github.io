---
title: "Bio::Tools::HMMER::Set(3)"
name: "bio-tools-hmmer-set"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-hmmer-set/"
description: "Bio::Tools::HMMER::Set – Set of identical domains from HMMER matches"
---

<p>Bio::Tools::HMMER::Set – Set of identical domains from HMMER matches</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Set object probably from the results object
    print "Bits score over set ",$set-&gt;bits," evalue ",$set-&gt;evalue,"\n";
    foreach $domain ( $set-&gt;each_Domain ) {
        print "Domain start ",$domain-&gt;start," end ",$domain-&gt;end,"\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Represents a set of HMMER domains hitting one sequence. HMMER reports two different scores, a per sequence total score (and evalue) and a per domain score and evalue. This object represents a collection of the same domain with the sequence bits score and evalue. (these attributes are also on the per domain scores, which you can get there).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution.Bug reports can be submitted via the web:</p>

<pre> https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney-at-ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_Domain</h3>
<pre> Title   : add_Domain
 Usage   : $set-&gt;add_Domain($domain)
 Function: adds the domain to the list
 Returns : nothing
 Args    : A Bio::Tools::HMMER::Domain object
</pre> <h3>each_Domain</h3>
<pre> Title   : each_Domain
 Usage   : foreach $domain ( $set-&gt;each_Domain() )
 Function: returns an array of domain objects in this set
 Returns : array
 Args    : none
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $obj-&gt;name($newval)
 Function:
 Example :
 Returns : value of name
 Args    : newvalue (optional)
</pre> <h3>desc</h3>
<pre> Title   : desc
 Usage   : $obj-&gt;desc($newval)
 Function:
 Example :
 Returns : value of desc
 Args    : newvalue (optional)
</pre> <h3>accession</h3>
<pre> Title   : accession
 Usage   : $obj-&gt;accession($newval)
 Function:
 Example :
 Returns : value of accession
 Args    : newvalue (optional)
</pre> <h3>bits</h3>
<pre> Title   : bits
 Usage   : $obj-&gt;bits($newval)
 Function:
 Example :
 Returns : value of bits
 Args    : newvalue (optional)
</pre> <h3>evalue</h3>
<pre> Title   : evalue
 Usage   : $obj-&gt;evalue($newval)
 Function:
 Example :
 Returns : value of evalue
 Args    : newvalue (optional)
</pre>
