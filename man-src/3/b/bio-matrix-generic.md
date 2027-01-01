---
title: "Bio::Matrix::Generic(3)"
name: "bio-matrix-generic"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-generic/"
description: "Bio::Matrix::Generic – A generic matrix implementation"
---

<p>Bio::Matrix::Generic – A generic matrix implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  # A matrix has columns and rows 
  my $matrix = Bio::Matrix::Generic-&gt;new;
  $matrix-&gt;add_column(1,$column1);
  $matrix-&gt;add_column(2,$column2);
  my $element = $matrix-&gt;entry_by_num(1,2);
  $matrix-&gt;entry_by_num(1,2,$newval);
  my $entry = $matrix-&gt;entry('human', 'mouse');
  $matrix-&gt;entry('human','mouse', $newval);</code></pre><h2>DESCRIPTION</h2>
<p>This is a general purpose matrix object for dealing with row+column data which is typical when enumerating all the pairwise combinations and desiring to get slices of the data.</p>
<p>Data can be accessed by column and row names or indexes. Matrix indexes start at 0.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::Generic-&gt;new();
 Function: Builds a new Bio::Matrix::Generic object 
 Returns : an instance of Bio::Matrix::Generic
 Args    : -values     =&gt; arrayref of arrayrefs of data initialization 
           -rownames   =&gt; arrayref of row names
           -colnames   =&gt; arrayref of col names
           -matrix_id  =&gt; id of the matrix
           -matrix_name=&gt; name of the matrix
           -matrix_init_value =&gt; default value to initialize empty cells
</pre> <h3>matrix_id</h3>
<pre> Title   : matrix_id
 Usage   : my $id = $matrix-&gt;matrix_id
 Function: Get/Set the matrix ID
 Returns : scalar value
 Args    : [optional] new id value to store
</pre> <h3>matrix_name</h3>
<pre> Title   : matrix_name
 Usage   : my $name = $matrix-&gt;matrix_name();
 Function: Get/Set the matrix name
 Returns : scalar value
 Args    : [optional] new matrix name value
</pre> <h3>entry</h3>
<pre> Title   : entry
 Usage   : my $entry = $matrix-&gt;entry($row,$col,$value)
 Function: Get the value for a specific cell as specified
           by the row and column names
 Returns : scalar value or undef if row or col does not
           exist
 Args    : $rowname - name of the row
           $colname - column name
           $value   - [optional] New value for the entry
</pre> <h3>get_entry</h3>
<pre> Title   : get_entry
 Usage   : my $entry = $matrix-&gt;get_entry($rowname,$columname,$value)
 Function: Get the entry for a given row,column pair
 Returns : scalar
 Args    : $row name
           $column name 
           $value
</pre> <h3>entry_by_num</h3>
<pre> Title   : entry_by_num
 Usage   : my $entry = $matrix-&gt;entry_by_num($rownum,$colnum)
 Function: Get an entry by row and column numbers instead of by name
           (rows and columns start at 0)
 Returns : scalar value or undef if row or column name does not
           exist
 Args    : $row - row number
           $col - column number
           [optional] $newvalue to store at this cell
</pre> <h3>column</h3>
<pre> Title   : column
 Usage   : my @col = $matrix-&gt;column('ALPHA');
           OR
           $matrix-&gt;column('ALPHA', \@col);
 Function: Get/Set a particular column
 Returns : Array (in array context) or arrayref (in scalar context)
           of values.  
           For setting will warn if the new column is of a different
           length from the rest of the columns.
 Args    : name of the column
           [optional] new column to store here
</pre> <h3>get_column</h3>
<pre> Title   : get_column
 Usage   : my @row = $matrix-&gt;get_column('ALPHA');
 Function: Get a particular column
 Returns : Array (in array context) or arrayref (in scalar context)
           of values
 Args    : name of the column
</pre> <h3>column_by_num</h3>
<pre> Title   : column_by_num
 Usage   : my @col = $matrix-&gt;column_by_num(1);
           OR
           $matrix-&gt;column_by_num(1,\@newcol);
 Function: Get/Set a column by its number instead of name
           (cols/rows start at 0)
 Returns : Array (in array context) or arrayref (in scalar context)
           of values
 Args    : name of the column
           [optional] new value to store for a particular column
</pre> <h3>row</h3>
<pre> Title   : row
 Usage   : my @row = $matrix-&gt;row($rowname);
             OR
           $matrix-&gt;row($rowname,\@rowvalues);
 Function: Get/Set the row of the matrix
 Returns : Array (in array context) or arrayref (in scalar context)
 Args    : rowname
           [optional] new value of row to store
</pre> <h3>get_row</h3>
<pre> Title   : get_row
 Usage   : my @row = $matrix-&gt;get_row('ALPHA');
 Function: Get a particular row
 Returns : Array (in array context) or arrayref (in scalar context)
           of values
 Args    : name of the row
</pre> <h3>row_by_num</h3>
<pre> Title   : row_by_num
 Usage   : my @row = $matrix-&gt;row_by_num($rownum);
             OR
           $matrix-&gt;row($rownum,\@rowvalues);
 Function: Get/Set the row of the matrix
 Returns : Array (in array context) or arrayref (in scalar context)
 Args    : rowname
           [optional] new value of row to store
</pre> <h3>diagonal</h3>
<pre> Title   : diagonal
 Usage   : my @diagonal = $matrix-&gt;get_diagonal()
 Function: Get the diagonal of a matrix
 Returns : Array (in array context) or arrayref (in scalar context)
           of values which lie along the diagonal
 Args    : none
</pre> <h3>add_row</h3>
<pre> Title   : add_row
 Usage   : $matrix-&gt;add_row($index,\@newrow);
 Function: Adds a row at particular location in the matrix.
           If $index &lt; the rowcount will shift all the rows down
           by the number of new rows.
           To add a single empty row, simply call
           $matrix-&gt;add_row($index,undef);
 Returns : the updated number of total rows in the matrix
 Args    : index to store
           name of the row (header)
           newrow to add, if this is undef will add a single
                     row with all values set to undef
</pre> <h3>remove_row</h3>
<pre> Title   : remove_row
 Usage   : $matrix-&gt;remove_row($colnum)
 Function: remove a row from the matrix shifting all the rows
           up by one
 Returns : Updated number of rows in the matrix
 Args    : row index
</pre> <h3>add_column</h3>
<pre> Title   : add_column
 Usage   : $matrix-&gt;add_column($index,$colname,\@newcol);
 Function: Adds a column at particular location in the matrix.
           If $index &lt; the colcount will shift all the columns right
           by the number of new columns.
           To add a single empty column, simply call
           $matrix-&gt;add_column($index,undef);
 Returns : the updated number of total columns in the matrix
 Args    : index to store
           name of the column (header)
           newcolumn to add, if this is undef will add a single
                 column with all values set to undef
</pre> <h3>remove_column</h3>
<pre> Title   : remove_column
 Usage   : $matrix-&gt;remove_column($colnum)
 Function: remove a column from the matrix shifting all the columns
           to the left by one
 Returns : Updated number of columns in the matrix
 Args    : column index
</pre> <h3>column_num_for_name</h3>
<pre> Title   : column_num_for_name
 Usage   : my $num = $matrix-&gt;column_num_for_name($name)
 Function: Gets the column number for a particular column name
 Returns : integer
 Args    : string
</pre> <h3>row_num_for_name</h3>
<pre> Title   : row_num_for_name
 Usage   : my $num = $matrix-&gt;row_num_for_name
 Function: Gets the row number for a particular row name
 Returns : integer
 Args    : string
</pre> <h3>column_header</h3>
<pre> Title   : column_header
 Usage   : my $name = $matrix-&gt;column_header(0)
 Function: Gets the column header for a particular column number
 Returns : string
 Args    : integer
</pre> <h3>row_header</h3>
<pre> Title   : row_header
 Usage   : my $name = $matrix-&gt;row_header(0)
 Function: Gets the row header for a particular row number
 Returns : string
 Args    : integer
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
</pre> <h3>private methods</h3>
<p>Private methods for a Generic Matrix</p> <h3>_values</h3>
<pre> Title   : _values
 Usage   : $matrix-&gt;_values();
 Function: get/set for array ref of the matrix containing
           distance values 
 Returns : an array reference 
 Args    : an array reference
</pre>
