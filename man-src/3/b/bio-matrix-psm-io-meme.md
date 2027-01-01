---
title: "Bio::Matrix::PSM::IO::meme(3)"
name: "bio-matrix-psm-io-meme"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io-meme/"
description: "Bio::Matrix::PSM::IO::meme – PSM meme parser implementation"
---

<p>Bio::Matrix::PSM::IO::meme – PSM meme parser implementation</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Matrix::PSM::IO for detailed documentation on how to use PSM parsers</code></pre><h2>DESCRIPTION</h2>
<p>Parser for meme.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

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
 Usage   : my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'meme', 
                                                 -file=&gt;$file);
 Function: Associates a file with the appropriate parser
 Throws  : Throws if the file passed is in HTML format or 
           if the MEME header cannot be found.
 Example :
 Args    : hash
 Returns : &quot;Bio::Matrix::PSM::$format&quot;-&gt;new(@args);
</pre> <h3>_parse_coordinates</h3>
<pre> Title   : _parse_coordinates
 Usage   :
 Function:
 Throws  :
 Example : Internal stuff
 Returns :
 Args    :
</pre> <h3>header</h3>
<pre> Title   : header
 Usage   :  my %header=$psmIO-&gt;header;
 Function:  Returns the header for the MEME file
 Throws  :
 Example : Fetching all the sequences included in the MEME analysis, 
           being parsed
           my %header=$psmIO-&gt;header;
            foreach my $seqid (@{$header{instances}}) {
               my $seq=$db-&gt;get_Seq_by_acc($id);
               #Do something with the sequence
            }
            where $db might be Bio::DB:GenBank object, see
 Returns : Hash with three keys: instances, weights and lengths, which
           should be self-explenatory. Each value is an array
           reference. Each array element corresponds to the same
           element in the other two arrays. So $header{instances}-&gt;[$i]
           will refer to the same sequence in the motif file as
           $header{weights}-&gt;[$i] and $header{lengths}-&gt;[$i]
 Args    :  none
 Notes   :  OBSOLETE!
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $psm=$psmIO-&gt;next_psm();
 Function: Reads the next PSM from the input file, associated with this object
 Throws  : Throws if the format is inconsistent with the rules for MEME 3.0.4:
            no SUMMARY Section present or some keywords are missing/altered.
 Example :
 Returns : Bio::Matrix::PSM::Psm object
 Args    : none
</pre> <h3>_parseMatrix</h3>
<pre> Title   : _parseMatrix
 Usage   :
 Function: Parses the next site matrix information in the meme file
 Throws  :
 Example :  Internal stuff
 Returns :  hash as for constructing a SiteMatrix object (see SiteMatrixI)
 Args    :  string
</pre> <h3>_parse_logs</h3>
<pre> Title   : _parse_logs
 Usage   :
 Function: Parses the next site matrix log values in the meme file
 Throws  :
 Example :  Internal stuff
 Returns :  array of array refs
 Args    :  string
</pre> <h3>_parseInstance</h3>
<pre> Title   : _parseInstance
 Usage   :
 Function:  Parses the next sites instances from the meme file
 Throws  :
 Example :  Internal stuff
 Returns :  Bio::Matrix::PSM::InstanceSite object
 Args    :  none
</pre>
