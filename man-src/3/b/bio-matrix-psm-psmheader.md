---
title: "Bio::Matrix::PSM::PsmHeader(3)"
name: "bio-matrix-psm-psmheader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-psmheader/"
description: "Bio::Matrix::PSM::PsmHeader – PSM mast parser implementation"
---

<p>Bio::Matrix::PSM::PsmHeader – PSM mast parser implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  # See Bio::Matrix::PSM::IO for detailed documentation on how to use
  # PSM parsers</code></pre><h2>DESCRIPTION</h2>
<p>Parser for mast. This driver unlike meme or transfac for example is dedicated more to PSM sequence matches</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Stefan Kirov</h2>
<p>Email skirov@utk.edu</p> <h2>APPENDIX</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $header= Bio::Matrix::PSM::PsmHeader-&gt;new(-seq=&gt;\%seq, 
                                                       -mid=&gt;\%mid, 
                                                       -width=&gt;\%width,
                                                       -instances=&gt;\%instances,
                                                       -header=&gt;\@header,
                                                       -type=&gt;'mast');
 Function: Creates a new Bio::Matrix::PSM::PsmHeader object
 Throws  :
 Example :
 Returns :  Bio::Matrix::PSM::PsmHeader object
 Args    :  hash
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : my %seq= $header-&gt;seq();
 Function: Returns the sequence data as a hash, indexed by a sequence ID (motif id or accession number)
           In case the input data is a motif it would return the consenus seq for each of them (mast).
 Throws  :
 Example :
 Returns :   hash
 Args    :
</pre> <h3>hid</h3>
<pre> Title   : hid
 Usage   : my @hid= $header-&gt;hid();
 Function: Returns array with the motif ids
 Throws  :
 Example :
 Returns :   array
 Args    :
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my %length= $header-&gt;length();
 Function: Returns the length of the input sequence or motifs as a hash, indexed
           by a sequence ID (motif id or accession number)
 Throws  :
 Example :
 Returns :  hash
 Args    :
</pre> <h3>instances</h3>
<pre> Title   : instances
 Usage   : my %instances= $header-&gt;instances();
 Function: Returns the info about the input data, contained in the header
 Throws  :
 Example :
 Returns : hash
 Args    :
</pre> <h3>weight</h3>
<pre> Title   : weight
 Usage   : my %weights= $header-&gt;weight();
 Function: Returns the weights of the input sequence as a hash, indexed
           by a sequence ID
 Throws  :
 Example :
 Returns :  hash
 Args    :
</pre> <h3>unstuctured</h3>
<pre> Title   : unstuctured
 Usage   : my @unstructured= $header-&gt;unstuctured();
 Function: Returns the unstructured data in the header as an array, one line per
           array element, all control symbols are removed with \W
 Throws  :
 Example :
 Returns :  array
 Args    :
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : my $version= $header-&gt;version;
 Function: Returns the version of the file being parsed if such exists
 Throws  :
 Example :
 Returns :  string
 Args    :
</pre> <h3>release</h3>
<pre> Title   : release
 Usage   : my $release= $header-&gt;release;
 Function: Returns the release of the file being parsed if such exists
 Throws  :
 Example :
 Returns :  string
 Args    :
</pre> <h3>_check</h3>
<pre> Title   : _check
 Usage   : if ($self-&gt;_check('weights') { #do something} else {return 0;}
 Function: Checks if the method called is aplicable to the file format
 Throws  :
 Example :
 Returns :  boolean
 Args    :  string
</pre>
