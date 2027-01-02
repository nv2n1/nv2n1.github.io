---
title: "showtable(1)"
name: "showtable"
section: "1"
letter: "s"
url: "/docs/linux/man/1-showtable/"
description: "showtable – Show data in nicely formatted columns"
---

<p>showtable – Show data in nicely formatted columns</p> <h2>USAGE</h2>
<p><b>showtable</b> [-<i>options</i>] [<i>file</i>]</p> <h2>DESCRIPTION</h2>
<p><b>Showtable</b> reads an input data stream and displays it in a nicely formatted listing, with exact formatting depending upon the options. The input stream, <i>file</i> or &quot;STDIN&quot; by default should consist of data separated by tabs or the defined <i>separator</i> character (see <b>-d</b>).</p>
<p>The actual output formatting is peformed by the <b>ShowTable</b> module.</p> <h2>OPTIONS</h2>
<p>There are two general sets of options: those which help determine the format of the input, and those which determine the format of the output.</p> <h3><b>Options affecting input</b></h3>
<dl> 
<dt><b>-break=</b><i>str</i></dt> 
<dd>Set the inter-column break string to &quot;<i>str</i>&quot;. The default is a tab (&quot;&quot;\t&quot;&quot;). If <b>-strip</b> is also given, blanks surrounding the break string will also be ignored.</dd> 
<dt><b>-d</b><i>str</i></dt> 
<dd>This is the same as &quot;-break=&quot;<i>str</i>.</dd> 
<dt><b>-nod(ashes)</b></dt> 
<dd>Do not ignore lines of separators, such as dashes, equal signs, or underlines. If <b>-nodashes</b> is given, and these lines do occur in the stream, they will be treated as normal data.</dd> 
<dt><b>-ti(tles)[=</b><i>NN</i><b>]</b></dt> 
<dd>Treat the first <i>NN</i> rows of data as column titles; multiple words in the column titles may wrap vertically. If <i>NN</i> is omitted, it defaults to 1. No <b>-titles</b> option is the same as <b>-titles=0</b>.</dd> 
<dt><b>-in(put)=</b><i>type</i></dt> 
<dd>Set the input type as <i>type</i>, which can be one of: <i>box</i>, <i>list</i>, <i>table</i>, or <i>simple</i>. A <i>simple</i>-type table is the same as a <i>table</i>-type, but no wrapping characters are recognized.</dd> 
<dt><b>-s(trip)</b></dt> 
<dd>Strip blanks from around the column values.</dd> 
<dt><b>-nos(trip)</b></dt> 
<dd>Do not strip blanks from the input. Useful if there is formatted or aligned data within a boxed table.</dd>
</dl> <h3><b>Options affecting output</b></h3>
<dl> 
<dt><b>-t(able)</b></dt> 
<dd>Use a <i>table</i> format for output, with wrapping of column values longer than the given or determined column widths. See Data::ShowTable for more details.</dd> 
<dt><b>-si(mple)</b></dt> 
<dd>Use a simple table format, without any wrapping of column values. See Data::ShowTable for more details.</dd> 
<dt><b>-l(ist)</b></dt> 
<dd>Use a list style format. See Data::ShowTable for more details.</dd> 
<dt><b>-b(ox)</b></dt> 
<dd>Use a &quot;boxed&quot; style table. See Data::ShowTable for more details.</dd> 
<dt><b>-ht(ml)</b></dt> 
<dd>Use HTML-formating. See Data::ShowTable for more details.</dd> 
<dt><b>-ti(tles)=</b><i>name1</i><b>,</b><i>name2</i><b>,...,</b><i>nameN</i></dt> 
<dd>Define the column names explicitly. This is useful for naming columns of data from &quot;STDIN&quot;, when <b>showtable</b> is being used as a filter. The first column name, <i>name1</i>, cannot begin with a digit. This option allows any column titles obtained from the input to be overridden.</dd> 
<dt><b>-noh(eaders)</b></dt> 
<dd>Do not output any headers on the tables; <b>-titles=0</b> implies this option.</dd> 
<dt><b>-f</b><i>n1</i>[,<i>n2</i>, ..., <i>nN</i>]</dt> 
<dd>Select fields numbered <i>n1</i>, <i>n2</i>, etc., to display. Each <i>nN</i> is a field index, or a range of indexes in the form: &quot;N&quot;-&quot;M&quot; The default is to show all the fields in each row. Fields are numbered from 1. An example: to show the first, and three through five fields of the &quot;/etc/passwd&quot; file:  <pre>    showtable -d: -f1,2-5 /etc/passwd
    </pre> </dd> 
<dt><b>-fields</b>=<i>fname1</i>[,<i>fname2</i>, ..., <i>fnameN</i>]</dt> 
<dd>Select the named fields to display. The field names must be available, either through the data stream, or by using the <b>-titles</b> option. The field names given must match the existing field names <i>exactly</i>. <p>Using the file &quot;/etc/passwd&quot; for another example: to show the same first two fields, by name:</p>  <pre>    showtable -d: -titles=Login,UID -fields=Login,UID /etc/passwd
    </pre> </dd> 
<dt><b>-w(idth)</b>=<i>num</i></dt> 
<dd>Set the maximum table width. This value is applied to the variable Data::Showtable::Max_Table_Width. When the total width of all columns to be displayed exceeds this value, all column widths are scaled uniformly. <p>If <b>-width</b> is not given, then for all output but <b>-html</b>, the default value is either &quot;&quot;COLUMNS&quot;&quot;, if defined, or 80, if not. Whith <b>-html</b> mode, there is no default value for <b>-width</b>; in other words, there is no limit to the width.</p> </dd> 
<dt><b>-cw(idths)</b>=<i>w1</i>[,<i>w2</i>,...,<i>wN</i>]</dt> 
<dd>Set individual column widths to the specified values. Empty column widths imply no maximum width. If the <b>-width</b> option is also given, then the <b>-cwidth</b> column widths can also be given as fractions or percentages. <p>Example: To set the maximum width of the third column to 20 characters:</p>  <pre>    -cw=,,20
    </pre> </dd>
</dl> <h3><b>HTML-only options</b> (the usage of which implies <b>-html</b>)</h3>
<dl> 
<dt><b>-noe(scape)</b></dt> 
<dd>Do not perform HTML escape sequences on the data; this allows embedded HTML text in the data to be displayed properly with the <b>-html</b> option.</dd> 
<dt><b>-attributes</b>='<i>attr1</i> <i>attr2</i> ...'</dt> 
<dd>Declare the table attributes, which are inserted into the &quot;TABLE&quot; token. For example, the option:  <pre>    -attributes='BORDER=0 CELLSPACING=2 CELLPADDING=4'
    </pre> <p>would cause the following HTML:</p>  <pre>    &lt;TABLE BORDER=0 CELLSPACING=2 CELLPADDING=4&gt;
    </pre> <p>The default table attributes are:</p>  <pre>    &lt;TABLE BORDER=1 CELLSPACING=1 CELLPADDING=1&gt;
    </pre> </dd> 
<dt><b>-t(itle)_f(ormats)</b>=<i>fmt1</i>;<i>fmt2</i>;...;<i>fmtN</i></dt> 
<dd>Set the HTML formats for the column titles. The <b>-title_formats</b> (or just <b>-tf</b>) can be given multiple times, for each column, or formats for multiple columns can be given on the same option separated by semi-colons &quot;&quot;;&quot;&quot;. <p>Each <i>fmtN</i> can itself be multiple HTML items, separated by commas. Each HTML element can be given either as an HTML token (eg: &quot;&quot;\&lt;BOLD\&quot;&gt;&quot;), or as a plain name (eg: &quot;&quot;BOLD&quot;&quot;).</p> <p>For example, here is a title format specification for three columns, where the first column title should be bold italic, the second italic, and the third italic in a smaller font:</p>  <pre>        -tf='BOLD,I;I;&lt;FONT SIZE=-2&gt;,I'
    </pre> </dd> 
<dt><b>-d(ata)_f(formats)</b>=<i>fmt1</i>;<i>fmt2</i>;...;<i>fmtN</i></dt> 
<dd>The same as <b>-title_formats</b> but applies to the column data.</dd> 
<dt><b>-url(s)=</b><b><i>col1</i></b><b>=</b><b><i>url1</i></b><b>,</b><b><i>col2</i></b><b>=</b><b><i>url2</i></b><b>,...</b></dt> 
<dd>Define a mapping from column names, or indexes, to URLs to be inserted as &lt;A HREF's&gt; around the values for the named columns. Each <i>colN</i> is a column name or index, and each <i>urlN</i> is a string representing the URL to be inserted for the given column. <p>The URL text may contain these substitution strings:</p> <p><b></b><b>%K</b><b></b> - will be substituted with the current column name (or <i>key</i>).</p> <p><b></b><b>%V</b><b></b> - will be substituted with the current column value.</p> <p>Multiple <b>-url</b> options may be given, if desired, rather than creating one long argument for a single <b>-url</b>. For example:</p>  <pre>    showtable   -d: -f1,6 -titles=Login,Homedir \
                -url='Login=mailto:%V' \
                -url='HomeDir=file:%V' \
                /etc/passwd
    </pre> </dd>
</dl> <h3><b>Other options</b></h3>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display some help to the user and quit.</dd>
</dl> <h3><b>Boxed Input</b></h3>
<p>If the input type is <i>box</i>, then vertical and horizontal box characters are removed from the input stream, and blanks surrounding the vertical box characters are removed. The vertical box characters (column separaters) are &quot;&quot;|&quot;&quot; or &quot;&quot;:&quot;&quot;. The The horizontal box characters are &quot;&quot;+&quot;&quot; and &quot;&quot;-&quot;&quot;.</p>
<p>Morever, data wrapped within a column is recognized and parsed as one column value, by recognizing the presence of a <i>wrapping prefix</i> or <i>wrapping suffix</i> character. Currently, the wrapping prefix character is &quot;&lt;&quot;, and the wrapping suffix character is &quot;&gt;&quot;.</p>
<p>An example of data wrapped within a column is given here. The table below has just two <i>logical</i> rows of data; with both rows having data wrapped into multiple <i>physical</i> rows.</p>

<pre>        +---------+---------+---------+
        |  Col 1  |  Col 2  |  Col 3  |
        +---------+---------+---------+
        | This is&gt;| Another&gt;| Row 1,3&gt;|
        |&lt; a cont&gt;|&lt; value. |&lt;is also&gt;|
        |&lt;inued  &gt;|         |&lt;long.   |
        |&lt;value.  |         |         |
        |This is &gt;| Item2-2 | Item2-3 |
        +---------+---------+---------+
</pre> <h3><b>List Format</b></h3>
<p>When using the <b>-list</b> or <b>-input=list</b> options, either, or both, the input and output may be in a &quot;list&quot; format, which is implemented using the following syntax:</p>

<pre>        r1c1_name: r1c1_value
        r1c2_name: r1c2_value
        ...
        r1cN_name: r1cN_value
        r2c1_name: r2c1_value
        r2c2_name: r2c2_value
                 : r2c2_value_continued
        ...
        r2cN_name: r2cN_value
        rMc1_name: rMc1_value
        rMc2_name: rMc2_value
        ...
        rMcN_name: rMcN_value
</pre>
<p>Each <i>row</i> of data consists of one or more <i>columns</i>, and ends with a blank line.</p>
<p>Each <i>column</i> consists of a <i>column name</i>, followed by a colon &quot;:&quot;, followed by an optional, single space or tab, followed by the <i>column value</i>, on the same line.</p>
<p>Continuation lines of the previous column value consist of one or more space or tab characters, a colon &quot;:&quot;, one optional, single space or tab, followed by the continuation value. In the example above, The second column value of the second row was continued.</p> <h3><b>HTML Input with HTML Output</b></h3>
<p>When using <b>-html</b> on data already containing HTML-formatted text, the <b>-noescape</b> option should be used. By default, all input text is assumed <i>not</i> to be HTML-formatted, and is escaped allowing embedded &quot;&lt;&quot;, &quot;&gt;&quot; characters, if any, to be displayed correctly.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>Data::ShowTable</b> module</dt> 
<dd>Performs the actual output formatting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Alan K. Stebbens <i>aks@stebbens.org</i></p> <h2>BUGS</h2>
<ul> <li>Currently, the box formatting characters are not configurable: '+' for the corners; '-' and '|' for the tops and sides, respectively. In an ideal world, these things would be configurable.</li> <li>The continuation prefix and suffix characters, '&lt;' and '&gt;', respectively, are also not configurable:</li> <li>When reading <i>table</i> input, any data ending with &quot;&gt;&quot; will be considered to be continued by the next row of data. To avoid this, use <b>-input=simple</b>.</li> <li>When selecting noncontiguous fields (ie: <b>-f1,4</b>&gt;) without field names, the default field names will be consecutively numbered from 1, which is counter-intuitive to the original selection. To avoid this, name the fields using the <b>-title=...</b> option.</li>
</ul>
