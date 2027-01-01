---
title: "XBase(3)"
name: "xbase"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xbase/"
description: "XBase – Perl module for reading and writing the dbf files"
---

<p>XBase – Perl module for reading and writing the dbf files</p> <h2>SYNOPSIS</h2>
<pre><code>  use XBase;
  my $table = new XBase "dbase.dbf" or die XBase-&gt;errstr;
  for (0 .. $table-&gt;last_record) {
        my ($deleted, $id, $msg)
                = $table-&gt;get_record($_, "ID", "MSG");
        print "$id:\t$msg\n" unless $deleted;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module can read and write XBase database files, known as dbf in dBase and FoxPro world. It also reads memo fields from the dbt and fpt files, if needed. An alpha code of reading index support for ndx, ntx, mdx, idx and cdx is available for testing -- see the <b>DBD::Index</b>(3) man page. Module XBase provides simple native interface to XBase files. For DBI compliant database access, see the DBD::XBase and DBI modules and their man pages.</p>
<p>The following methods are supported by XBase module:</p> <h3>General methods</h3>
<dl> 
<dt>new</dt> 
<dd>Creates the XBase object, loads the info about the table form the dbf file. The first parameter should be the name of existing dbf file (table, in fact) to read. A suffix .dbf will be appended if needed. This method creates and initializes new object, will also check for memo file, if needed. <p>The parameters can also be specified in the form of hash: value of <b>name</b> is then the name of the table, other flags supported are:</p> <p><b>memofile</b> specifies non standard name for the associated memo file. By default it's the name of the dbf file, with extension dbt or fpt.</p> <p><b>ignorememo</b> ignore memo file at all. This is useful if you've lost the dbt file and you do not need it. Default is false.</p> <p><b>memosep</b> separator of memo records in the dBase III dbt files. The standard says it should be &quot;\x1a\x1a&quot;. There are however implamentations that only put in one &quot;\x1a&quot;. XBase.pm tries to guess which is valid for your dbt but if it fails, you can tell it yourself.</p> <p><b>nolongchars</b> prevents XBase to treat the decimal value of character fields as high byte of the length -- there are some broken products around producing character fields with decimal values set.</p>  <pre>    my $table = new XBase &quot;table.dbf&quot; or die XBase-&gt;errstr;
        
    my $table = new XBase &quot;name&quot; =&gt; &quot;table.dbf&quot;,
                                        &quot;ignorememo&quot; =&gt; 1;
    </pre> <p><b>recompute_lastrecno</b> forces XBase.pm to disbelieve the information about the number of records in the header of the dbf file and recompute the number of records. Use this only if you know that some other software of yours produces incorrect headers.</p> </dd> 
<dt>close</dt> 
<dd>Closes the object/file, no arguments.</dd> 
<dt>create</dt> 
<dd>Creates new database file on disk and initializes it with 0 records. A dbt (memo) file will be also created if the table contains some memo fields. Parameters to create are passed as hash. <p>You can call this method as method of another XBase object and then you only need to pass <b>name</b> value of the hash; the structure (fields) of the new file will be the same as of the original object.</p> <p>If you call <b>create</b> using class name (XBase), you have to (besides <b>name</b>) also specify another four values, each being a reference to list: <b>field_names</b>, <b>field_types</b>, <b>field_lengths</b> and <b>field_decimals</b>. The field types are specified by one letter strings (C, N, L, D, ...). If you set some value as undefined, create will make it into some reasonable default.</p>  <pre>    my $newtable = $table-&gt;create(&quot;name&quot; =&gt; &quot;copy.dbf&quot;);
        
    my $newtable = XBase-&gt;create(&quot;name&quot; =&gt; &quot;copy.dbf&quot;,
                &quot;field_names&quot; =&gt; [ &quot;ID&quot;, &quot;MSG&quot; ],
                &quot;field_types&quot; =&gt; [ &quot;N&quot;, &quot;C&quot; ],
                &quot;field_lengths&quot; =&gt; [ 6, 40 ],
                &quot;field_decimals&quot; =&gt; [ 0, undef ]);
    </pre> <p>Other attributes are <b>memofile</b> for non standard memo file location, <b>codepage</b> to set the codepage flag in the dbf header (it does not affect how XBase.pm reads or writes the data though, just to make FoxPro happy), and <b>version</b> to force different version of the dbt (dbt) file. The default is the version of the object from which you create the new one, or 3 if you call this as class method (XBase-&gt;create).</p> <p>The new file mustn't exist yet -- XBase will not allow you to overwrite existing table. Use <b>drop</b> (or unlink) to delete it first.</p> </dd> 
<dt>drop</dt> 
<dd>This method closes the table and deletes it on disk (including associated memo file, if there is any).</dd> 
<dt>last_record</dt> 
<dd>Returns number of the last record in the file. The lines deleted but present in the file are included in this number.</dd> 
<dt>last_field</dt> 
<dd>Returns number of the last field in the file, number of fields minus 1.</dd> 
<dt>field_names, field_types, field_lengths, field_decimals</dt> 
<dd>Return list of field names and so on for the dbf file.</dd> 
<dt>field_type, field_length, field_decimal</dt> 
<dd>For a field name, returns the appropriate value. Returns undef if the field doesn't exist in the table.</dd>
</dl> <h3>Reading the data one by one</h3>
<p>When dealing with the records one by one, reading or writing (the following six methods), you have to specify the number of the record in the file as the first argument. The range is &quot;0 .. $table-&gt;last_record&quot;.</p>
<dl> 
<dt>get_record</dt> 
<dd>Returns a list of data (field values) from the specified record (line of the table). The first parameter in the call is the number of the record. If you do not specify any other parameters, all fields are returned in the same order as they appear in the file. You can also put list of field names after the record number and then only those will be returned. The first value of the returned list is always the 1/0 &quot;_DELETED&quot; value saying whether the record is deleted or not, so on success, <b>get_record</b> never returns empty list.</dd> 
<dt>get_record_nf</dt> 
<dd>Instead if the names of the fields, you can pass list of numbers of the fields to read.</dd> 
<dt>get_record_as_hash</dt> 
<dd>Returns hash (in list context) or reference to hash (in scalar context) containing field values indexed by field names. The name of the deleted flag is &quot;_DELETED&quot;. The only parameter in the call is the record number. The field names are returned as uppercase.</dd>
</dl> <h3>Writing the data</h3>
<p>All three writing methods always undelete the record. On success they return true -- the record number actually written.</p>
<dl> 
<dt>set_record</dt> 
<dd>As parameters, takes the number of the record and the list of values of the fields. It writes the record to the file. Unspecified fields (if you pass less than you should) are set to undef/empty.</dd> 
<dt>set_record_hash</dt> 
<dd>Takes number of the record and hash as parameters, sets the fields, unspecified are undefed/emptied.</dd> 
<dt>update_record_hash</dt> 
<dd>Like <b>set_record_hash</b> but fields that do not have value specified in the hash retain their value.</dd>
</dl>
<p>To explicitly delete/undelete a record, use methods <b>delete_record</b> or <b>undelete_record</b> with record number as a parameter.</p>
<p>Assorted examples of reading and writing:</p>

<pre>    my @data = $table-&gt;get_record(3, &quot;jezek&quot;, &quot;krtek&quot;);
    my $hashref = $table-&gt;get_record_as_hash(38);
    $table-&gt;set_record_hash(8, &quot;jezek&quot; =&gt; &quot;jezecek&quot;,
                                        &quot;krtek&quot; =&gt; 5);
    $table-&gt;undelete_record(4);
</pre>
<p>This is a code to update field MSG in record where ID is 123.</p>

<pre>    use XBase;
    my $table = new XBase &quot;test.dbf&quot; or die XBase-&gt;errstr;
    for (0 .. $table-&gt;last_record) {
        my ($deleted, $id) = $table-&gt;get_record($_, &quot;ID&quot;)
        die $table-&gt;errstr unless defined $deleted;
        next if $deleted;
        $table-&gt;update_record_hash($_, &quot;MSG&quot; =&gt; &quot;New message&quot;)
                                                if $id == 123;
    }
</pre> <h3>Sequentially reading the file</h3>
<p>If you plan to sequentially walk through the file, you can create a cursor first and then repeatedly call <b>fetch</b> to get next record.</p>
<dl> 
<dt>prepare_select</dt> 
<dd>As parameters, pass list of field names to return, if no parameters, the following <b>fetch</b> will return all fields.</dd> 
<dt>prepare_select_with_index</dt> 
<dd>The first parameter is the file name of the index file, the rest is as above. For index types that can hold more index structures in on file, use arrayref instead of the file name and in that array include file name and the tag name, and optionally the index type. The <b>fetch</b> will then return records in the ascending order, according to the index.</dd>
</dl>
<p>Prepare will return object cursor, the following method are methods of the cursor, not of the table.</p>
<dl> 
<dt>fetch</dt> 
<dd>Returns the fields of the next available undeleted record. The list thus doesn't contain the &quot;_DELETED&quot; flag since you are guaranteed that the record is not deleted.</dd> 
<dt>fetch_hashref</dt> 
<dd>Returns a hash reference of fields for the next non deleted record.</dd> 
<dt>last_fetched</dt> 
<dd>Returns the number of the record last fetched.</dd> 
<dt>find_eq</dt> 
<dd>This only works with cursor created via <b>prepare_select_with_index</b>. Will roll to the first record what is equal to specified argument, or to the first greater if there is none equal. The following <b>fetch</b>es then continue normally.</dd>
</dl>
<p>Examples of using cursors:</p>

<pre>    my $table = new XBase &quot;names.dbf&quot; or die XBase-&gt;errstr;
    my $cursor = $table-&gt;prepare_select(&quot;ID&quot;, &quot;NAME&quot;, &quot;STREET&quot;);
    while (my @data = $cursor-&gt;fetch) {
        ### do something here, like print &quot;@data\n&quot;;
    }
    my $table = new XBase &quot;employ.dbf&quot;;
    my $cur = $table-&gt;prepare_select_with_index(&quot;empid.ndx&quot;);
    ## my $cur = $table-&gt;prepare_select_with_index(
                [&quot;empid.cdx&quot;, &quot;ADDRES&quot;, &quot;char&quot;], &quot;id&quot;, &quot;address&quot;);
    $cur-&gt;find_eq(1097);
    while (my $hashref = $cur-&gt;fetch_hashref
                        and $hashref-&gt;{&quot;ID&quot;} == 1097) {
        ### do something here with $hashref
    }
</pre>
<p>The second example shows that after you have done <b>find_eq</b>, the <b>fetch</b>es continue until the end of the index, so you have to check whether you are still on records with given value. And if there is no record with value 1097 in the indexed field, you will just get the next record in the order.</p>
<p>The updating example can be rewritten to:</p>

<pre>    use XBase;
    my $table = new XBase &quot;test.dbf&quot; or die XBase-&gt;errstr;
    my $cursor = $table-&gt;prepare_select(&quot;ID&quot;)
    while (my ($id) = $cursor-&gt;fetch) {
        $table-&gt;update_record_hash($cursor-&gt;last_fetched,
                        &quot;MSG&quot; =&gt; &quot;New message&quot;) if $id == 123   
    }
</pre> <h3>Dumping the content of the file</h3>
<p>A method <b>get_all_records</b> returns reference to an array containing array of values for each undeleted record at once. As parameters, pass list of fields to return for each record.</p>
<p>To print the content of the file in a readable form, use method <b>dump_records</b>. It prints all not deleted records from the file. By default, all fields are printed, separated by colons, one record on a row. The method can have parameters in a form of a hash with the following keys:</p>
<dl> 
<dt>rs</dt> 
<dd>Record separator, string, newline by default.</dd> 
<dt>fs</dt> 
<dd>Field separator, string, one colon by default.</dd> 
<dt>fields</dt> 
<dd>Reference to a list of names of the fields to print. By default it's undef, meaning all fields.</dd> 
<dt>undef</dt> 
<dd>What to print for undefined (NULL) values, empty string by default.</dd>
</dl>
<p>Example of use is</p>

<pre>    use XBase;
    my $table = new XBase &quot;table&quot; or die XBase-&gt;errstr;
    $table-&gt;dump_records(&quot;fs&quot; =&gt; &quot; | &quot;, &quot;rs&quot; =&gt; &quot; &lt;-+\n&quot;,
                        &quot;fields&quot; =&gt; [ &quot;id&quot;, &quot;msg&quot; ]);'
</pre>
<p>Also note that there is a script <b><a href="/docs/linux/man/1-dbf_dump/">dbf_dump</a></b>(1) that does the printing.</p> <h3>Errors and debugging</h3>
<p>If the method fails (returns false or null list), the error message can be retrieved via <b>errstr</b> method. If the <b>new</b> or <b>create</b> method fails, you have no object so you get the error message using class syntax &quot;XBase-&gt;errstr()&quot;.</p>
<p>The method <b>header_info</b> returns (not prints) string with information about the file and about the fields.</p>
<p>Module <b>XBase::Base</b>(3) defines some basic functions that are inherited by both XBase and <b>XBase::Memo</b>(3) module.</p> <h2>DATA TYPES</h2>
<p>The character fields are returned &quot;as is&quot;. No charset or other translation is done. The numbers are converted to Perl numbers. The date fields are returned as 8 character string of the 'YYYYMMDD' form and when inserting the date, you again have to provide it in this form. No checking for the validity of the date is done. The datetime field is returned in the number of (possibly negative) seconds since 1970/1/1, possibly with decimal part (since it allows precision up to 1/1000 s). To get the fields, use the gmtime (or similar) Perl function.</p>
<p>If there is a memo field in the dbf file, the module tries to open file with the same name but extension dbt, fpt or smt. It uses module <b>XBase::Memo</b>(3) for this. It reads and writes this memo field transparently (you do not know about it) and returns the data as single scalar.</p> <h2>INDEX, LOCKS</h2>
<p><b>New:</b> A support for ndx, ntx, mdx, idx and cdx index formats is available with alpha status for testing. Some of the formats are already rather stable (ndx). Please read the <b>XBase::Index</b>(3) man page and the eg/use_index file in the distribution for examples and ideas. Send me examples of your data files and suggestions for interface if you need indexes.</p>
<p>General locking methods are <b>locksh</b>, <b>lockex</b> and <b>unlock</b> for shared lock, exclusive lock and unlock. They call flock but you can redefine then in XBase::Base package.</p> <h2>INFORMATION SOURCE</h2>
<p>This module is built using information from and article XBase File Format Description by Erik Bachmann, URL</p>

<pre>        http://www.clicketyclick.dk/databases/xbase/format/
</pre>
<p>Thanks a lot.</p> <h2>VERSION</h2>
<p>1.08</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1997--2017 Jan Pazdziora.</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Contact the author at jpx dash perl at adelton dot com.</p> <h2>THANKS</h2>
<p>Many people have provided information, test files, test results and patches. This project would not be so great without them. See the Changes file for (I hope) complete list. Thank you all, guys!</p>
<p>Special thanks go to Erik Bachmann for his great page about the file structures; to Frans van Loon, William McKee, Randy Kobes and Dan Albertsson for longtime cooperation and many emails we've exchanged when fixing and polishing the modules' behaviour; and to Dan Albertsson for providing support for the project.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1); <b>XBase::FAQ</b>(3); <b>DBD::XBase</b>(3) and <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3) for DBI interface; <b><a href="/docs/linux/man/1-dbf_dump/">dbf_dump</a></b>(1)</p>
