---
title: "Bio::Matrix::PSM::IO::mast(3)"
name: "bio-matrix-psm-io-mast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io-mast/"
description: "Bio::Matrix::PSM::IO::mast – PSM mast parser implementation"
---

<p>Bio::Matrix::PSM::IO::mast – PSM mast parser implementation</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Matrix::PSM::IO for detailed documentation on how to use PSM parsers</code></pre><h2>DESCRIPTION</h2>
<p>Parser for mast. This driver unlike meme or transfac for example is dedicated more to PSM sequence matches, than to PSM themselves.</p> <h2>TO DO</h2>
<p>Section III should be parsed too, otherwise no real sequence is available, so we supply 'NNNNN....' as a seq which is not right.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email skirov@utk.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'mast', 
                                                                               -file=&gt;$file);
 Function: Associates a file with the appropriate parser
 Throws  : Throws if the file passed is in HTML format or if 
           some criteria for the file
           format are not met.
 Example :
 Returns : psm object, associated with a file with matrix file
 Args    : hash
 return  : &quot;Bio::Matrix::PSM::$format&quot;-&gt;new(@args);
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $psm=$psmIO-&gt;next_psm();
 Function: Reads the next PSM from the input file, associated with this object
 Throws  : Throws if there ara format violations in the input file (checking is not
            very strict with all drivers).
 Example :
 Returns : Bio::Matrix::PSM::Psm object
 Args    : none
</pre> <h3>write_psm</h3>
<pre> Title   : write_psm
 Usage   : #Get SiteMatrix object somehow (see Bio::Matrix::PSM::SiteMatrix)
            my $matrix=$psmin-&gt;next_matrix;
            #Create the stream
            my $psmio=new(-file=&gt;&quot;&gt;psms.mast&quot;,-format=&gt;'mast');
            $psmio-&gt;write_psm($matrix);
            #Will warn if only PFM data is contained in $matrix, recalculate the PWM
            #based on normal distribution (A=&gt;0.25, C=&gt;0.25, etc)
 Function: writes pwm in mast format
 Throws  :
 Example : 
 Args    : SiteMatrix object
 Returns :
</pre>
