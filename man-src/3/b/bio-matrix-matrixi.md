---
title: "Bio::Matrix::MatrixI(3)"
name: "bio-matrix-matrixi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-matrixi/"
description: "Bio::Matrix::MatrixI – An interface for describing a Matrix"
---

<p>Bio::Matrix::MatrixI – An interface for describing a Matrix</p> <h2>SYNOPSIS</h2>
<pre><code>  # Get a Matrix object</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface describing how one should be able to interact with a matrix. One can have a lot of information I suppose and this outline won't really work for PWM or PSSMs. We will have to derive a particular interface for those.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>matrix_id</h3>
<pre> Title   : matrix_id
 Usage   : my $id = $matrix-&gt;matrix_id
 Function: Get the matrix ID
 Returns : string value
 Args    :
</pre> <h3>matrix_name</h3>
<pre> Title   : matrix_name
 Usage   : my $name = $matrix-&gt;matrix_name();
 Function: Get the matrix name
 Returns : string value
 Args    :
</pre> <h3>get_entry</h3>
<pre> Title   : get_entry
 Usage   : my $entry = $matrix-&gt;get_entry($rowname,$columname)
 Function: Get the entry for a given row,column pair
 Returns : scalar
 Args    : $row name
           $column name
</pre> <h3>get_column</h3>
<pre> Title   : get_column
 Usage   : my @row = $matrix-&gt;get_column('ALPHA');
 Function: Get a particular column
 Returns : Array (in array context) or arrayref (in scalar context)
           of values
 Args    : name of the column
</pre> <h3>get_row</h3>
<pre> Title   : get_row
 Usage   : my @row = $matrix-&gt;get_row('ALPHA');
 Function: Get a particular row
 Returns : Array (in array context) or arrayref (in scalar context)
           of values
 Args    : name of the row
</pre> <h3>get_diagonal</h3>
<pre> Title   : get_diagonal
 Usage   : my @diagonal = $matrix-&gt;get_diagonal; 
 Function: Get the diagonal of the matrix
 Returns : Array (in array context) or arrayref (in scalar context)
 Args    : none
</pre> <h3>column_num_for_name</h3>
<pre> Title   : column_num_for_name
 Usage   : my $num = $matrix-&gt;column_num_for_name($name)
 Function: Gets the column number for a particular column name
 Returns : integer
 Args    : string
</pre> <h3>row_num_for_name</h3>
<pre> Title   : row_num_for_name
 Usage   : my $num = $matrix-&gt;row_num_for_name($name)
 Function: Gets the row number for a particular row name
 Returns : integer
 Args    : string
</pre> <h3>num_rows</h3>
<pre> Title   : num_rows
 Usage   : my $rowcount = $matrix-&gt;num_rows;
 Function: Get the number of rows
 Returns : integer
 Args    : none
</pre> <h3>num_columns</h3>
<pre> Title   : num_columns
 Usage   : my $colcount = $matrix-&gt;num_columns
 Function: Get the number of columns
 Returns : integer
 Args    : none
</pre> <h3>reverse</h3>
<pre> Title   : reverse
 Usage   : my $matrix = $matrix-&gt;reverse
 Function: Get the reverse of a matrix
 Returns : 
 Args    :
</pre> <h3>row_names</h3>
<pre> Title   : row_names
 Usage   : my @rows = $matrix-&gt;row_names
 Function: The names of all the rows
 Returns : array in array context, arrayref in scalar context
 Args    : none
</pre> <h3>column_names</h3>
<pre> Title   : column_names
 Usage   : my @columns = $matrix-&gt;column_names
 Function: The names of all the columns
 Returns : array in array context, arrayref in scalar context
 Args    : none
</pre>
