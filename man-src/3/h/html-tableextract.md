---
title: "HTML::TableExtract(3)"
name: "html-tableextract"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tableextract/"
description: "HTML::TableExtract – Perl module for extracting the content contained in tables within an HTML document, either as text or encoded element trees."
---

<p>HTML::TableExtract – Perl module for extracting the content contained in tables within an HTML document, either as text or encoded element trees.</p> <h2>SYNOPSIS</h2>
<pre><code> # Matched tables are returned as table objects; tables can be matched
 # using column headers, depth, count within a depth, table tag
 # attributes, or some combination of the four.
 # Example: Using column header information.
 # Assume an HTML document with tables that have "Date", "Price", and
 # "Cost" somewhere in a row. The columns beneath those headings are
 # what you want to extract. They will be returned in the same order as
 # you specified the headers since 'automap' is enabled by default.
 use HTML::TableExtract;
 my $te = HTML::TableExtract-&gt;new( headers =&gt; [qw(Date Price Cost)] );
 $te-&gt;parse($html_string);
 # Examine all matching tables
 foreach my $ts ($te-&gt;tables) {
   print "Table (", join(',', $ts-&gt;coords), "):\n";
   foreach my $row ($ts-&gt;rows) {
      print join(',', @$row), "\n";
   }
 }
 # Shorthand...top level rows() method assumes the first table found in
 # the document if no arguments are supplied.
 foreach my $row ($te-&gt;rows) {
    print join(',', @$row), "\n";
 }
 # Example: Using depth and count information.
 # Every table in the document has a unique depth and count tuple, so
 # when both are specified it is a unique table. Depth and count both
 # begin with 0, so in this case we are looking for a table (depth 2)
 # within a table (depth 1) within a table (depth 0, which is the top
 # level HTML document). In addition, it must be the third (count 2)
 # such instance of a table at that depth.
 my $te = HTML::TableExtract-&gt;new( depth =&gt; 2, count =&gt; 2 );
 $te-&gt;parse_file($html_file);
 foreach my $ts ($te-&gt;tables) {
    print "Table found at ", join(',', $ts-&gt;coords), ":\n";
    foreach my $row ($ts-&gt;rows) {
       print "   ", join(',', @$row), "\n";
    }
 }
 # Example: Using table tag attributes.
 # If multiple attributes are specified, all must be present and equal
 # for match to occur.
 my $te = HTML::TableExtract-&gt;new( attribs =&gt; { border =&gt; 1 } );
 $te-&gt;parse($html_string);
 foreach my $ts ($te-&gt;tables) {
   print "Table with border=1 found at ", join(',', $ts-&gt;coords), ":\n";
   foreach my $row ($ts-&gt;rows) {
      print "   ", join(',', @$row), "\n";
   }
 }
 # Example: Extracting as an HTML::Element tree structure
 # Rather than extracting raw text, the html can be converted into a
 # tree of element objects. The HTML document is composed of
 # HTML::Element objects and the tables are HTML::ElementTable
 # structures. Using this, the contents of tables within a document can
 # be edited in-place.
 use HTML::TableExtract qw(tree);
 my $te = HTML::TableExtract-&gt;new( headers =&gt; qw(Fee Fie Foe Fum) );
 $te-&gt;parse_file($html_file);
 my $table = $te-&gt;first_table_found;
 my $table_tree = $table-&gt;tree;
 $table_tree-&gt;cell(4,4)-&gt;replace_content('Golden Goose');
 my $table_html = $table_tree-&gt;as_HTML;
 my $table_text = $table_tree-&gt;as_text;
 my $document_tree = $te-&gt;tree;
 my $document_html = $document_tree-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>HTML::TableExtract is a subclass of HTML::Parser that serves to extract the information from tables of interest contained within an HTML document. The information from each extracted table is stored in table objects. Tables can be extracted as text, HTML, or HTML::ElementTable structures (for in-place editing or manipulation).</p>
<p>There are currently four constraints available to specify which tables you would like to extract from a document: <i>Headers</i>, <i>Depth</i>, <i>Count</i>, and <i>Attributes</i>.</p>
<p><i>Headers</i>, the most flexible and adaptive of the techniques, involves specifying text in an array that you expect to appear above the data in the tables of interest. Once all headers have been located in a row of that table, all further cells beneath the columns that matched your headers are extracted. All other columns are ignored: think of it as vertical slices through a table. In addition, TableExtract automatically rearranges each row in the same order as the headers you provided. If you would like to disable this, set <i>automap</i> to 0 during object creation, and instead rely on the <b>column_map()</b> method to find out the order in which the headers were found. Furthermore, TableExtract will automatically compensate for cell span issues so that columns are really the same columns as you would visually see in a browser. This behavior can be disabled by setting the <i>gridmap</i> parameter to 0. HTML is stripped from the entire textual content of a cell before header matches are attempted -- unless the <i>keep_html</i> parameter was enabled.</p>
<p><i>Depth</i> and <i>Count</i> are more specific ways to specify tables in relation to one another. <i>Depth</i> represents how deeply a table resides in other tables. The depth of a top-level table in the document is 0. A table within a top-level table has a depth of 1, and so on. Each depth can be thought of as a layer; tables sharing the same depth are on the same layer. Within each of these layers, <i>Count</i> represents the order in which a table was seen at that depth, starting with 0. Providing both a <i>depth</i> and a <i>count</i> will uniquely specify a table within a document.</p>
<p><i>Attributes</i> match based on the attributes of the html &lt;table&gt; tag, for example, border widths or background color.</p>
<p>Each of the <i>Headers</i>, <i>Depth</i>, <i>Count</i>, and <i>Attributes</i> specifications are cumulative in their effect on the overall extraction. For instance, if you specify only a <i>Depth</i>, then you get all tables at that depth (note that these could very well reside in separate higher- level tables throughout the document since depth extends across tables). If you specify only a <i>Count</i>, then the tables at that <i>Count</i> from all depths are returned (i.e., the <i>n</i>th occurrence of a table at each depth). If you only specify <i>Headers</i>, then you get all tables in the document containing those column headers. If you have specified multiple constraints of <i>Headers</i>, <i>Depth</i>, <i>Count</i>, and <i>Attributes</i>, then each constraint has veto power over whether a particular table is extracted.</p>
<p>If no <i>Headers</i>, <i>Depth</i>, <i>Count</i>, or <i>Attributes</i> are specified, then all tables match.</p>
<p>When extracting only text from tables, the text is decoded with HTML::Entities by default; this can be disabled by setting the <i>decode</i> parameter to 0.</p> <h3>Extraction Modes</h3>
<p>The default mode of extraction for HTML::TableExtract is raw text or HTML. In this mode, embedded tables are completely decoupled from one another. In this case, HTML::TableExtract is a subclass of HTML::Parser:</p>

<pre>  use HTML::TableExtract;
</pre>
<p>Alternatively, tables can be extracted as HTML::ElementTable structures, which are in turn embedded in an HTML::Element tree representing the entire HTML document. Embedded tables are not decoupled from one another since this tree structure must be maintained. In this case, HTML::TableExtract is a subclass of HTML::TreeBuilder (itself a subclass of HTML:::Parser):</p>

<pre>  use HTML::TableExtract qw(tree);
</pre>
<p>In either case, the basic interface for HTML::TableExtract and the resulting table objects remains the same -- all that changes is what you can do with the resulting data.</p>
<p>HTML::TableExtract is a subclass of HTML::Parser, and as such inherits all of its basic methods such as &quot;parse()&quot; and &quot;parse_file()&quot;. During scans, &quot;start()&quot;, &quot;end()&quot;, and &quot;text()&quot; are utilized. Feel free to override them, but if you do not eventually invoke them in the SUPER class with some content, results are not guaranteed.</p> <h3>Advice</h3>
<p>The main point of this module was to provide a flexible method of extracting tabular information from HTML documents without relying to heavily on the document layout. For that reason, I suggest using <i>Headers</i> whenever possible -- that way, you are anchoring your extraction on what the document is trying to communicate rather than some feature of the HTML comprising the document (other than the fact that the data is contained in a table).</p> <h2>METHODS</h2>
<p>The following are the top-level methods of the HTML::TableExtract object. Tables that have matched a query are actually returned as separate objects of type HTML::TableExtract::Table. These table objects have their own methods, documented further below.</p> <h3>CONSTRUCTOR</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Return a new HTML::TableExtract object. Valid attributes are:</dd>
</dl> <dl> 
<dt>headers</dt> 
<dd>Passed as an array reference, headers specify strings of interest at the top of columns within targeted tables. They can be either strings or regular expressions (qr//). If they are strings, they will eventually be passed through a non-anchored, case-insensitive regular expression, so regexp special characters are allowed. <p>The table row containing the headers is <b>not</b> returned, unless &quot;keep_headers&quot; was specified or you are extracting into an element tree. In either case the header row can be accessed via the <b>hrow()</b> method from within the table object.</p> <p>Columns that are not beneath one of the provided headers will be ignored unless &quot;slice_columns&quot; was set to 0. Columns will, by default, be rearranged into the same order as the headers you provide (see the <i>automap</i> parameter for more information) <i>unless</i> &quot;slice_columns&quot; is 0.</p> <p>Additionally, by default columns are considered what you would see visually beneath that header when the table is rendered in a browser. See the &quot;gridmap&quot; parameter for more information.</p> <p>HTML within a header is stripped before the match is attempted, unless the &quot;keep_html&quot; parameter was specified and &quot;strip_html_on_match&quot; is false.</p> </dd> 
<dt>depth</dt> 
<dd>Specify how embedded in other tables your tables of interest should be. Top-level tables in the HTML document have a depth of 0, tables within top-level tables have a depth of 1, and so on.</dd> 
<dt>count</dt> 
<dd>Specify which table within each depth you are interested in, beginning with 0.</dd> 
<dt>attribs</dt> 
<dd>Passed as a hash reference, attribs specify attributes of interest within the HTML &lt;table&gt; tag itself.</dd> 
<dt>automap</dt> 
<dd>Automatically applies the ordering reported by <b>column_map()</b> to the rows returned by <b>rows()</b>. This only makes a difference if you have specified <i>Headers</i> and they turn out to be in a different order in the table than what you specified. Automap will rearrange the columns in the same order as the headers appear. To get the original ordering, you will need to take another slice of each row using <b>column_map()</b>. <i>automap</i> is enabled by default.</dd> 
<dt>slice_columns</dt> 
<dd>Enabled by default, this option controls whether vertical slices are returned from under headers that match. When disabled, all columns of the matching table are retained, regardles of whether they had a matching header above them. Disabling this also disables &quot;automap&quot;.</dd> 
<dt>keep_headers</dt> 
<dd>Disabled by default, and only applicable when header constraints have been specified, &quot;keep_headers&quot; will retain the matching header row as the first row of table data when enabled. This option has no effect if extracting into an element tree structure. In any case, the header row is accessible from the table method &quot;hrow()&quot;.</dd> 
<dt>gridmap</dt> 
<dd>Controls whether the table contents are returned as a grid or a tree. ROWSPAN and COLSPAN issues are compensated for, and columns really are columns. Empty phantom cells are created where they would have been obscured by ROWSPAN or COLSPAN settings. This really becomes an issue when extracting columns beneath headers. Enabled by default.</dd> 
<dt>subtables</dt> 
<dd>Extract all tables embedded within matched tables.</dd> 
<dt>decode</dt> 
<dd>Automatically decode retrieved text with <b>HTML::Entities::decode_entities()</b>. Enabled by default. Has no effect if &quot;keep_html&quot; was specified or if extracting into an element tree structure.</dd> 
<dt>br_translate</dt> 
<dd>Translate &lt;br&gt; tags into newlines. Sometimes the remaining text can be hard to parse if the &lt;br&gt; tag is simply dropped. Enabled by default. Has no effect if <i>keep_html</i> is enabled or if extracting into an element tree structure.</dd> 
<dt>keep_html</dt> 
<dd>Return the raw HTML contained in the cell, rather than just the visible text. Embedded tables are <b>not</b> retained in the HTML extracted from a cell. Patterns for header matches must take into account HTML in the string if this option is enabled. This option has no effect if extracting into an elment tree structure.</dd> 
<dt>strip_html_on_match</dt> 
<dd>When &quot;keep_html&quot; is enabled, HTML is stripped by default during attempts at matching header strings (so if &quot;strip_html_on_match&quot; is not enabled and &quot;keep_html&quot; is, you would have to include potential HTML tags in the regexp for header matches). Stripped header tags are replaced with an empty string, e.g. 'hot d&lt;em&gt;og&lt;/em&gt;' would become 'hot dog' before attempting a match.</dd> 
<dt>error_handle</dt> 
<dd>Filehandle where error messages are printed. STDERR by default.</dd> 
<dt>debug</dt> 
<dd>Prints some debugging information to STDERR, more for higher values. If &quot;error_handle&quot; was provided, messages are printed there rather than STDERR.</dd>
</dl>  <h3>REGULAR METHODS</h3>
<p>The following methods are invoked directly from an HTML::TableExtract object.</p>
<dl> 
<dt><b>depths()</b></dt> 
<dd>Returns all depths that contained matched tables in the document.</dd> 
<dt>counts($depth)</dt> 
<dd>For a particular depth, returns all counts that contained matched tables.</dd> 
<dt>table($depth, $count)</dt> 
<dd>For a particular depth and count, return the table object for the table found, if any.</dd> 
<dt><b>tables()</b></dt> 
<dd>Return table objects for all tables that matched. Returns an empty list if no tables matched.</dd> 
<dt><b>first_table_found()</b></dt> 
<dd>Return the table state object for the first table matched in the document. Returns undef if no tables were matched.</dd> 
<dt><b>current_table()</b></dt> 
<dd>Returns the current table object while parsing the HTML. Only useful if you're messing around with overriding HTML::Parser methods.</dd> 
<dt><b>tree()</b></dt> 
<dd>If the module was invoked in tree extraction mode, returns a reference to the top node of the HTML::Element tree structure for the entire document (which includes, ultimately, all tables within the document).</dd> 
<dt>tables_report([$show_content, $col_sep])</dt> 
<dd>Return a string summarizing extracted tables, along with their depth and count. Optionally takes a $show_content flag which will dump the extracted contents of each table as well with columns separated by $col_sep. Default $col_sep is ':'.</dd> 
<dt>tables_dump([$show_content, $col_sep])</dt> 
<dd>Same as &quot;tables_report()&quot; except dump the information to STDOUT.</dd> 
<dt>start</dt> 
 
<dt>end</dt> 
 
<dt>text</dt> 
<dd>These are the hooks into HTML::Parser. If you want to subclass this module and have things work, you must at some point call these with content.</dd>
</dl> <h3>DEPRECATED METHODS</h3>
<p>Tables used to be called 'table states'. Accordingly, the following methods still work but have been deprecated:</p>
<dl> 
<dt><b>table_state()</b></dt> 
<dd>Is now <b>table()</b></dd> 
<dt><b>table_states()</b></dt> 
<dd>Is now <b>tables()</b></dd> 
<dt><b>first_table_state_found()</b></dt> 
<dd>Is now <b>first_table_found()</b></dd>
</dl> <h3>TABLE METHODS</h3>
<p>The following methods are invoked from an HTML::TableExtract::Table object, such as those returned from the &quot;tables()&quot; method.</p>
<dl> 
<dt><b>rows()</b></dt> 
<dd>Return all rows within a matched table. Each row returned is a reference to an array containing the text, HTML, or reference to the HTML::Element object of each cell depending the mode of extraction. Tables with rowspan or colspan attributes will have some cells containing undef. Returns a list or a reference to an array depending on context.</dd> 
<dt><b>columns()</b></dt> 
<dd>Return all columns within a matched table. Each column returned is a reference to an array containing the text, HTML, or reference to HTML::Element object of each cell depending on the mode of extraction. Tables with rowspan or colspan attributes will have some cells containing undef.</dd> 
<dt>row($row)</dt> 
<dd>Return a particular row from within a matched table either as a list or an array reference, depending on context.</dd> 
<dt>column($col)</dt> 
<dd>Return a particular column from within a matched table as a list or an array reference, depending on context.</dd> 
<dt>cell($row,$col)</dt> 
<dd>Return a particular item from within a matched table, whether it be the text, HTML, or reference to the HTML::Element object of that cell, depending on the mode of extraction. If the cell was covered due to rowspan or colspan effects, will return undef.</dd> 
<dt>space($row,$col)</dt> 
<dd>The same as <b>cell()</b>, except in cases where the given coordinates were covered due to rowspan or colspan issues, in which case the content of the covering cell is returned rather than undef.</dd> 
<dt><b>depth()</b></dt> 
<dd>Return the depth at which this table was found.</dd> 
<dt><b>count()</b></dt> 
<dd>Return the count for this table within the depth it was found.</dd> 
<dt><b>coords()</b></dt> 
<dd>Return depth and count in a list.</dd> 
<dt><b>tree()</b></dt> 
<dd>If the module was invoked in tree extraction mode, this accessor provides a reference to the HTML::ElementTable structure encompassing the table.</dd> 
<dt><b>hrow()</b></dt> 
<dd>Returns the header row as a list when headers were specified as a constraint. If &quot;keep_headers&quot; was specified initially, this is equivalent to the first row returned by the &quot;rows()&quot; method.</dd> 
<dt><b>column_map()</b></dt> 
<dd>Return the order (via indices) in which the provided headers were found. These indices can be used as slices on rows to either order the rows in the same order as headers or restore the rows to their natural order, depending on whether the rows have been pre-adjusted using the <i>automap</i> parameter.</dd> 
<dt><b>lineage()</b></dt> 
<dd>Returns the path of matched tables that led to matching this table. The path is a list of array refs containing depth, count, row, and column values for each ancestor table involved. Note that corresponding table objects will not exist for ancestral tables that did not match specified constraints.</dd>
</dl> <h2>NOTES ON TREE EXTRACTION MODE</h2>
<p>As mentioned above, HTML::TableExtract can be invoked in 'tree' mode where the resulting HTML and extracted tables are encoded in HTML::Element tree structures:</p>

<pre>  use HTML::TableExtract 'tree';
</pre>
<p>There are a number of things to take note of while using this mode. The entire HTML document is encoded into an HTML::Element tree. Each table is part of this structure, but nevertheless is tracked separately via an HTML::ElementTable structure, which is a specialized form of HTML::Element tree.</p>
<p>The HTML::ElementTable objects are accessible by invoking the <b>tree()</b> method from within each table object returned by HTML::TableExtract. The HTML::ElementTable objects have their own <b>row()</b>, <b>col()</b>, and <b>cell()</b> methods (among others). These are not to be confused with the <b>row()</b> and <b>column()</b> methods provided by the HTML::TableExtract::Table objects.</p>
<p>For example, the <b>row()</b> method from HTML::ElementTable will provide a reference to a 'glob' of all the elements in that row. Actions (such as setting attributes) performed on that row reference will affect all elements within that row. On the other hand, the <b>row()</b> method from the HTML::TableExtract::Table object will return an array (either by reference or list, depending on context) of the contents of each cell within the row. In tree mode, the content is represented by individual references to each cell -- these are references to the same HTML::Element objects that reside in the HTML::Element tree.</p>
<p>The <b>cell()</b> methods provided in both cases will therefore return references to the same object. The exception to this is when a 'cell' in the table grid was originally 'covered' due to rowspan or colspan issues -- in this case the cell content will be undef. Likewise, the <b>row()</b> or <b>column()</b> methods from HTML::TableExtract::Table objects will return arrays potentially containing a mixture of object references and undefs. If you're going to be doing lots of manipulation of the table elements, it might be more efficient to access them via the methods provided by the HTML::ElementTable object instead. See HTML::ElementTable for more information on how to manipulate those objects.</p>
<p>An alternative to the <b>cell()</b> method in HTML::TableExtract::Table is the <b>space()</b> method. It is largely similar to <b>cell()</b>, except when given coordinates of a cell that was covered due to rowspan or colspan effects, it will return the contents of the cell that was covering that space rather than undef. So if, for example, cell (0,0) had a rowspan of 2 and colspan of 2, cell(1,1) would return undef and space(1,1) would return the same content as cell(0,0) or space(0,0).</p> <h2>REQUIRES</h2>
<p><b>HTML::Parser</b>(3), <b>HTML::Entities</b>(3)</p> <h2>OPTIONALLY REQUIRES</h2>
<p><b>HTML::TreeBuilder</b>(3), <b>HTML::ElementTable</b>(3)</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2017 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>HTML::Parser</b>(3), <b>HTML::TreeBuilder</b>(3), <b>HTML::ElementTable</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
