---
title: "Data::TableReader(3)"
name: "data-tablereader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader/"
description: "Data::TableReader – Extract records from \"dirty\" tabular data sources"
---

<p>Data::TableReader – Extract records from &quot;dirty&quot; tabular data sources</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>SYNOPSIS</h2>
<pre><code>  # Find a row in the Excel file containing the headers
  #   "address", "city", "state", "zip" (in any order)
  # and then convert each row under that into a hashref of those fields.
  
  my $records= Data::TableReader&gt;new(
      input =&gt; 'path/to/file.xlsx',
      fields =&gt; [qw( address city state zip )],
    )
    -&gt;iterator-&gt;all;</code></pre><p>but there are plenty of options to choose from...</p><pre><code>  my $tr= Data::TableReader-&gt;new(
    # path or file handle
    # let it auto-detect the format (but can override that if we need)
    input =&gt; 'path/to/file.csv',
    
    # We want these fields to exist in the file (identified by headers)
    fields =&gt; [
      { name =&gt; 'address', header =&gt; qr/street|address/i },
      'city',
      'state',
      # can validate with Type::Tiny classes
      { name =&gt; 'zip', header =&gt; qr/zip\b|postal/i, type =&gt; US_Zipcode },
    ],
    
    # Our data provider is horrible; just ignore any nonsense we encounter
    on_blank_row =&gt; 'next',
    on_validation_error =&gt; 'next',
    
    # Capture warnings and show to user who uploaded file
    log =&gt; \(my @messages)
  );
  
  my $records= $tr-&gt;iterator-&gt;all;
  ...
  $http_response-&gt;body( encode_json({ messages =&gt; \@messages }) );</code></pre><h2>DESCRIPTION</h2>
<p>This module is designed to take &quot;loose&quot; or &quot;dirty&quot; tabular data sources (such as Excel, CSV, TSV, or HTML) which may have been edited by non-technical humans and extract the data into sanitized records, while also verifying that the data file contains roughly the schema you were expecting. It is primarily intended for making automated imports of data from non-automated or unstable sources, and providing human-readable feedback about the validity of the data file.</p> <h2>ATTRIBUTES</h2> <h3>input</h3>
<p>This can be a file name, Path::Class instance, file handle, arrayref, or Spreadsheet::ParseExcel::Worksheet object. If you supply a file handle, it must be seekable in order to auto-detect the file format, <i>or</i> you may specify the decoder directly to avoid auto-detection. Arrayrefs are passed to the 'Mock' decoder which just returns the data as-is.</p> <h3>decoder</h3>
<p>This is either an instance of Data::TableReader::Decoder, or a class name, or a partial class name to be appended as &quot;Data::TableReader::Decoder::$name&quot; or an arrayref or hashref of arguments to build the decoder.</p>
<p>In an arrayref the first argument can be undef, and in a hashref the CLASS argument can be missing or undef. In those cases it will be detected from the input attribute and any default arguments combined with (and if necessary trumped by) the extra arguments in the arrayref or hashref.</p>
<p>Examples:</p>

<pre>  'CSV'
  # becomes Data::TableReader::Decoder::CSV-&gt;new()
  
  [ 'CSV', sep_char =&gt; &quot;|&quot; ]
  # becomes Data::TableReader::Decoder::CSV-&gt;new(sep_char =&gt; &quot;|&quot;)
  
  { CLASS =&gt; 'CSV', sep_char =&gt; &quot;|&quot; }
  # becomes Data::TableReader::Decoder::CSV-&gt;new({ sep_char =&gt; &quot;|&quot; })
</pre> <h3>fields</h3>
<p>An arrayref of Data::TableReader::Field objects which this module should search for within the tables (worksheets etc.) of &quot;input&quot;.</p>
<p>If an element of this array is a hashref or string, it will be coerced to an instance of Data::TableReader::Field, with plain strings becoming the &quot;name&quot; attribute. See &quot;header&quot; in Data::TableReader::Field for how names are automatically converted to the header-matching regex.</p>
<p>There are some convenience accessors for the fields:</p>
<dl> 
<dt>field_list</dt> 
<dd>List access for &quot;@{ $reader-&gt;fields }&quot;</dd> 
<dt>field_by_name</dt> 
<dd>Map of &quot;{ $field-&gt;name =&gt; $field }&quot;. If you have multiple fields of the same name (allowed, but not recommended) the value is the first per the order of &quot;field_list&quot;.</dd> 
<dt>field_by_addr</dt> 
<dd>Map of &quot;{ refaddr($field) =&gt; $field }&quot;.</dd>
</dl> <h3>record_class</h3>
<p>Default is the special value 'HASH' for un-blessed hashref records. The special value 'ARRAY' will result in arrayrefs with fields in the same order they were specified in the &quot;fields&quot; specification. Setting it to anything else will return records created with &quot;$record_class-&gt;new(\%fields);&quot;</p> <h3>static_field_order</h3>
<p>Boolean, whether the &quot;fields&quot; must be found in columns in the exact order that they were specified. Default is false.</p> <h3>header_row_at</h3>
<p>Row number, or range of row numbers where the header must be found. (All row numbers in this module are 1-based, to match end-user expectations.) The default is &quot;[1,10]&quot; to limit header scanning to the first 10 rows. As a special case, if you are reading a source which lacks headers and you trust the source to deliver the columns in the right order, you can set this to undef if you also set &quot;static_field_order =&gt; 1&quot;.</p> <h3>col_map</h3>
<p>This is an arrayref, one element per column of input data, listing which field was detected to come from that column. If you specify this to the constructor, &quot;find_table&quot; will respect any defined element of the array, but still search for matching headers in the undefined columns. After a successful &quot;find_table&quot;, &quot;col_map&quot; is changed to refer to the same hash as &quot;-&gt;table_search_results-&gt;{found}{col_map}&quot;. (If you wanted to re-run the search for the table, you need to both &quot;clear_table_search_results&quot; <i>and</i> reset &quot;col_map&quot; to whatever you passed to the constructor.)</p>
<p>For backward compatibility, if you did not specify this attribute to the constructor and try accessing it before calling &quot;find_table&quot;, it automatically calls &quot;find_table&quot; for you (and die if it fails).</p> <h3>has_col_map</h3>
<p>Check whether col_map has been defined, to avoid lazy-building it.</p> <h3>table_search_results</h3>
<p>This is the output of the most recent &quot;find_table&quot; operation.</p>

<pre>  {
    candidates =&gt; [
      { dataset_idx =&gt; $n,
        row =&gt; $n,
        col_map =&gt; [ $field_or_undef, $field_or_undef, ... ],
        missing_required =&gt; \@fields,
        ambiguous_columns =&gt; { $col_idx =&gt; \@fields, ... },
        ambiguous_fields =&gt; { $field_name =&gt; { $col_idx =&gt; $field }, ... },
        unmatched =&gt; \@col_idx,
        messages =&gt; [],
      },
      ...
    ],
    found =&gt; $ref_to_candidate, # undef if find_table failed
  }
</pre>
<p>The fields describing problems (&quot;missing_required&quot;, &quot;ambiguous_columns&quot;, &quot;ambiguous_fields&quot;, and &quot;unmatched&quot;) are not present unless they contain data. All @fields are refs to the actual Field objects. &quot;col_map&quot; has one element per element of the header row. If &quot;missing_required&quot; is populated, the analysis of ambiguity may be incomplete, because missing required columns abort the search for the header. All &quot;_idx&quot; values are 0-based, but the errors in &quot;messages&quot; use 1-based descriptions.</p> <h3>has_table_search_results, clear_table_search_results</h3>
<p>Predicate and clearer for lazy-built table_search_results.</p> <h3>on_partial_match</h3>
<pre>  on_partial_match    =&gt; 'next'    # keep searching for a better line of headers
  on_partial_match    =&gt; 'last'    # return failure from -&gt;find_table
  on_partial_match    =&gt; sub {
    my ($reader, $candidate, $header_row)= @_;
    return $action; # one of the above values
  }
</pre>
<p>During &quot;find_table&quot;, if a row is found that matches at least one header, but fails to match all the requirements (required columns, unknown or ambiguous columns if those are configured as an error) you can either keep searching for a better header row, or stop here. The default is 'next', to keep searching, but this may result in a lot of noise. The 'last' setting allows you to stop after a likely header row.</p>
<p>If you supply a coderef, you receive the &quot;candidate&quot; info described in &quot;table_search_results&quot;.</p> <h3>on_ambiguous_columns</h3>
<pre>  on_ambiguous_columns =&gt; 'warn'    # warn, and omit from the match
  on_ambiguous_columns =&gt; 'error'   # fail the header match for this row
</pre>
<p>During &quot;find_table&quot;, when matching a field's header pattern vs. the columns of a row, if the pattern could match more than one cell it is an error. You might want to handle it in various ways:</p>
<dl> 
<dt>'warn'</dt> 
<dd>If a Field matches multiple columns (and isn't an array field) omit the field from the col_map entirely. If a column matches multiple fields, leave the col_map blank for this column. Both generate warnings, but the header match can still proceed to a successful result.</dd> 
<dt>'error' (default)</dt> 
<dd>Any ambiguities (field matching multiple columns, multiple fields matching a column) cause the match of the header on this row to fail. Further attempts at finding the header depend on the &quot;on_partial_headers&quot; setting.</dd>
</dl> <h3>on_unknown_columns</h3>
<pre>  on_unknown_columns =&gt; 'warn'  # warn, and then accept these headers
  on_unknown_columns =&gt; 'error' # fail the header match for this row
  on_unknown_columns =&gt; sub {
    my ($reader, $col_headers)= @_;
    ...;
    return $opt; # one of the above values
  }
</pre>
<p>This determines handling for columns that aren't associated with any field. The &quot;required&quot; columns must all be found before it considers this setting, but once it has found everything it needs to make this a candidate, you might or might not care about the leftover columns.</p>
<dl> 
<dt>'warn' (default)</dt> 
<dd>You don't care if there are extra columns, just log warnings about them and proceed extracting from this table.</dd> 
<dt>'error'</dt> 
<dd>Extra columns mean that you didn't find the table you wanted. Log the near-miss, and keep searching additional rows or additional tables, according to &quot;on_partial_headers&quot;.</dd> 
<dt>&quot;sub {}&quot;</dt> 
<dd>You can add your own logic to handle this. Inspect the headers however you like, and then return one of the above values.</dd>
</dl> <h3>on_blank_rows</h3>
<pre>  on_blank_rows =&gt; 'next' # warn, and then skip the row(s)
  on_blank_rows =&gt; 'last' # warn, and stop iterating the table
  on_blank_rows =&gt; 'die'  # fatal error
  on_blank_rows =&gt; 'use'  # actually try to return the blank rows as records
  on_blank_rows =&gt; sub {
    my ($reader, $first_blank_rownum, $last_blank_rownum)= @_;
    ...;
    return $opt; # one of the above values
  }
</pre>
<p>This determines what happens when you've found the table, are extracting records, and encounter a series of blank rows (defined as a row with no printable characters in any field) followed by non-blank rows. If you use the callback, it suppresses the default warning, since you can generate your own.</p>
<p>The default is 'next'.</p> <h3>on_validation_error</h3>
<pre>  on_validation_error =&gt; 'next'  # warn, and then skip the record
  on_validation_error =&gt; 'use'   # warn, and then use the record anyway
  on_validation_error =&gt; 'die'   # fatal error
  on_validation_error =&gt; sub {
    my ($tablereader, $failures, $record, $data_iterator)= @_;
    # $record is the assembled hashref (unblessed) or arrayref of fields
    # $data_iterator is the Decoder's row iterator, useful for context
    for (@$failures) {
      my ($field, $value_ref, $message, $path)= @$_;
      ...
      # $field is a Data::TableReader::Field
      # $$value_ref is the string that failed validation
      # $message is the error returned from the validation function
      # $path is the element (and maybe sub-element) of $record
      #   i.e.  $value_ref= \$record-&gt;{$path[0]}[$path[1]]
      # You may modify $$value_ref or $record to alter the output
    }
    # Clear the failures array to suppress warnings, if you actually corrected
    # the validation problems.
    @$failures= ();
    # return one of the above constants to tell the iterator what to do next
    return $opt;
  }
</pre>
<p>This determines what happens when you've found the table, are extracting records, and one row fails its validation. In addition to deciding an option, the callback gives you a chance to alter the record before 'use'ing it.</p>
<p>The default is 'die'.</p> <h3>log</h3>
<p>If undefined (the default) all log messages above 'info' will be emitted with &quot;warn &quot;$message\n&quot;&quot;. If set to an object, it should support an API of:</p>

<pre>  trace,  is_trace
  debug,  is_debug
  info,   is_info
  warn,   is_warn
  error,  is_error
</pre>
<p>such as Log::Any and may other perl logging modules use. You can also set it to a coderef such as:</p>

<pre>  my @messages;
  sub { my ($level, $message)= @_;
    push @messages, [ $level, $message ]
      if grep { $level eq $_ } qw( info warn error );
  };
</pre>
<p>for a simple way to capture the messages without involving a logging module. And for extra convenience, you can set it to an arrayref which will receive any message that would otherwise have gone to 'warn' or 'error'.</p> <h2>METHODS</h2> <h3>detect_input_format</h3>
<pre>   my ($class, @args)= $tr-&gt;detect_input_format( $filename, $head_of_file );
</pre>
<p>This is used internally to detect the format of a file, but you can call it manually if you like. The first argument (optional) is a file name, and the second argument (also optional) is the first few hundred bytes of the file. Missing arguments will be pulled from &quot;input&quot; if possible. The return value is the best guess of module name and constructor arguments that should be used to parse the file. However, this doesn't guarantee such module actually exists or is installed; it might just echo the file extension back to you.</p> <h3>find_table</h3>
<pre>  if ($tr-&gt;find_table) { ... }
</pre>
<p>Search through the input for the beginning of the records, identified by a header row matching the various constraints defined in &quot;fields&quot;. If &quot;header_row_at&quot; is &quot;undef&quot;, then this does nothing and assumes success.</p>
<p>Returns a boolean of whether it succeeded. This method does <i>not</i> &quot;croak&quot; on failure like &quot;iterator&quot; does, on the assumption that you want to handle them gracefully. All diagnostics about the search are logged via &quot;log&quot;, but also reported in &quot;table_search_results&quot;.</p> <h3>field_map</h3>
<p>Build a hashref of &quot;{ $field_name =&gt; $col_idx_or_arrayref }&quot; for the current &quot;col_map&quot;. If the field is defined as an array field, the value will be an arrayref (even if only found in one column). Otherwise, the value is a simple scalar of the column index.</p> <h3>iterator</h3>
<pre>  my $iter= $tr-&gt;iterator;
  while (my $rec= $iter-&gt;()) { ... }
</pre>
<p>Create an iterator. If the table has not been located, then find it and &quot;croak&quot; if it can't be found. Depending on the decoder and input filehandle, you might only be able to have one instance of the iterator at a time.</p>
<p>The iterator derives from Data::TableReader::Iterator but also has a method &quot;all&quot; which returns all records in an arrayref.</p>

<pre>  my $records= $tr-&gt;iterator-&gt;all;
</pre> <h2>THANKS</h2>
<p>Portions of this software were funded by Ellis, Partners in Management Solutions &lt;http://www.epmsonline.com/&gt; and Candela Corporation &lt;https://www.candelacorp.com/&gt;.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Christian Walde &lt;walde.christian@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
