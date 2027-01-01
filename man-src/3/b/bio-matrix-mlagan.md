---
title: "Bio::Matrix::Mlagan(3)"
name: "bio-matrix-mlagan"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-mlagan/"
description: "Bio::Matrix::Mlagan – A generic matrix with mlagan fields"
---

<p>Bio::Matrix::Mlagan – A generic matrix with mlagan fields</p> <h2>SYNOPSIS</h2>
<pre><code>  # See L&lt;Bio::Matrix::Generic&gt; for most methods.
  # These are relevant for mlagan IO:
  $matrix-&gt;gap_open(-400);
  $matrix-&gt;gap_continue(-25);</code></pre><h2>DESCRIPTION</h2>
<p>This is based on Bio::Matrix::Generic, differing by storing gap_open and gap_continue data members to allow mlagan IO (see Bio::Matrix::IO::mlagan). (Those values are 'outside' the matrix.)</p>
<p>It also limits the structure to a 6x6 matrix with row &amp; column names 'A', 'C', 'G', 'T', '.' and 'N'.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::Generic-&gt;new();
 Function: Builds a new Bio::Matrix::Generic object 
 Returns : an instance of Bio::Matrix::Generic
 Args    : -values            =&gt; arrayref of arrayrefs of data initialization
           -matrix_id         =&gt; id of the matrix
           -matrix_name       =&gt; name of the matrix
           -matrix_init_value =&gt; default value to initialize empty cells
           -gap_open          =&gt; gap open penalty (int)
           -gap_continue      =&gt; gap continue penalty (int)
           NB: -rownames and -colnames should not be given here, since they are
           always being set to 'A', 'C', 'G', 'T', '.' and 'N'.
</pre> <h3>gap_open</h3>
<pre> Title   : gap_open
 Usage   : $obj-&gt;gap_open(-400);
 Function: Get/set the gap open amount.
 Returns : int
 Args    : none to get, OR int to set
</pre> <h3>gap_continue</h3>
<pre> Title   : gap_continue
 Usage   : $obj-&gt;gap_continue(-25);
 Function: Get/set the gap continue amount.
 Returns : int
 Args    : none to get, OR int to set
</pre> <h3>add_row</h3>
<pre> Title   : add_row
 Usage   : Do not use
 Function: This generic method is not suitable for mlagan, where the number of
           rows is fixed.
 Returns : Warning
 Args    : none
</pre> <h3>remove_row</h3>
<pre> Title   : remove_row
 Usage   : Do not use
 Function: This generic method is not suitable for mlagan, where the number of
           rows is fixed.
 Returns : Warning
 Args    : none
</pre> <h3>add_column</h3>
<pre> Title   : add_column
 Usage   : Do not use
 Function: This generic method is not suitable for mlagan, where the number of
           columns is fixed.
 Returns : Warning
 Args    : none
</pre> <h3>remove_column</h3>
<pre> Title   : remove_column
 Usage   : Do not use
 Function: This generic method is not suitable for mlagan, where the number of
           columns is fixed.
 Returns : Warning
 Args    : none
</pre>
