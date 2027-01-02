---
title: "HTML::TableParser(3)"
name: "html-tableparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tableparser/"
description: "HTML::TableParser – HTML::TableParser - Extract data from an HTML table"
---

<p>HTML::TableParser – HTML::TableParser - Extract data from an HTML table</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::TableParser;
  @reqs = (
           {
            id =&gt; 1.1,                    # id for embedded table
            hdr =&gt; \&amp;header,              # function callback
            row =&gt; \&amp;row,                 # function callback
            start =&gt; \&amp;start,             # function callback
            end =&gt; \&amp;end,                 # function callback
            udata =&gt; { Snack =&gt; 'Food' }, # arbitrary user data
           },
           {
            id =&gt; 1,                      # table id
            cols =&gt; [ 'Object Type',
                      qr/object/ ],       # column name matches
            obj =&gt; $obj,                  # method callbacks
           },
          );
  # create parser object
  $p = HTML::TableParser-&gt;new( \@reqs,
                   { Decode =&gt; 1, Trim =&gt; 1, Chomp =&gt; 1 } );
  $p-&gt;parse_file( 'foo.html' );
  # function callbacks
  sub start {
    my ( $id, $line, $udata ) = @_;
    #...
  }
  sub end {
    my ( $id, $line, $udata ) = @_;
    #...
  }
  sub header {
    my ( $id, $line, $cols, $udata ) = @_;
    #...
  }
  sub row  {
    my ( $id, $line, $cols, $udata ) = @_;
    #...
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>HTML::TableParser</b> uses <b>HTML::Parser</b> to extract data from an HTML table. The data is returned via a series of user defined callback functions or methods. Specific tables may be selected either by a matching a unique table id or by matching against the column names. Multiple (even nested) tables may be parsed in a document in one pass.</p> <h3>Table Identification</h3>
<p>Each table is given a unique id, relative to its parent, based upon its order and nesting. The first top level table has id 1, the second 2, etc. The first table nested in table 1 has id 1.1, the second 1.2, etc. The first table nested in table 1.1 has id 1.1.1, etc. These, as well as the tables' column names, may be used to identify which tables to parse.</p> <h3>Data Extraction</h3>
<p>As the parser traverses a selected table, it will pass data to user provided callback functions or methods after it has digested particular structures in the table. All functions are passed the table id (as described above), the line number in the HTML source where the table was found, and a reference to any table specific user provided data.</p>
<dl> 
<dt>Table Start</dt> 
<dd>The <b>start</b> callback is invoked when a matched table has been found.</dd> 
<dt>Table End</dt> 
<dd>The <b>end</b> callback is invoked after a matched table has been parsed.</dd> 
<dt>Header</dt> 
<dd>The <b>hdr</b> callback is invoked after the table header has been read in. Some tables do not use the <b>&lt;th&gt;</b> tag to indicate a header, so this function may not be called. It is passed the column names.</dd> 
<dt>Row</dt> 
<dd>The <b>row</b> callback is invoked after a row in the table has been read. It is passed the column data.</dd> 
<dt>Warn</dt> 
<dd>The <b>warn</b> callback is invoked when a non-fatal error occurs during parsing. Fatal errors croak.</dd> 
<dt>New</dt> 
<dd>This is the class method to call to create a new object when <b>HTML::TableParser</b> is supposed to create new objects upon table start.</dd>
</dl> <h3>Callback API</h3>
<p>Callbacks may be functions or methods or a mixture of both. In the latter case, an object must be passed to the constructor. (More on that later.)</p>
<p>The callbacks are invoked as follows:</p>

<pre>  start( $tbl_id, $line_no, $udata );
  end( $tbl_id, $line_no, $udata );
  hdr( $tbl_id, $line_no, \@col_names, $udata );
  row( $tbl_id, $line_no, \@data, $udata );
  warn( $tbl_id, $line_no, $message, $udata );
  new( $tbl_id, $udata );
</pre> <h3>Data Cleanup</h3>
<p>There are several cleanup operations that may be performed automatically:</p>
<dl> 
<dt>Chomp</dt> 
<dd><b>chomp()</b> the data</dd> 
<dt>Decode</dt> 
<dd>Run the data through <b>HTML::Entities::decode</b>.</dd> 
<dt>DecodeNBSP</dt> 
<dd>Normally <b>HTML::Entitites::decode</b> changes a non-breaking space into a character which doesn't seem to be matched by Perl's whitespace regexp. Setting this attribute changes the HTML &quot;nbsp&quot; character to a plain 'ol blank.</dd> 
<dt>Trim</dt> 
<dd>remove leading and trailing white space.</dd>
</dl> <h3>Data Organization</h3>
<p>Column names are derived from cells delimited by the <b>&lt;th&gt;</b> and <b>&lt;/th&gt;</b> tags. Some tables have header cells which span one or more columns or rows to make things look nice. <b>HTML::TableParser</b> determines the actual number of columns used and provides column names for each column, repeating names for spanned columns and concatenating spanned rows and columns. For example, if the table header looks like this:</p>

<pre> +----+--------+----------+-------------+-------------------+
 |    |        | Eq J2000 |             | Velocity/Redshift |
 | No | Object |----------| Object Type |-------------------|
 |    |        | RA | Dec |             | km/s |  z  | Qual |
 +----+--------+----------+-------------+-------------------+
</pre>
<p>The columns will be:</p>

<pre>  No
  Object
  Eq J2000 RA
  Eq J2000 Dec
  Object Type
  Velocity/Redshift km/s
  Velocity/Redshift z
  Velocity/Redshift Qual
</pre>
<p>Row data are derived from cells delimited by the <b>&lt;td&gt;</b> and <b>&lt;/td&gt;</b> tags. Cells which span more than one column or row are handled correctly, i.e. the values are duplicated in the appropriate places.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>   $p = HTML::TableParser-&gt;new( \@reqs, \%attr );
    </pre> <p>This is the class constructor. It is passed a list of table requests as well as attributes which specify defaults for common operations. Table requests are documented in &quot;Table Requests&quot;.</p> <p>The %attr hash provides default values for some of the table request attributes, namely the data cleanup operations ( &quot;Chomp&quot;, &quot;Decode&quot;, &quot;Trim&quot; ), and the multi match attribute &quot;MultiMatch&quot;, i.e.,</p>  <pre>  $p = HTML::TableParser-&gt;new( \@reqs, { Chomp =&gt; 1 } );
    </pre> <p>will set <b>Chomp</b> on for all of the table requests, unless overridden by them. The data cleanup operations are documented above; &quot;MultiMatch&quot; is documented in &quot;Table Requests&quot;.</p> <p><b>Decode</b> defaults to on; all of the others default to off.</p> </dd> 
<dt>parse_file</dt> 
<dd>This is the same function as in <b>HTML::Parser</b>.</dd> 
<dt>parse</dt> 
<dd>This is the same function as in <b>HTML::Parser</b>.</dd>
</dl> <h2>Table Requests</h2>
<p>A table request is a hash used by <b>HTML::TableParser</b> to determine which tables are to be parsed, the callbacks to be invoked, and any data cleanup. There may be multiple requests processed by one call to the parser; each table is associated with a single request (even if several requests match the table).</p>
<p>A single request may match several tables, however unless the <b>MultiMatch</b> attribute is specified for that request, it will be used for the first matching table only.</p>
<p>A table request which matches a table id of &quot;DEFAULT&quot; will be used as a catch-all request, and will match all tables not matched by other requests. Please note that tables are compared to the requests in the order that the latter are passed to the <b>new()</b> method; place the <b>DEFAULT</b> method last for proper behavior.</p> <h3>Identifying tables to parse</h3>
<p><b>HTML::TableParser</b> needs to be told which tables to parse. This can be done by matching table ids or column names, or a combination of both. The table request hash elements dedicated to this are:</p>
<dl> 
<dt>id</dt> 
<dd>This indicates a match on table id. It can take one of these forms:</dd>
</dl> <dl> 
<dt>exact match</dt> 
<dd> <pre>  id =&gt; $match
  id =&gt; '1.2'
    </pre> <p>Here $match is a scalar which is compared directly to the table id.</p> </dd> 
<dt>regular expression</dt> 
<dd> <pre>  id =&gt; $re
  id =&gt; qr/1\.\d+\.2/
    </pre> <p>$re is a regular expression, which must be constructed with the &quot;qr//&quot; operator.</p> </dd> 
<dt>subroutine</dt> 
<dd> <pre>  id =&gt; \&amp;my_match_subroutine
  id =&gt; sub { my ( $id, $oids ) = @_ ;
           $oids[0] &gt; 3 &amp;&amp; $oids[1] &lt; 2 }
    </pre> <p>Here &quot;id&quot; is assigned a coderef to a subroutine which returns true if the table matches, false if not. The subroutine is passed two arguments: the table id as a scalar string ( e.g. 1.2.3) and the table id as an arrayref (e.g. &quot;$oids = [ 1, 2, 3]&quot;).</p> </dd>
</dl> <p>&quot;id&quot; may be passed an array containing any combination of the above:</p>

<pre>  id =&gt; [ '1.2', qr/1\.\d+\.2/, sub { ... } ]
</pre>
<p>Elements in the array may be preceded by a modifier indicating the action to be taken if the table matches on that element. The modifiers and their meanings are:</p>
<dl> 
<dt>&quot;-&quot;</dt> 
<dd>If the id matches, it is explicitly excluded from being processed by this request.</dd> 
<dt>&quot;--&quot;</dt> 
<dd>If the id matches, it is skipped by <b>all</b> requests.</dd> 
<dt>&quot;+&quot;</dt> 
<dd>If the id matches, it will be processed by this request. This is the default action.</dd>
</dl> <p>An example:</p>

<pre>  id =&gt; [ '-', '1.2', 'DEFAULT' ]
</pre>
<p>indicates that this request should be used for all tables, except for table 1.2.</p>

<pre>  id =&gt; [ '--', '1.2' ]
</pre>
<p>Table 2 is just plain skipped altogether.</p> <dl> 
<dt>cols</dt> 
<dd>This indicates a match on column names. It can take one of these forms:</dd>
</dl> <dl> 
<dt>exact match</dt> 
<dd> <pre>  cols =&gt; $match
  cols =&gt; 'Snacks01'
    </pre> <p>Here $match is a scalar which is compared directly to the column names. If any column matches, the table is processed.</p> </dd> 
<dt>regular expression</dt> 
<dd> <pre>  cols =&gt; $re
  cols =&gt; qr/Snacks\d+/
    </pre> <p>$re is a regular expression, which must be constructed with the &quot;qr//&quot; operator. Again, a successful match against any column name causes the table to be processed.</p> </dd> 
<dt>subroutine</dt> 
<dd> <pre>  cols =&gt; \&amp;my_match_subroutine
  cols =&gt; sub { my ( $id, $oids, $cols ) = @_ ;
                ... }
    </pre> <p>Here &quot;cols&quot; is assigned a coderef to a subroutine which returns true if the table matches, false if not. The subroutine is passed three arguments: the table id as a scalar string ( e.g. 1.2.3), the table id as an arrayref (e.g. &quot;$oids = [ 1, 2, 3]&quot;), and the column names, as an arrayref (e.g. &quot;$cols = [ 'col1', 'col2' ]&quot;). This option gives the calling routine the ability to make arbitrary selections based upon table id and columns.</p> </dd>
</dl> <p>&quot;cols&quot; may be passed an arrayref containing any combination of the above:</p>

<pre>  cols =&gt; [ 'Snacks01', qr/Snacks\d+/, sub { ... } ]
</pre>
<p>Elements in the array may be preceded by a modifier indicating the action to be taken if the table matches on that element. They are the same as the table id modifiers mentioned above.</p> <dl> 
<dt>colre</dt> 
<dd><b>This is deprecated, and is present for backwards compatibility only.</b> An arrayref containing the regular expressions to match, or a scalar containing a single reqular expression</dd>
</dl>
<p>More than one of these may be used for a single table request. A request may match more than one table. By default a request is used only once (even the &quot;DEFAULT&quot; id match!). Set the &quot;MultiMatch&quot; attribute to enable multiple matches per request.</p>
<p>When attempting to match a table, the following steps are taken:</p>
<dl> 
<dt>1.</dt> 
<dd>The table id is compared to the requests which contain an id match. The first such match is used (in the order given in the passed array).</dd> 
<dt>2.</dt> 
<dd>If no explicit id match is found, column name matches are attempted. The first such match is used (in the order given in the passed array)</dd> 
<dt>3.</dt> 
<dd>If no column name match is found (or there were none requested), the first request which matches an <b>id</b> of &quot;DEFAULT&quot; is used.</dd>
</dl> <h3>Specifying the data callbacks</h3>
<p>Callback functions are specified with the callback attributes &quot;start&quot;, &quot;end&quot;, &quot;hdr&quot;, &quot;row&quot;, and &quot;warn&quot;. They should be set to code references, i.e.</p>

<pre>  %table_req = ( ..., start =&gt; \&amp;start_func, end =&gt; \&amp;end_func )
</pre>
<p>To use methods, specify the object with the &quot;obj&quot; key, and the method names via the callback attributes, which should be set to strings. If you don't specify method names they will default to (you guessed it) &quot;start&quot;, &quot;end&quot;, &quot;hdr&quot;, &quot;row&quot;, and &quot;warn&quot;.</p>

<pre>  $obj = SomeClass-&gt;new();
  # ...
  %table_req_1 = ( ..., obj =&gt; $obj );
  %table_req_2 = ( ..., obj =&gt; $obj, start =&gt; 'start',
                             end =&gt; 'end' );
</pre>
<p>You can also have <b>HTML::TableParser</b> create a new object for you for each table by specifying the &quot;class&quot; attribute. By default the constructor is assumed to be the class <b>new()</b> method; if not, specify it using the &quot;new&quot; attribute:</p>

<pre>  use MyClass;
  %table_req = ( ..., class =&gt; 'MyClass', new =&gt; 'mynew' );
</pre>
<p>To use a function instead of a method for a particular callback, set the callback attribute to a code reference:</p>

<pre>  %table_req = ( ..., obj =&gt; $obj, end =&gt; \&amp;end_func );
</pre>
<p>You don't have to provide all the callbacks. You should not use both &quot;obj&quot; and &quot;class&quot; in the same table request.</p>
<p><b>HTML::TableParser</b> automatically determines if your object or class has one of the required methods. If you wish it <i>not</i> to use a particular method, set it equal to &quot;undef&quot;. For example</p>

<pre>  %table_req = ( ..., obj =&gt; $obj, end =&gt; undef )
</pre>
<p>indicates the object's <b>end</b> method should not be called, even if it exists.</p>
<p>You can specify arbitrary data to be passed to the callback functions via the &quot;udata&quot; attribute:</p>

<pre>  %table_req = ( ..., udata =&gt; \%hash_of_my_special_stuff )
</pre> <h3>Specifying Data cleanup operations</h3>
<p>Data cleanup operations may be specified uniquely for each table. The available keys are &quot;Chomp&quot;, &quot;Decode&quot;, &quot;Trim&quot;. They should be set to a non-zero value if the operation is to be performed.</p> <h3>Other Attributes</h3>
<p>The &quot;MultiMatch&quot; key is used when a request is capable of handling multiple tables in the document. Ordinarily, a request will process a single table only (even &quot;DEFAULT&quot; requests). Set it to a non-zero value to allow the request to handle more than one table.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=HTML-TableParser&gt; or by email to bug-HTML-TableParser@rt.cpan.org &lt;mailto:bug-HTML-TableParser@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/djerius/html-tableparser&gt; and may be cloned from &lt;git://github.com/djerius/html-tableparser.git&gt;</p> <h2>AUTHOR</h2>
<p>Diab Jerius &lt;djerius@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by Smithsonian Astrophysical Observatory.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
