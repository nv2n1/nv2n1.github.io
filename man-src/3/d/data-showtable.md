---
title: "Data::ShowTable(3)"
name: "data-showtable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-showtable/"
description: "ShowTable – routines to display tabular data in several formats."
---

<p>ShowTable – routines to display tabular data in several formats.</p> <h2>USAGE</h2>
<p>&quot;use Data::ShowTable;&quot;</p>
<p><b>ShowTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i> ];</p>
<p><b>ShowDatabases</b> <i>\@dbnames</i>;</p>
<p><b>ShowDatabases</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowTables</b> <i>\@tblnames</i>;</p>
<p><b>ShowTables</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowColumns</b> <i>\@columns</i>, <i>\@col_types</i>, <i>\@col_lengths</i>, <i>\@col_attrs</i>;</p>
<p><b>ShowColumns</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowBoxTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i> ];</p>
<p><b>ShowBoxTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowSimpleTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i>];</p>
<p><b>ShowSimpleTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowHTMLTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i>];</p>
<p><b>ShowHTMLTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p><b>ShowListTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i>];</p>
<p><b>ShowListTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p>&quot;package Data::ShowTable&quot;;</p>
<p><b></b><b>$Show_Mode</b><b></b> = '<i>mode</i>';</p>
<p><b></b><b>$Max_Table_Width</b><b></b> = <i>number</i>;</p>
<p><b></b><b>$Max_List_Width</b><b></b> = <i>number</i>;</p>
<p><b></b><b>$No_Escape</b><b></b> = <i>flag</i>;</p>
<p><b></b><b>%URL_Keys</b><b></b> = { &quot;<i></i><i>$colname</i><i></i>&quot; =&gt; &quot;<i></i><i>$col_URL</i><i></i>&quot;, ... };</p>
<p><b></b><b>@Title_Formats</b><b></b> = ( <i>fmt1_html</i>, &lt;fmt2_html&gt;, ... );</p>
<p><b></b><b>@Data_Formats</b><b></b> = ( <i>fmt1_html</i>, &lt;fmt2_html&gt;, ... );</p>
<p><b>ShowRow</b> <i></i><i>$rewindflag</i><i></i>, <i>\$index</i>, <i></i><i>$col_array_1</i><i></i> [, <i></i><i>$col_array_2</i><i></i>, ...;]</p>
<p><i></i><i>$fmt</i><i></i> = <b>ShowTableValue</b> <i></i><i>$value</i><i></i>, <i></i><i>$type</i><i></i>, <i></i><i>$max_width</i><i></i>, <i></i><i>$width</i><i></i>, <i></i><i>$precision</i><i></i>, <i></i><i>$showmode</i><i></i>;</p>
<p>[<i></i><i>$plaintext</i><i></i> = ] <b>PlainText</b> [<i></i><i>$htmltext</i><i></i>];</p> <h2>DESCRIPTION</h2>
<p>The <b>ShowTable</b> module provides subroutines to display tabular data, typially from a database, in nicely formatted columns, in several formats. Its arguments can either be given in a fixed order, or, as a single, anonymous hash-array.</p>
<p>The output format for any one invocation can be one of four possible styles:</p>
<dl> 
<dt>Box</dt> 
<dd>A tabular format, with the column titles and the entire table surrounded by a &quot;box&quot; of &quot;&quot;+&quot;&quot;, &quot;&quot;-&quot;&quot;, and &quot;&quot;|&quot;&quot; characters. See &quot;ShowBoxTable&quot; for details.</dd> 
<dt>Table</dt> 
<dd>A simple tabular format, with columns automatically aligned, with column titles. See &quot;ShowSimpleTable&quot;.</dd> 
<dt>List</dt> 
<dd>A <i>list</i> style, where columns of data are listed as a <i>name</i>:<i>value</i> pair, one pair per line, with rows being one or more column values, separated by an empty line. See &quot;ShowListTable&quot;.</dd> 
<dt>HTML</dt> 
<dd>The data is output as an HTML <i>TABLE</i>, suitable for display through a <i>Web</i>-client. See &quot;ShowHTMLTable&quot;. Input can either be plain ASCII text, or text with embedded HTML elements, depending upon an argument or global parameter.</dd>
</dl>
<p>The subroutines which perform these displays are listed below.</p> <h2>EXPORTED NAMES</h2>
<p>This module exports the following subroutines:</p>

<pre> ShowDatabases    - show list of databases
 ShowTables       - show list of tables
 ShowColumns      - show table of column info
 ShowTable        - show a table of data
 ShowRow          - show a row from one or more columns
 ShowTableValue   - show a single column's value
 ShowBoxTable     - show a table of data in a box
 ShowListTable    - show a table of data in a list
 ShowSimpleTable  - show a table of data in a simple table
 ShowHTMLTable    - show a table of data using HTML
 PlainText        - convert HTML text into plain text
</pre>
<p>All of these subroutines, and others, are described in detail in the following sections.</p>  <h2>ShowTable</h2>
<p>Format and display the contents of one or more rows of data.</p>
<p>  <b>ShowTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p>  <b>ShowTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i> [, <i></i><i>$max_width</i><i></i> ] [, <i></i><i>$show_mode</i><i></i> ] ];</p>
<p>The <b>ShowTable</b> subroutine displays tabular data aligned in columns, with headers. <b>ShowTable</b> supports four <i>modes</i> of display: <b>Box</b>, <b>Table</b>, <b>List</b>, and <b>HTML</b>. Each mode is described separately below.</p>
<p>The arguments to <b>ShowTable</b> may be given in one of two ways: as a hashed-array, or by a combination of fixed order arguments, and some package-global variable settings. The hash-array parameters correspond to the fixed arguments and the global-parameter settings.</p>
<p>In the list below, both the hash-array parameter name and the fixed-order argument name is given as the value. In the case where there is no fixed-order argument for a given parameter-value pair, then the corresponding global variable name is given.</p>
<dl> 
<dt>&quot;titles&quot; =&gt; <i>\@titles</i></dt> 
<dd>A reference to an array of column names, or titles. If a particular column name is null, then the string &quot;Field_<i>num</i>&quot; is used by default. To have a column have no title, use the empty string.</dd> 
<dt>&quot;types&quot; =&gt; <i>\@types</i></dt> 
<dd>A reference to an array of types, one for each column. These types are passed to the <i>fmt_sub</i> for appropriate formatting. Also, if a column type matches the regexp &quot;&quot;/text|char|string/i&quot;&quot;, then the column alignment will be left-justified, otherwise it will be right-justified.</dd> 
<dt>&quot;widths&quot; =&gt; <i>\@widths</i></dt> 
<dd>A reference to an array of column widths, which may be given as an integer, or as a string of the form: &quot;<i>width</i>.<i>precision</i>&quot;.</dd> 
<dt>&quot;row_sub&quot; =&gt; <i>\&amp;row_sub</i></dt> 
<dd>A reference to a subroutine which successively returns rows of values in an array. It is called for two purposes, each described separately: <p>* To fetch successive rows of data:</p>  <pre>    @row = &amp;$row_sub(0);
    </pre> <p>When given a null, zero, or empty argument, the next row is returned.</p> <p>* To initialize or rewind the data traversal.</p>  <pre>    $rewindable = &amp;$row_sub(1);
    </pre> <p>When invoked with a non-null argument, the subroutine should rewind its row pointer to start at the first row of data. If the data which <i>row_sub</i> is traversing is not rewindable, it must return zero or null. If the data is rewindable, a non-null, non-zero value should be returned.</p> <p>The <i>row_sub</i> must expect to be invoked once with a non-null argument, in order to discover whether or not the data is rewindable. If the data cannot be rewound, <i>row_sub</i> will thereafter only be called with a zero argument.</p> <p>Specifically, <i>row_sub</i> subroutine is used in this manner:</p>  <pre>    $rewindable = &amp;$row_sub(1);
    if ($rewindable) {
        while ((@row = &amp;$row_sub(0)), $#row &gt;= 0) {
            # examine lengths for optimal formatting
        }
        &amp;$row_sub(1);   # rewind
    }
    while ((@row = &amp;$row_sub(0)), $#row &gt;= 0) {
        # format the data
    }
    </pre> <p>The consequence of data that is not rewindable, a reasonably nice table will still be formatted, but it may contain fairly large amounts of whitespace for wide columns.</p> </dd> 
<dt>&quot;fmtsub&quot; =&gt; <i>\&amp;fmt_sub</i></dt> 
<dd>A reference to a subroutine which formats a value, according to its type, width, precision, and the current column width. It is invoked either with a fixed list of arguments, or with a hash-array of parameter and value pairs.  <pre>  $string = &amp;fmt_sub { I&lt;parameter&gt; =&gt; I&lt;value&gt;, ... };
  $string = &amp;fmt_sub($value, $type, $max_width, $width, $precision)
    </pre> <p>If <i>\&amp;fmt_sub</i> is omitted, then a default subroutine, <b>ShowTableValue</b>, will be used, which will use Perl's standard string formatting rules.</p> <p>The arguments to <i>\&amp;fmt_sub</i>, either as values passed in a fixed order, or as part of the parameter value pair, are described in the section on &quot;ShowTableValue below.</p> </dd> 
<dt>&quot;max_width&quot; =&gt; <i>number</i>,</dt> 
<dd>The maximum table width, including the table formatting characters. If not given, defaults to the global variable <b></b><b>$Max_Table_Width</b><b></b>;</dd> 
<dt>&quot;show_mode&quot; =&gt; '<i>mode</i>',</dt> 
<dd>The display mode of the output. One of five strings: 'Box', 'Table', 'Simple', 'List', and 'HTML'.</dd>
</dl> <h2>ShowDatabases</h2>
<p>Show a list of database names.</p>
<p>  <b>ShowDatabases</b> <i>\@dbnames</i>;</p>
<p>  <b>ShowDatabases</b> { 'data' =&gt; <i>\@dbnames</i>, <i>parameter</i> =&gt; <i>value</i>, ...};</p>
<p><b>ShowDatabases</b> is intended to be used to display a list of database names, under the column heading of &quot;Databases&quot;. It is a special case usage of <b>ShowTable</b> (and can thus be passed any parameter suitable for <b>ShowTable</b>.</p>
<p>The argument, <i>\@dbnames</i>, is a reference to an array of strings, used as the values of the single column display.</p> <h2>ShowTables</h2>
<p>Show an array of table names.</p>
<p>  <b>ShowTables</b> <i>\@tblnames</i>;</p>
<p>  <b>ShowTables</b> { 'data' =&gt; <i>\@tblnames</i>, <i>parameter</i> =&gt; <i>value</i>, ...};</p>
<p><b>ShowTables</b> is used to display a list of table names, under the column heading of &quot;Tables&quot;. It is a special case usage of <b>ShowTable</b>, and can be passed any &quot;ShowTable&quot; argument parameter.</p> <h2>ShowColumns</h2>
<p>Display a table of column names, types, and attributes.</p>
<p>  <b>ShowColumns</b> { <i>parameter</i> =&gt; <i>values</i>, ... };</p>
<p>  <b>ShowColumns</b> <i>\@columns</i>, <i>\@col_types</i>, <i>\@col_lengths</i>, <i>\@col_attrs</i>;</p>
<p>The <b>ShowColumns</b> subroutine displays a table of column names, types, lengths, and other attributes in a nicely formatted table. It is a special case usage of <b>ShowTable</b>, and can be passed any argument suitable for &quot;ShowTable&quot;;</p>
<p>The arguments are:</p>
<dl> 
<dt>&quot;columns&quot; = <i>\@columns</i></dt> 
<dd>An array of column names. This provides the value for the first column of the output.</dd> 
<dt>&quot;col_types&quot; = <i>\@col_types</i></dt> 
<dd>An array of column types names. This provides the value for the second column.</dd> 
<dt>&quot;col_lengths&quot; = <i>\@col_lengths</i></dt> 
<dd>An array of maximum lengths for corresponding columns. This provides the value for the third column of the output.</dd> 
<dt>&quot;col_attrs&quot; = <i>\@col_attrs</i></dt> 
<dd>An array of column attributes array references (ie: an array of arrays). The attributes array for the first column are at &quot;<i></i><i>$col_attrs</i><i></i>-\&gt;[0]&quot;. The first attribute of the second column is &quot;<i></i><i>$col_attrs</i><i></i>-\&gt;[1][0]&quot;.</dd>
</dl>
<p>The columns, types, lengths, and attributes are displayed in a table with the column headings: &quot;Column&quot;, &quot;Type&quot;, &quot;Length&quot;, and &quot;Attributes&quot;. This is a special case usage of <b>ShowTable</b>, and can be passed additional arguments suitable for &quot;ShowTable&quot;.</p> <h2>ShowBoxTable</h2>
<p>Show tabular data in a box.</p>
<p>  <b>ShowBoxTable</b> { <i>parameter</i> = <i>value</i>, ... };</p>
<p>  <b>ShowBoxTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i>       [, [ <i>\&amp;fmt_sub</i> ] [, <i></i><i>$max_width</i><i></i> ] ];</p>
<p>The <b>ShowBoxTable</b> displays tabular data in titled columns using a &quot;box&quot; of ASCII graphics, looking something like this:</p>

<pre>        +------------+----------+-----+----------+ 
        | Column1    | Column2  | ... | ColumnN  |
        +------------+----------+-----+----------+
        | Value11    | Value12  | ... | Value 1M |
        | Value21    | Value22  | ... | Value 2M |
        | Value31    | Value32  | ... | Value 3M |
        |  ...       |  ...     | ... |  ...     |
        | ValueN1    | ValueN2  | ... | Value NM |
        +------------+----------+-----+----------+
</pre>
<p>The arguments are the same as with &quot;ShowTable&quot;. If the <i></i><i>@titles</i><i></i> array is empty, the header row is omitted.</p> <h2>ShowSimpleTable</h2>
<p>Display a table of data using a simple table format.</p>
<p>  <b>ShowSimpleTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i>];</p>
<p>  <b>ShowSimpleTable</b> { <i>parameter</i> =&gt; <i>values</i>, ... };</p>
<p>The <b>ShowSimpleTable</b> subroutine formats data into a simple table of aligned columns, in the following example:</p>

<pre>   Column1  Column2  Column3
   -------  -------  -------
   Value1   Value2   Value3
   Value12  Value22  Value32
</pre>
<p>Columns are auto-sized by the data's widths, plus two spaces between columns. Values which are too long for the maximum colulmn width are wrapped within the column.</p> <h2>ShowHTMLTable</h2>
<p>Display a table of data nicely using HTML tables.</p>
<p>  <b>ShowHTMLTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p>  <b>ShowHTMLTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i> [, <i></i><i>$max_width</i><i></i> [, <i>\%URL_Keys</i> [, <i></i><i>$no_escape</i><i></i> [, <i>\@title_formats</i> [, <i>\@data_formats</i> [, <i></i><i>$table_attrs</i><i></i> ] ] ] ] ] ] ];</p>
<p>The <b>ShowHTMLTable</b> displays one or more rows of columns of data using the HTML &quot;\&lt;TABLE\&quot;&gt; feature. In addition to the usual parameter arguments of &quot;ShowTable&quot;, the following parameter arguments are defined:</p>
<dl> 
<dt>&quot;url_keys&quot; =&gt; <i>\%URL_Keys</i>,</dt> 
<dd>This is a hash array of column names (titles) and corresponding base URLs. The values of any column names or indexes occuring as keys in the hash array will be generated as hypertext anchors using the associated <i>printf</i>-like string as the base URL. Either the column name or the column index (beginning with 1) may be used as the hash key. <p>In the string value, these macros can be substituted:</p> <p>&quot;%K&quot; is replaced with the column name.</p> <p>&quot;%V&quot; is replaced with the column value;</p> <p>&quot;%I&quot; is replaced with the column index.</p> <p>For example, if we define the array:</p>  <pre>    $base_url = &quot;http://www.$domain/cgi/lookup?col=%K?val=%V&quot;;
    %url_cols = ('Author' =&gt; $base_url,
                 'Name'   =&gt; $base_url);
    </pre> <p>Then, the values in the &quot;Author&quot; column will be generated with the following HTML text:</p>  <pre>    &lt;A HREF=&quot;http://www.$domain/cgi/lookup?col=Author?val=somevalue&gt;somevalue&lt;/A&gt;
    </pre> <p>and the values in the &quot;Name&quot; column will be generated with the URL:</p>  <pre>    &lt;A HREF=&quot;http://www.$domain/cgi/lookup?col=Name?val=othervalue&gt;othervalue&lt;/A&gt;
    </pre> <p>If this variable is not given, it will default to the global variable &quot;\%URL_Keys&quot;.</p> </dd> 
<dt>&quot;no_escape&quot; =&gt; <i>boolean</i>,</dt> 
<dd>Unless <b></b><b>$no_escape</b><b></b> is set, HTML-escaping is performed on the data values in order to properly display the special HTML formatting characters : '\&lt;', '\&gt;', and '&amp;'. If you wish to display data with embedded HTML text, you must set <b></b><b>$no_escape</b><b></b>. <p>Enabling embedded HTML, turns on certain heuristics which enable the user to more completely define appearance of the table. For instance, any &quot;\&lt;TR\&quot;&gt; tokens found embedded *anywhere* within a row of data will be placed at the front of the row, within the generated &quot;\&lt;TR\&quot;&gt;.</p> <p>Similarly, a row of data containing the &quot;\&lt;THEAD\&quot;&gt; or &quot;\&lt;TFOOT\&quot;&gt; tokens, and their closing counterparts, will begin and end, respectively a table header or footer data.</p> </dd> 
<dt>&quot;title_formats&quot; =&gt; <i>\@title_formats</i>,</dt> 
 
<dt>&quot;tformats&quot; =&gt; <i>\@title_formats</i>,</dt> 
<dd>An array of HTML formatting elements for the column titles, one for each column. Each array element is a list of one or more HTML elements, given as &quot;\&lt;ELEMENT\&quot;&gt; or plainly, &quot;ELEMENT&quot;, and separated by a comma ',', semi-colon ';', or vertical bar '|'. Each given HTML element is prepended to the corresponding column title, in the order given. The corresponding HTML closing elements are appended in the opposite order. <p>For example, if <i>\@title_formats</i> contains the two elements:</p>  <pre>    [ 'FONT SIZE=+2,BOLD', 'FONT COLOR=red,EM' ]
    </pre> <p>then the text output for the title of the first column would be:</p>  <pre>    &lt;FONT SIZE=+2&gt;&lt;BOLD&gt;I&lt;column_1_title&gt;&lt;/BOLD&gt;&lt;/FONT&gt;
    </pre> <p>If &quot;title_formats&quot; is omitted, the global variable <b></b><b>@Title_Formats</b><b></b> is used by default.</p> </dd> 
<dt>&quot;data_formats&quot; =&gt; <i>\@data_formats</i>,</dt> 
 
<dt>&quot;dformats&quot; =&gt; <i>\@data_formats</i>,</dt> 
<dd>Similar to &quot;title_formats&quot;, this array provides HTML formatting for the columns of each row of data. If &quot;data_formats&quot; is omitted or null, then the global variable <b>\@Data_Formats</b> is used by default.</dd> 
<dt>&quot;table_attrs&quot; =&gt; <i></i><i>$table_attrs</i><i></i>,</dt> 
<dd>This variable defines a string of attributes to be inserted within the &quot;\&lt;TABLE\&quot;&gt; token. For example, if the user wishes to have no table border:  <pre>    ShowHTMLTable { 
        ...
        table_attrs =&gt; 'BORDER=0', 
        ...
    };
    </pre> </dd>
</dl> <h2>ShowListTable</h2>
<p>Display a table of data using a list format.</p>
<p>  <b>ShowListTable</b> { <i>parameter</i> =&gt; <i>value</i>, ... };</p>
<p>  <b>ShowListTable</b> <i>\@titles</i>, <i>\@types</i>, <i>\@widths</i>, <i>\&amp;row_sub</i> [, <i>\&amp;fmt_sub</i> [, <i></i><i>$max_width</i><i></i> [, <i></i><i>$wrap_margin</i><i></i> ] ] ];</p>
<p>The arguments for <b>ShowListTable</b> are the same as for &quot;ShowTable&quot;, except for those described next.</p>
<dl> 
<dt>&quot;max_width&quot; = <i>number</i>,</dt> 
 
<dt>&quot;wrap_margin&quot; = <i>number</i>,</dt> 
<dd>Lines are truncated, and wrapped when their length exceeds <i></i><i>$max_width</i><i></i>. Wrapping is done on a word-basis, unless the resulting right margin exceeds <i></i><i>$wrap_margin</i><i></i>, in which case the line is simply truncated at the <i></i><i>$max_width</i><i></i> limit. <p>The <i></i><i>$max_width</i><i></i> variable defaults to <b></b><b>$Max_List_Width</b><b></b>. The <i></i><i>$wrap_margin</i><i></i> defaults to <b></b><b>$List_Wrap_Margin</b><b></b>.</p> </dd>
</dl>
<p>In <i>List</i> mode, columns (called &quot;fields&quot; in List mode) are displayed wth a field name and value pair per line, with records being one or more fields . In other words, the output of a table would look something like this:</p>

<pre>    Field1_1: Value1_1
    Field1_2: Value1_2
    Field1_3: Value1_3
    ...
    Field1-N: Value1_M
    &lt;empty line&gt;
    Field2_1: Value2_1
    Field2_2: Value2_2
    Field2_3: Value2_3
    ...
    Field2_N: Value2_N
    ...
    FieldM_1: ValueM_1
    FieldM_2: ValueM_2
    ...
    FieldM_N: ValueM_N
    &lt;empty line&gt;
    &lt;empty line&gt;
</pre>
<p>Characteristics of <i>List</i> mode:</p>
<ul> <li>two empty lines indicate the end of data.</li> <li>An empty field (column) may be omitted, or may have a label, but no data.</li> <li>A long line can be continue by a null field (column):  <pre>    Field2: blah blah blah
          : blah blah blah
    </pre> </li> <li>On a continuation, the null field is an arbitrary number of leading white space, a colon ':', a single blank or tab, followed by the continued text.</li> <li>Embedded newlines are indicated by the escape mechanism &quot;\n&quot;. Similarly, embedded tabs are indicated with &quot;\t&quot;, returns with &quot;\r&quot;.</li> <li>If the <i></i><i>@titles</i><i></i> array is empty, the field names &quot;&quot;Field_&quot;<i>NN</i>&quot; are used instead.</li>
</ul> <h2>ShowRow</h2>
<p>Fetch rows successively from one or more columns of data.</p>
<p>  <b>ShowRow</b> <i></i><i>$rewindflag</i><i></i>, <i>\$index</i>, <i></i><i>$col_array_1</i><i></i> [, <i></i><i>$col_array_2</i><i></i>, ...;]</p>
<p>The <b>ShowRow</b> subroutine returns a row of data from one or more columns of data. It is designed to be used as a <i>callback</i> routine, within the <b>ShowTable</b> routine. It can be used to select elements from one or more array reference arguments.</p>
<p>If passed two or more array references as arguments, elements of the arrays selected by <i></i><i>$index</i><i></i> are returned as the &quot;row&quot; of data.</p>
<p>If a single array argument is passed, and each element of the array is itself an array, the subarray is returned as the &quot;row&quot; of data.</p>
<p>If the <i></i><i>$rewindflag</i><i></i> flag is set, then the <i></i><i>$index</i><i></i> pointer is reset to zero, and &quot;true&quot; is returned (a scalar 1). This indicates that the data is rewindable to the <b>ShowTable</b> routines.</p>
<p>When the <i></i><i>$rewindflag</i><i></i> is not set, then the current row of data, as determined by <i></i><i>$index</i><i></i> is returned, and <i></i><i>$index</i><i></i> will have been incremented.</p>
<p>An actual invocation (from <b>ShowColumns</b>) is:</p>

<pre>  ShowTable \@titles, \@types, \@lengths, 
      sub { &amp;ShowRow( $_[0], \$current_row, $col_names, $col_types,
                      $col_lengths, \@col_attrs); };
</pre>
<p>In the example above, after each invocation, the <i></i><i>$current_row</i><i></i> argument will have been incremented.</p> <h2>ShowTableValue</h2>
<p>Prepare and return a formatted representation of a value. A value argument, using its corresponding type, effective width, and precision is formatted into a field of a given maximum width.</p>
<p>  <i></i><i>$fmt</i><i></i> = <b>ShowTableValue</b> <i></i><i>$value</i><i></i>, <i></i><i>$type</i><i></i>, <i></i><i>$max_width</i><i></i>, <i></i><i>$width</i><i></i>, <i></i><i>$precision</i><i></i>, <i></i><i>$showmode</i><i></i>;</p>
<dl> 
<dt>&quot;width&quot; =&gt; <i></i><i>$width</i><i></i></dt> 
 
<dt><i></i><i>$width</i><i></i></dt> 
<dd>The width of the current value. If omittied, <i></i><i>$max_width</i><i></i> is assumed.</dd> 
<dt>&quot;precision&quot; =&gt; <i></i><i>$precision</i><i></i></dt> 
 
<dt><i></i><i>$precision</i><i></i></dt> 
<dd>The number of decimal digits; zero is assumed if omittied.</dd> 
<dt>&quot;value&quot; =&gt; <i></i><i>$value</i><i></i></dt> 
 
<dt><i></i><i>$value</i><i></i></dt> 
<dd>The value to be formatted.</dd> 
<dt><i></i><i>$type</i><i></i></dt> 
<dd>The type name of the value; eg: &quot;char&quot;, &quot;varchar&quot;, &quot;int&quot;, etc.</dd> 
<dt>&quot;maxwidth&quot; =&gt; <i></i><i>$max_width</i><i></i></dt> 
 
<dt><i></i><i>$max_width</i><i></i></dt> 
<dd>The maximum width of any value in the current value's column. If <i></i><i>$width</i><i></i> is zero or null, <i></i><i>$max_width</i><i></i> is used by default. <i></i><i>$max_width</i><i></i> is also used as a <i>minimum</i> width, in case <i></i><i>$width</i><i></i> is a smaller value.</dd> 
<dt><i></i><i>$width</i><i></i></dt> 
<dd>The default width of the value, obtained from the width specification of the column in which this value occurs.</dd> 
<dt><i></i><i>$precision</i><i></i></dt> 
<dd>The precision specification, if any, from the column width specification.</dd> 
<dt><i></i><i>$showmode</i><i></i></dt> 
<dd>The mode of the output: one of &quot;table&quot;, &quot;list&quot;, &quot;box&quot;, or &quot;html&quot;. Currently, only the &quot;html&quot; mode is significant: it is used to avoid using HTML tokens as part of the formatted text and length calculations.</dd>
</dl> <h2>PlainText</h2>
<p>  <i></i><i>$plaintext</i><i></i> = <b>&amp;PlainText</b>(<i></i><i>$htmltext</i><i></i>);</p>
<p>  <b>&amp;PlainText</b></p>
<p>This function removes any HTML formatting sequences from the input argument, or from $_ if no argument is given. The resulting plain text is returned as the result.</p> <h2>VARIABLES</h2>
<p>The following variables may be set by the user to affect the display (with the defaults enclosed in square brackets [..]):</p>
<dl> 
<dt><b></b><b>$Show_Mode</b><b></b> [Box]</dt> 
<dd>This is the default display mode when using <b>ShowTable</b>. The environment variable, $ENV{'SHOW_MODE'}, is used when this variable is null or the empty string. The possible values for this variable are: &quot;Box&quot;, &quot;List&quot;, &quot;Table&quot;, and &quot;HTML&quot;. Case is insignificant.</dd> 
<dt><b></b><b>$List_Wrap_Margin</b><b></b> [2]</dt> 
<dd>This variable's value determines how large a margin to keep before wrarpping a long value's display in a column. This value is only used in &quot;List&quot; mode.</dd> 
<dt><b></b><b>$Max_List_Width</b><b></b> [80]</dt> 
<dd>This variable, used in &quot;List&quot; mode, is used to determine how long an output line may be before wrapping it. The environment variable, $ENV{'COLUMNS'}, is used to define this value when it is null.</dd> 
<dt><b></b><b>$Max_Table_Width</b><b></b> ['']</dt> 
<dd>This variable, when set, causes all tables to have their columns scaled such that their total combined width does not exceed this value. When this variable is not set, which is the default case, there is no maximum table width, and no scaling will be done.</dd> 
<dt><b></b><b>$No_Escape</b><b></b> ['']</dt> 
<dd>If set, allows embedded HTML text to be included in the data displayed in an HTML-formatted table. By default, the HTML formatting characters (&quot;&lt;&quot;, &quot;&gt;&quot;, and &quot;&amp;&quot;) occuring in values are escaped.</dd> 
<dt><b></b><b>%URL_Keys</b><b></b></dt> 
<dd>In HTML mode, this variable is used to recognize which columns are to be displayed with a corresponding hypertext anchor. See &quot;ShowHTMLTable&quot; for more details.</dd> 
<dt><b></b><b>@HTML_Elements</b><b></b></dt> 
<dd>An array of HTML elements (as of HTML 3.0) used to recognize and strip for width calculations.</dd> 
<dt><b></b><b>$HTML_Elements</b><b></b></dt> 
<dd>A regular expression string formed from the elements of <b></b><b>@HTML_Elements</b><b></b>.</dd>
</dl>  <h2>get_params</h2>
<p>  my <i></i><i>$args</i><i></i> = <b>&amp;get_params</b> <i>\@argv</i>, <i>\%params</i>, <i>\@arglist</i>;</p>
<p>Given the <i></i><i>@argv</i><i></i> originally passed to the calling sub, and the hash of named parameters as <i></i><i>%params</i><i></i>, and the array of parameter names in the order expected for a pass-by-value invocation, set the values of each of the variables named in <i></i><i>@vars</i><i></i>.</p>
<p>If the only element of the <i></i><i>@argv</i><i></i> is a hash array, then set the variables to the values of their corresponding parameters used as keys to the hash array. If the parameter is not a key of the <i></i><i>%params</i><i></i> hash, and is not a key in the global hash <b></b><b>%ShowTableParams</b><b></b>, then an error is noted.</p>
<p>When <i></i><i>@argv</i><i></i> has multiple elements, or is not a hash array, set each variable, in the order given within <i></i><i>@arglist</i><i></i>, to the values from the <i></i><i>@argv</i><i></i>, setting the variables named by each value in <i></i><i>%params</i><i></i>.</p>
<p>Variables may given either by name or by reference.</p>
<p>The result is a HASH array reference, either corresponding directly to the HASH array passed as the single argument, or one created by associating the resulting variable values to the parameter names associated with the variable names.</p> <h2>html_formats</h2>
<p>  (<i></i><i>$prefixes</i><i></i>,<i></i><i>$suffixes</i><i></i>) = <b>html_formats</b> <i>\@html_formats</i>;</p>
<p>The <b>html_format</b> function takes an array reference of HTML formatting elements <i>\@html_formats</i>, and builds two arrays of strings: the first: <i></i><i>$prefixes</i><i></i>, is an array of prefixes containing the corresponding HTML formatting elements from <i>\@html_formats</i>, and the second, <i></i><i>$suffixes</i><i></i>, containing the appropriate HTML closing elements, in the opposite order.</p>
<p>The result is designed to be used as prefixes and suffixes for the corresponding titles and column values.</p>
<p>The array <i>\@html_formats</i> contains lists of HTML formatting elements, one for each column (either title or data). Each array element is a list of one or more HTML elements, either given in HTML syntax, or as a &quot;plain&quot; name (ie: given as &quot;\&lt;ELEMENT\&quot;&gt; or plainly, &quot;ELEMENT&quot;). Multiple elements are separated by a comma ','.</p>
<p>The resulting array of <i></i><i>$prefixes</i><i></i> contains the corresponding opening elements, in the order given, with the proper HTML element syntax. The resulting array of <i></i><i>$suffixes</i><i></i> contains the closing elements, in the opposite order given, with the proper HTML element syntax.</p>
<p>For example, if <i>\@html_formats</i> contains the two elements:</p>

<pre>    [ 'FONT SIZE=+2,BOLD', 'FONT COLOR=red,EM' ]
</pre>
<p>then the resulting two arrays will be returned as:</p>

<pre>    [ [ '&lt;FONT SIZE=+2&gt;&lt;BOLD&gt;', '&lt;FONT COLOR=red&gt;&lt;EM&gt;' ],
      [ '&lt;/FONT&gt;&lt;/BOLD&gt;',       '&lt;/FONT&gt;&lt;/EM&gt;' ] ]
</pre> <h2>calc_widths</h2>
<p>  (<i></i><i>$num_cols</i><i></i>, <i></i><i>$widths</i><i></i>, <i></i><i>$precision</i><i></i>, <i></i><i>$max_widths</i><i></i>) =   <b>&amp;calc_widths</b>( <i></i><i>$widthspec</i><i></i>, <i></i><i>$titles</i><i></i>, <i></i><i>$rewindable</i><i></i>,       <i></i><i>$row_sub</i><i></i>, <i></i><i>$fmt_sub</i><i></i>, <i></i><i>$types</i><i></i>, <i></i><i>$showmode</i><i></i>,       <i></i><i>$max_width</i><i></i>);</p> <h3><b>DESCRIPTION</b></h3>
<p><b>calc_widths</b> is a generalized subroutine used by all the <b>ShowTable</b> variant subroutines to setup internal variables prior to formatting for display. <b>Calc_widths</b> handles the column width and precision analysis, including scanning the data (if rewindable) for appropriate default values.</p>
<p>The number of columns in the data is returned, as well as three arrays: the declared column widths, the column precision values, and the maximum column widths.</p> <h3><b>RETURN VALUES</b></h3>
<dl> 
<dt><i></i><i>$num_cols</i><i></i></dt> 
<dd>is the number of columns in the data. If the data is not rewindable, this is computed as the maximum of the number of elements in the <i></i><i>$widthspec</i><i></i> array and the number of elements in the <i></i><i>$titles</i><i></i> array. When the data is rewindable, this is the maximum of the number of columns of each row of data.</dd> 
<dt><i></i><i>$widths</i><i></i></dt> 
<dd>is the column widths array ref, without the precision specs (if any). Each column's width value is determined by the original <i></i><i>$widthspec</i><i></i> value and/or the maximum length of the formatted data for the column.</dd> 
<dt><i></i><i>$precision</i><i></i></dt> 
<dd>is the precision component (if any) of the original <i></i><i>$widthspec</i><i></i> array ref. If there was no original precision component from the <i></i><i>$widthspec</i><i></i>, and the data is rewindable, then the data is examined to determine the maximum default precision.</dd> 
<dt><i></i><i>$max_widths</i><i></i></dt> 
<dd>is the ref to the array of maximum widths for the given columns.</dd>
</dl> <h3><b>ARGUMENTS</b></h3>
<dl> 
<dt><i></i><i>$widthspec</i><i></i></dt> 
<dd>A reference to an array of column width (or length) values, each given as an integer, real number, or a string value of &quot;<i>width</i>.<i>precision</i>&quot;. If a value is zero or null, the length of the corresponding formatted data (if rewindable) and column title length are used to determine a reasonable default. <p>If a column's <i>width</i> portion is a positive, non-zero number, then the column will be this wide, regardless of the values lengths of the data in the column.</p> <p>If the column's <i>width</i> portion is given as a negative number, then the positive value is used as a minimum column width, with no limit on the maximum column width. In other words, the column will be at least <i>width</i> characters wide.</p> <p>If the data is not rewindable, and a column's width value is null or zero, then the length of the column title is used. This may cause severe wrapping of data in the column, if the column data lengths are much greater than the column title widths.</p> </dd> 
<dt><i></i><i>$titles</i><i></i></dt> 
<dd>The array ref to the column titles; used to determine the minimum acceptable width, as well as the default number of columns. If the $titles array is empty, then the $widthspec array is used to determine the default number of columns.</dd> 
<dt><i></i><i>$rewindable</i><i></i></dt> 
<dd>A flag indicating whether or not the data being formatted is rewindable. If this is true, a pass over the data will be done in order to calculate the maximum lengths of the actual formatted data, using <i></i><i>$fmt_sub</i><i></i> (below), rather than just rely on the declared column lengths. This allows for optimal column width adjustments (ie: the actual column widths may be less than the declared column widths). <p>If it is not desired to have the column widths dynamically adjusted, then set the <i></i><i>$rewindable</i><i></i> argument to 0, even if the data is rewindable.</p> </dd> 
<dt><i></i><i>$row_sub</i><i></i></dt> 
<dd>The code reference to the subroutine which returns the data; invoked only if <i></i><i>$rewindable</i><i></i> is non-null.</dd> 
<dt><i></i><i>$fmt_sub</i><i></i></dt> 
<dd>The subroutine used to determine the length of the data when formatted; if this is omitted or null, the length of the data is used by default. The <i></i><i>$fmt_sub</i><i></i> is used only when the data is rewindable.</dd> 
<dt><i></i><i>$types</i><i></i></dt> 
<dd>An array reference to the types of each of the value columns; used only when <i></i><i>$fmt_sub</i><i></i> is invoked.</dd> 
<dt><i></i><i>$showmode</i><i></i></dt> 
<dd>A string indicating the mode of the eventual display; one of four strings: &quot;&quot;box&quot;&quot;, &quot;&quot;table&quot;&quot;, &quot;&quot;list&quot;&quot;, and &quot;&quot;html&quot;&quot;. Used to adjust widths for formatting requirements.</dd> 
<dt><i></i><i>$max_width</i><i></i></dt> 
<dd>The maximum width of the table being formatted. If set, and the total sum of the individual columns exceeds this value, the column widths are scaled down uniformly. If not set (null), no column width scaling is done.</dd>
</dl> <h2>putcell</h2>
<p>  <i></i><i>$wrapped</i><i></i> = <b>&amp;putcell</b>( <i>\@cells</i>, <i></i><i>$c</i><i></i>, <i></i><i>$cell_width</i><i></i>, <i>\@prefix</i>, <i>\@suffix</i>, <i></i><i>$wrap_flag</i><i></i> );</p>
<p>Output the contents of an array cell at <i></i><i>$cell</i><i></i>[<i></i><i>$c</i><i></i>], causing text longer than <i></i><i>$cell_width</i><i></i> to be saved for output on subsequent calls. Prefixing the output of each cell's value is a string from the two-element array <i></i><i>@prefix</i><i></i>. Suffixing each cell's value is a string from the two-element array <i></i><i>@suffix</i><i></i>. The first element of either array is selected when <i></i><i>$wrap_flag</i><i></i> is zero or null, or when there is no more text in the current to be output. The second element is selected when <i></i><i>$wrap_flag</i><i></i> is non-zero, and when there is more text in the current cell to be output.</p>
<p>In the case of text longer than <i></i><i>$cell_width</i><i></i>, a non-zero value is returned.</p>
<p>Cells with undefined data are not output, nor are the prefix or suffix strings.</p> <h2>center</h2>
<p>Center a string within a given width.</p>
<p>  <i></i><i>$field</i><i></i> = <b>center</b> <i></i><i>$string</i><i></i>, <i></i><i>$width</i><i></i>;</p> <h2>max</h2>
<p>Compute the maximum value from a list of values.</p>
<p>  <i></i><i>$max</i><i></i> = <b>&amp;max</b>( <i></i><i>@values</i><i></i> );</p> <h2>min</h2>
<p>Compute the minum value from a list of values.</p>
<p>  <i></i><i>$min</i><i></i> = <b>&amp;min</b>( <i></i><i>@values</i><i></i> );</p> <h2>max_length</h2>
<p>Compute the maximum length of a set of strings in an array reference.</p>
<p>  <i></i><i>$maxlength</i><i></i> = <b>&amp;max_length</b>( <i>\@array_ref</i> );</p> <h2>htmltext</h2>
<p>Translate regular text for output into an HTML document. This means certain characters, such as &quot;&amp;&quot;, &quot;&gt;&quot;, and &quot;&lt;&quot; must be escaped.</p>
<p>  <i></i><i>$output</i><i></i> = <b>&amp;htmltext</b>( <i></i><i>$input</i><i></i> [, <i></i><i>$allflag</i><i></i> ] );</p>
<p>If <i></i><i>$allflag</i><i></i> is non-zero, then all characters are escaped. Normally, only the four HTML syntactic break characters are escaped.</p> <h2>out</h2>
<p>Print text followed by a newline.</p>
<p>  <b>out</b> <i></i><i>$fmt</i><i></i> [, <i></i><i>@text</i><i></i> ];</p> <h2>put</h2>
<p>Print text (without a trailing newline).</p>
<p>  <b>out</b> <i></i><i>$fmt</i><i></i> [, <i></i><i>@text</i><i></i> ];</p> <h2>AUTHOR</h2>
<p>Alan K. Stebbens &lt;aks@stebbens.org&gt;</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Embedded HTML is how the user can insert formatting overrides. However, the HTML formatting techniques have not been given much consideration -- feel free to provide constructive feedback.</dd>
</dl>
