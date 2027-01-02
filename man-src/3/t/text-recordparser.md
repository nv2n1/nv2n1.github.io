---
title: "Text::RecordParser(3)"
name: "text-recordparser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-recordparser/"
description: "Text::RecordParser – read record-oriented files"
---

<p>Text::RecordParser – read record-oriented files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::RecordParser;
  # use default record (\n) and field (,) separators
  my $p = Text::RecordParser-&gt;new( $file );
  # or be explicit
  my $p = Text::RecordParser-&gt;new({
      filename        =&gt; $file,
      field_separator =&gt; "\t",
  });
  $p-&gt;filename('foo.csv');
  # Split records on two newlines
  $p-&gt;record_separator("\n\n");
  # Split fields on tabs
  $p-&gt;field_separator("\t");
  # Skip lines beginning with hashes
  $p-&gt;comment( qr/^#/ );
  # Trim whitespace
  $p-&gt;trim(1);
  # Use the fields in the first line as column names
  $p-&gt;bind_header;
  # Get a list of the header fields (in order)
  my @columns = $p-&gt;field_list;
  # Extract a particular field from the next row
  my ( $name, $age ) = $p-&gt;extract( qw[name age] );
  # Return all the fields from the next row
  my @fields = $p-&gt;fetchrow_array;
  # Define a field alias
  $p-&gt;set_field_alias( name =&gt; 'handle' );
  # Return all the fields from the next row as a hashref
  my $record = $p-&gt;fetchrow_hashref;
  print $record-&gt;{'name'};
  # or
  print $record-&gt;{'handle'};
  # Return the record as an object with fields as accessors
  my $object = $p-&gt;fetchrow_object;
  print $object-&gt;name; # or $object-&gt;handle;
  # Get all data as arrayref of arrayrefs
  my $data = $p-&gt;fetchall_arrayref;
  # Get all data as arrayref of hashrefs
  my $data = $p-&gt;fetchall_arrayref( { Columns =&gt; {} } );
  # Get all data as hashref of hashrefs
  my $data = $p-&gt;fetchall_hashref('name');</code></pre><h2>DESCRIPTION</h2>
<p>This module is for reading record-oriented data in a delimited text file. The most common example have records separated by newlines and fields separated by commas or tabs, but this module aims to provide a consistent interface for handling sequential records in a file however they may be delimited. Typically this data lists the fields in the first line of the file, in which case you should call &quot;bind_header&quot; to bind the field name (or not, and it will be called implicitly). If the first line contains data, you can still bind your own field names via &quot;bind_fields&quot;. Either way, you can then use many methods to get at the data as arrays or hashes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This is the object constructor. It takes a hash (or hashref) of arguments. Each argument can also be set through the method of the same name.</p>
<ul> <li>filename <p>The path to the file being read. If the filename is passed and the fh is not, then it will open a filehandle on that file and sets &quot;fh&quot; accordingly.</p> </li> <li>comment <p>A compiled regular expression identifying comment lines that should be skipped.</p> </li> <li>data <p>The data to read.</p> </li> <li>fh <p>The filehandle of the file to read.</p> </li> <li>field_separator | fs <p>The field separator (default is comma).</p> </li> <li>record_separator | rs <p>The record separator (default is newline).</p> </li> <li>field_filter <p>A callback applied to all the fields as they are read.</p> </li> <li>header_filter <p>A callback applied to the column names.</p> </li> <li>trim <p>Boolean to enable trimming of leading and trailing whitespace from fields (useful if splitting on whitespace only).</p> </li>
</ul>
<p>See methods for each argument name for more information.</p>
<p>Alternately, if you supply a single argument to &quot;new&quot;, it will be treated as the &quot;filename&quot; argument.</p> <h3>bind_fields</h3>
<pre>  $p-&gt;bind_fields( qw[ name rank serial_number ] );
</pre>
<p>Takes an array of field names and memorizes the field positions for later use. If the input file has no header line but you still wish to retrieve the fields by name (or even if you want to call &quot;bind_header&quot; and then give your own field names), simply pass in the an array of field names you wish to use.</p>
<p>Pass in an empty array reference to unset:</p>

<pre>  $p-&gt;bind_field( [] ); # unsets fields
</pre> <h3>bind_header</h3>
<pre>  $p-&gt;bind_header;
  my $name = $p-&gt;extract('name');
</pre>
<p>Takes the fields from the next row under the cursor and assigns the field names to the values. Usually you would call this immediately after opening the file in order to bind the field names in the first row.</p> <h3>comment</h3>
<pre>  $p-&gt;comment( qr/^#/ );  # Perl-style comments
  $p-&gt;comment( qr/^--/ ); # SQL-style comments
</pre>
<p>Takes a regex to apply to a record to see if it looks like a comment to skip.</p> <h3>data</h3>
<pre>  $p-&gt;data( $string );
  $p-&gt;data( \$string );
  $p-&gt;data( @lines );
  $p-&gt;data( [$line1, $line2, $line3] );
  $p-&gt;data( IO::File-&gt;new('&lt;data') );
</pre>
<p>Allows a scalar, scalar reference, glob, array, or array reference as the thing to read instead of a file handle.</p>
<p>It's not advised to pass a filehandle to &quot;data&quot; as it will read the entire contents of the file rather than one line at a time if you set it via &quot;fh&quot;.</p> <h3>extract</h3>
<pre>  my ( $foo, $bar, $baz ) = $p-&gt;extract( qw[ foo bar baz ] );
</pre>
<p>Extracts a list of fields out of the last row read. The field names must correspond to the field names bound either via &quot;bind_fields&quot; or &quot;bind_header&quot;.</p> <h3>fetchrow_array</h3>
<pre>  my @values = $p-&gt;fetchrow_array;
</pre>
<p>Reads a row from the file and returns an array or array reference of the fields.</p> <h3>fetchrow_hashref</h3>
<pre>  my $record = $p-&gt;fetchrow_hashref;
  print &quot;Name = &quot;, $record-&gt;{'name'}, &quot;\n&quot;;
</pre>
<p>Reads a line of the file and returns it as a hash reference. The keys of the hashref are the field names bound via &quot;bind_fields&quot; or &quot;bind_header&quot;. If you do not bind fields prior to calling this method, the &quot;bind_header&quot; method will be implicitly called for you.</p> <h3>fetchrow_object</h3>
<pre>  while ( my $object = $p-&gt;fetchrow_object ) {
      my $id   = $object-&gt;id;
      my $name = $object-&gt;naem; # &lt;-- this will throw a runtime error
  }
</pre>
<p>This will return the next data record as a Text::RecordParser::Object object that has read-only accessor methods of the field names and any aliases. This allows you to enforce field names, further helping ensure that your code is reading the input file correctly. That is, if you are using the &quot;fetchrow_hashref&quot; method to read each line, you may misspell the hash key and introduce a bug in your code. With this method, Perl will throw an error if you attempt to read a field not defined in the file's headers. Additionally, any defined field aliases will be created as additional accessor methods.</p> <h3>fetchall_arrayref</h3>
<pre>  my $records = $p-&gt;fetchall_arrayref;
  for my $record ( @$records ) {
      print &quot;Name = &quot;, $record-&gt;[0], &quot;\n&quot;;
  }
  my $records = $p-&gt;fetchall_arrayref( { Columns =&gt; {} } );
  for my $record ( @$records ) {
      print &quot;Name = &quot;, $record-&gt;{'name'}, &quot;\n&quot;;
  }
</pre>
<p>Like DBI's fetchall_arrayref, returns an arrayref of arrayrefs. Also accepts optional &quot;{ Columns =&gt; {} }&quot; argument to return an arrayref of hashrefs.</p> <h3>fetchall_hashref</h3>
<pre>  my $records = $p-&gt;fetchall_hashref('id');
  for my $id ( keys %$records ) {
      my $record = $records-&gt;{ $id };
      print &quot;Name = &quot;, $record-&gt;{'name'}, &quot;\n&quot;;
  }
</pre>
<p>Like DBI's fetchall_hashref, this returns a hash reference of hash references. The keys of the top-level hashref are the field values of the field argument you supply. The field name you supply can be a field created by a &quot;field_compute&quot;.</p> <h3>fh</h3>
<pre>  open my $fh, '&lt;', $file or die $!;
  $p-&gt;fh( $fh );
</pre>
<p>Gets or sets the filehandle of the file being read.</p> <h3>field_compute</h3>
<p>A callback applied to the fields identified by position (or field name if &quot;bind_fields&quot; or &quot;bind_header&quot; was called).</p>
<p>The callback will be passed two arguments:</p>
<dl> 
<dt>1.</dt> 
<dd>The current field</dd> 
<dt>2.</dt> 
<dd>A reference to all the other fields, either as an array or hash reference, depending on the method which you called.</dd>
</dl>
<p>If data looks like this:</p>

<pre>  parent    children
  Mike      Greg,Peter,Bobby
  Carol     Marcia,Jane,Cindy
</pre>
<p>You could split the &quot;children&quot; field into an array reference with the values like so:</p>

<pre>  $p-&gt;field_compute( 'children', sub { [ split /,/, shift() ] } );
</pre>
<p>The field position or name doesn't actually have to exist, which means you could create new, computed fields on-the-fly. E.g., if you data looks like this:</p>

<pre>    1,3,5
    32,4,1
    9,5,4
</pre>
<p>You could write a field_compute like this:</p>

<pre>    $p-&gt;field_compute( 3,
        sub {
            my ( $cur, $others ) = @_;
            my $sum;
            $sum += $_ for @$others;
            return $sum;
        }
    );
</pre>
<p>Field &quot;3&quot; will be created as the sum of the other fields. This allows you to further write:</p>

<pre>    my $data = $p-&gt;fetchall_arrayref;
    for my $rec ( @$data ) {
        print &quot;$rec-&gt;[0] + $rec-&gt;[1] + $rec-&gt;[2] = $rec-&gt;[3]\n&quot;;
    }
</pre>
<p>Prints:</p>

<pre>    1 + 3 + 5 = 9
    32 + 4 + 1 = 37
    9 + 5 + 4 = 18
</pre> <h3>field_filter</h3>
<pre>  $p-&gt;field_filter( sub { $_ = shift; uc(lc($_)) } );
</pre>
<p>A callback which is applied to each field. The callback will be passed the current value of the field. Whatever is passed back will become the new value of the field. The above example capitalizes field values. To unset the filter, pass in the empty string.</p> <h3>field_list</h3>
<pre>  $p-&gt;bind_fields( qw[ foo bar baz ] );
  my @fields = $p-&gt;field_list;
  print join ', ', @fields; # prints &quot;foo, bar, baz&quot;
</pre>
<p>Returns the fields bound via &quot;bind_fields&quot; (or &quot;bind_header&quot;).</p> <h3>field_positions</h3>
<pre>  my %positions = $p-&gt;field_positions;
</pre>
<p>Returns a hash of the fields and their positions bound via &quot;bind_fields&quot; (or &quot;bind_header&quot;). Mostly for internal use.</p> <h3>field_separator</h3>
<pre>  $p-&gt;field_separator(&quot;\t&quot;);     # splits fields on tabs
  $p-&gt;field_separator('::');     # splits fields on double colons
  $p-&gt;field_separator(qr/\s+/);  # splits fields on whitespace
  my $sep = $p-&gt;field_separator; # returns the current separator
</pre>
<p>Gets and sets the token to use as the field delimiter. Regular expressions can be specified using qr//. If not specified, it will take a guess based on the filename extension (&quot;comma&quot; for &quot;.txt,&quot; &quot;.dat,&quot; or &quot;.csv&quot;; &quot;tab&quot; for &quot;.tab&quot;). The default is a comma.</p> <h3>filename</h3>
<pre>  $p-&gt;filename('/path/to/file.dat');
</pre>
<p>Gets or sets the complete path to the file to be read. If a file is already opened, then the handle on it will be closed and a new one opened on the new file.</p> <h3>get_field_aliases</h3>
<pre>  my @aliases = $p-&gt;get_field_aliases('name');
</pre>
<p>Allows you to define alternate names for fields, e.g., sometimes your input file calls city &quot;town&quot; or &quot;township,&quot; sometimes a file uses &quot;Moniker&quot; instead of &quot;name.&quot;</p> <h3>header_filter</h3>
<pre>  $p-&gt;header_filter( sub { $_ = shift; s/\s+/_/g; lc $_ } );
</pre>
<p>A callback applied to column header names. The callback will be passed the current value of the header. Whatever is returned will become the new value of the header. The above example collapses spaces into a single underscore and lowercases the letters. To unset a filter, pass in the empty string.</p> <h3>record_separator</h3>
<pre>  $p-&gt;record_separator(&quot;\n//\n&quot;);
  $p-&gt;field_separator(&quot;\n&quot;);
</pre>
<p>Gets and sets the token to use as the record separator. The default is a newline (&quot;\n&quot;).</p>
<p>The above example would read a file that looks like this:</p>

<pre>  field1
  field2
  field3
  // 
  data1
  data2
  data3
  //
</pre> <h3>set_field_alias</h3>
<pre>  $p-&gt;set_field_alias({
      name =&gt; 'Moniker,handle',        # comma-separated string
      city =&gt; [ qw( town township ) ], # or anonymous arrayref
  });
</pre>
<p>Allows you to define alternate names for fields, e.g., sometimes your input file calls city &quot;town&quot; or &quot;township,&quot; sometimes a file uses &quot;Moniker&quot; instead of &quot;name.&quot;</p> <h3>trim</h3>
<pre>  my $trim_value = $p-&gt;trim(1);
</pre>
<p>Provide &quot;true&quot; argument to remove leading and trailing whitespace from fields. Use a &quot;false&quot; argument to disable.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;</p> <h2>SOURCE</h2>
<p>http://github.com/kyclark/text-recordparser</p> <h2>CREDITS</h2>
<p>Thanks to the following:</p>
<ul> <li>Benjamin Tilly <p>For Text::xSV, the inspirado for this module</p> </li> <li>Tim Bunce et al. <p>For DBI, from which many of the methods were shamelessly stolen</p> </li> <li>Tom Aldcroft <p>For contributing code to make it easy to parse whitespace-delimited data</p> </li> <li>Liya Ren <p>For catching the column-ordering error when parsing with &quot;no-headers&quot;</p> </li> <li>Sharon Wei <p>For catching bug in &quot;extract&quot; that sets up infinite loops</p> </li> <li>Lars Thegler <p>For bug report on missing &quot;script_files&quot; arg in Build.PL</p> </li>
</ul> <h2>BUGS</h2>
<p>None known. Please use http://rt.cpan.org/ for reporting bugs.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2006-10 Ken Youens-Clark. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
