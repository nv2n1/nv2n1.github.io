---
title: "Bio::Matrix::PSM::PsmI(3)"
name: "bio-matrix-psm-psmi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-psmi/"
description: "Bio::Matrix::PSM::PsmI – abstract interface to handler of site matricies"
---

<p>Bio::Matrix::PSM::PsmI – abstract interface to handler of site matricies</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::PSM::IO;
  # To get a Psm object from a file use the Psm parser:
  my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'meme', -file=&gt;$file);
  # Now go through all entities in the file with next_psm, which
  # returns a Psm object see Bio::Matrix::PSM::IO for detailed
  # documentation (matrix predictions or matrix sequence matches or
  # both):
  while (my $psm=$psmIO-&gt;next_psm) {
   my %psm_header=$psm-&gt;header;
   my $ic=$psm_header{IC};
   my $sites=$psm_header{sites};
   my $width=$psm_header{width};
   my $score=$psm_header{e_val};
   my $IUPAC=$psm-&gt;IUPAC;
   my $instances=$psm-&gt;instances;
   foreach my $instance (@{$instances}) {
     my $id=$instance-&gt;primary_id;
     #Do something with the id
    }
   }
  # or create from memmory:
  my $psm= Bio::Matrix::PSM::Psm-&gt;new( -pA=&gt;\@pA,-pC=&gt;\@pC,-pG=&gt;\@pG,-pT=&gt;\@pT,
                                      -id=&gt;$id,
                                      -instances=&gt;$instances, -e_val=&gt;$e_val,
                                      -IC=&gt;$ic, -width=&gt;$width, -sites=&gt;$sites)
  # where pA through pG are the respective frequencies of the matrix (see also
  # Bio::Matrix::PSM::SiteMatrix), and everything else is self-explenatory, 
  # except for
  #-instances (reference to an array of Bio::Matrix::PSM::InstanceSite objects)
  # which is documented below.</code></pre><h2>DESCRIPTION</h2>
<p>Supposed to handle a combination of site matrices and/or their corresponding sequence matches (instances). This object inherits from Bio::Matrix::PSM::SiteMatrix, so you can use the respective methods. It may hold also an array of Bio::Matrix::PSM::InstanceSite object, but you will have to retrieve these through Bio::Matrix::PSM::Psm-&gt;instances method (see below). To some extent this is an expanded SiteMatrix object, holding data from analysis that also deal with sequence matches of a particular matrix.</p> <h3>DESIGN ISSUES</h3>
<p>This design is a bit of a compromise, so it might be a temporary solution I am mixing PSM with PSM sequence matches Though they are very closely related, I am not satisfied by the way this is implemented here. Heikki suggested different objects when one has something like meme But does this mean we have to write a different objects for mast, meme, transfac, theiresias, etc.? To me the best way is to return SiteMatrix object + arrray of InstanceSite objects and then mast will return undef for SiteMatrix and transfac will return undef for InstanceSite. Probably I cannot see some other design issues that might arise from such approach, but it seems more straightforward. Hilmar does not like this because it is an exception from the general BioPerl rules Should I leave this as an option? Also the header rightfully belongs the driver object, and could be retrieved as hashes. I do not think it can be done any other way, unless we want to create even one more object with very unclear content.</p> <h2>SEE ALSO</h2>
<p>Bio::Matrix::PSM::SiteMatrix, Bio::Matrix::PSM::IO::meme, Bio::Matrix::PSM::IO::transfac, Bio::Matrix::PSM::InstanceSite</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email skirov@utk.edu</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $psm= Bio::Matrix::PSM::Psm-&gt;new( -pA=&gt;\@pA,-pC=&gt;\@pC,-pG=&gt;\@pG,
                                               -pT=&gt;\@pT,-id=&gt;$id,
                                               -instances=&gt;$instances, 
                                               -e_val=&gt;$e_val,
                                               -IC=&gt;$ic, -width=&gt;$width, 
                                               -sites=&gt;$sites)
 Function: Creates a new Bio::Matrix::PSM::Psm object
 Throws  :
 Example :
 Returns :  Bio::Matrix::PSM::Psm object
 Args    :  hash
</pre> <h3>instances</h3>
<pre> Title   : instances
 Usage   :   my @instances=@{$psm-&gt;instances};
 Function: Gets/sets the instances (Bio::Matrix::PSM::InstanceSite objects)
            associated with the Psm object
 Throws  :
 Example :
 Returns :  array reference (Bio::Matrix::PSM::InstanceSite objects)
 Args    :  array reference (Bio::Matrix::PSM::InstanceSite objects)
</pre> <h3>matrix</h3>
<pre> Title   :  matrix
 Usage   :  my $matrix=$psm-&gt;matrix;
 Function:  Gets/sets the SiteMatrix related information
 Throws  :
 Example :
 Returns :  Bio::Matrix::PSM::SiteMatrix objects
 Args    :  Bio::Matrix::PSM::SiteMatrix objects
</pre> <h3>header</h3>
<pre> Title   : header
 Usage   :  my %header=$psm-&gt;header;
            my $ic=$psm-&gt;header('IC');
 Function: Gets the general information, common for most files, dealing
           with PSM such as information content (IC), score (e-value,
           etc.), number of sites (sites) and width. This list may
           expand. The current list should be in
           @Bio::Matrix::PSM::Psm::HEADER. Returns undef if an argument
           is supplied that is not in @Bio::Matrix::PSM::meme::HEADER.
 Throws  :
 Example :
 Returns :  hash or string
 Args    :  string (IC, e_val...)
</pre>
