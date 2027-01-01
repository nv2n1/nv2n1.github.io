---
title: "csv(3)"
name: "csv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csv/"
description: "csv – Procedures to handle CSV data."
---

<p>csv – Procedures to handle CSV data.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require csv ?0.8.1?</p><p>::csv::iscomplete data</p><p>::csv::join values ?sepChar? ?delChar? ?delMode?</p><p>::csv::joinlist values ?sepChar? ?delChar? ?delMode?</p><p>::csv::joinmatrix matrix ?sepChar? ?delChar? ?delMode?</p><p>::csv::read2matrix ?-alternate? chan m {sepChar ,} {expand none}</p><p>::csv::read2queue ?-alternate? chan q {sepChar ,}</p><p>::csv::report cmd matrix ?chan?</p><p>::csv::split ?-alternate? line ?sepChar? ?delChar?</p><p>::csv::split2matrix ?-alternate? m line {sepChar ,} {expand none}</p><p>::csv::split2queue ?-alternate? q line {sepChar ,}</p><p>::csv::writematrix m chan ?sepChar? ?delChar?</p><p>::csv::writequeue q chan ?sepChar? ?delChar?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>csv</b> package provides commands to manipulate information in CSV <b>FORMAT</b> (CSV = Comma Separated Values).</p> <h2>COMMANDS</h2>
<p>The following commands are available:</p>
<dl> 
<dt><b>::csv::iscomplete</b> <i>data</i></dt> 
<dd>A predicate checking if the argument <i>data</i> is a complete csv record. The result is a boolean flag indicating the completeness of the data. The result is true if the data is complete.</dd> 
<dt><b>::csv::join</b> <i>values</i> ?<i>sepChar</i>? ?<i>delChar</i>? ?<i>delMode</i>?</dt> 
<dd>Takes a list of values and returns a string in CSV format containing these values. The separator character can be defined by the caller, but this is optional. The default is &quot;,&quot;. The quoting aka delimiting character can be defined by the caller, but this is optional. The default is '&quot;'. By default the quoting mode <i>delMode</i> is &quot;auto&quot;, surrounding values with <i>delChar</i> only when needed. When set to &quot;always&quot; however, values are always surrounded by the <i>delChar</i> instead.</dd> 
<dt><b>::csv::joinlist</b> <i>values</i> ?<i>sepChar</i>? ?<i>delChar</i>? ?<i>delMode</i>?</dt> 
<dd>Takes a list of lists of values and returns a string in CSV format containing these values. The separator character can be defined by the caller, but this is optional. The default is &quot;,&quot;. The quoting character can be defined by the caller, but this is optional. The default is '&quot;'. By default the quoting mode <i>delMode</i> is &quot;auto&quot;, surrounding values with <i>delChar</i> only when needed. When set to &quot;always&quot; however, values are always surrounded by the <i>delChar</i> instead. Each element of the outer list is considered a record, these are separated by newlines in the result. The elements of each record are formatted as usual (via <b>::csv::join</b>).</dd> 
<dt><b>::csv::joinmatrix</b> <i>matrix</i> ?<i>sepChar</i>? ?<i>delChar</i>? ?<i>delMode</i>?</dt> 
<dd>Takes a <i>matrix</i> object following the API specified for the struct::matrix package and returns a string in CSV format containing these values. The separator character can be defined by the caller, but this is optional. The default is &quot;,&quot;. The quoting character can be defined by the caller, but this is optional. The default is ´&quot;'. By default the quoting mode <i>delMode</i> is &quot;auto&quot;, surrounding values with <i>delChar</i> only when needed. When set to &quot;always&quot; however, values are always surrounded by the <i>delChar</i> instead. Each row of the matrix is considered a record, these are separated by newlines in the result. The elements of each record are formatted as usual (via <b>::csv::join</b>).</dd> 
<dt><b>::csv::read2matrix</b> ?<b>-alternate</b>? <i>chan m</i> {<i>sepChar</i> ,} {<i>expand</i> none}</dt> 
<dd>A wrapper around <b>::csv::split2matrix</b> (see below) reading CSV-formatted lines from the specified channel (until EOF) and adding them to the given matrix. For an explanation of the <i>expand</i> argument see <b>::csv::split2matrix</b>.</dd> 
<dt><b>::csv::read2queue</b> ?<b>-alternate</b>? <i>chan q</i> {<i>sepChar</i> ,}</dt> 
<dd>A wrapper around <b>::csv::split2queue</b> (see below) reading CSV-formatted lines from the specified channel (until EOF) and adding them to the given queue.</dd> 
<dt><b>::csv::report</b> <i>cmd matrix</i> ?<i>chan</i>?</dt> 
<dd>A report command which can be used by the matrix methods <b>format 2string</b> and <b>format 2chan</b>. For the latter this command delegates the work to <b>::csv::writematrix</b>. <i>cmd</i> is expected to be either <b>printmatrix</b> or <b>printmatrix2channel</b>. The channel argument, <i>chan</i>, has to be present for the latter and must not be present for the first.</dd> 
<dt><b>::csv::split</b> ?<b>-alternate</b>? <i>line</i> ?<i>sepChar</i>? ?<i>delChar</i>?</dt> 
<dd>converts a <i>line</i> in CSV format into a list of the values contained in the line. The character used to separate the values from each other can be defined by the caller, via <i>sepChar</i>, but this is optional. The default is &quot;,&quot;. The quoting character can be defined by the caller, but this is optional. The default is '&quot;'. <p>If the option <b>-alternate</b> is specified a slightly different syntax is used to parse the input. This syntax is explained below, in the section <b>FORMAT</b>.</p> </dd> 
<dt><b>::csv::split2matrix</b> ?<b>-alternate</b>? <i>m line</i> {<i>sepChar</i> ,} {<i>expand</i> none}</dt> 
<dd>The same as <b>::csv::split</b>, but appends the resulting list as a new row to the matrix <i>m</i>, using the method <b>add row</b>. The expansion mode specified via <i>expand</i> determines how the command handles a matrix with less columns than contained in <i>line</i>. The allowed modes are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>This is the default mode. In this mode it is the responsibility of the caller to ensure that the matrix has enough columns to contain the full line. If there are not enough columns the list of values is silently truncated at the end to fit.</dd> 
<dt><b>empty</b></dt> 
<dd>In this mode the command expands an empty matrix to hold all columns of the specified line, but goes no further. The overall effect is that the first of a series of lines determines the number of columns in the matrix and all following lines are truncated to that size, as if mode <b>none</b> was set.</dd> 
<dt><b>auto</b></dt> 
<dd>In this mode the command expands the matrix as needed to hold all columns contained in <i>line</i>. The overall effect is that after adding a series of lines the matrix will have enough columns to hold all columns of the longest line encountered so far.</dd>
</dl> <dl> 
<dt><b>::csv::split2queue</b> ?<b>-alternate</b>? <i>q line</i> {<i>sepChar</i> ,}</dt> 
<dd>The same as <b>::csv::split</b>, but appending the resulting list as a single item to the queue <i>q</i>, using the method <b>put</b>.</dd> 
<dt><b>::csv::writematrix</b> <i>m chan</i> ?<i>sepChar</i>? ?<i>delChar</i>?</dt> 
<dd>A wrapper around <b>::csv::join</b> taking all rows in the matrix <i>m</i> and writing them CSV formatted into the channel <i>chan</i>.</dd> 
<dt><b>::csv::writequeue</b> <i>q chan</i> ?<i>sepChar</i>? ?<i>delChar</i>?</dt> 
<dd>A wrapper around <b>::csv::join</b> taking all items in the queue <i>q</i> (assumes that they are lists) and writing them CSV formatted into the channel <i>chan</i>.</dd>
</dl> <h2>FORMAT</h2>
<p>The format of regular CSV files is specified as</p>
<dl> 
<dt>[1]</dt> 
<dd>Each record of a csv file (comma-separated values, as exported e.g. by Excel) is a set of ASCII values separated by &quot;,&quot;. For other languages it may be &quot;;&quot; however, although this is not important for this case as the functions provided here allow any separator character.</dd> 
<dt>[2]</dt> 
<dd>If and only if a value contains itself the separator &quot;,&quot;, then it (the value) has to be put between &quot;&quot;. If the value does not contain the separator character then quoting is optional.</dd> 
<dt>[3]</dt> 
<dd>If a value contains the character &quot;, that character is represented by &quot;&quot;.</dd> 
<dt>[4]</dt> 
<dd>The output string &quot;&quot; represents the value &quot;. In other words, it is assumed that it was created through rule 3, and only this rule, i.e. that the value was not quoted.</dd>
</dl>
<p>An alternate format definition mainly used by MS products specifies that the output string &quot;&quot; is a representation of the empty string. In other words, it is assumed that the output was generated out of the empty string by quoting it (i.e. rule 2), and not through rule 3. This is the only difference between the regular and the alternate format.</p>
<p>The alternate format is activated through specification of the option <b>-alternate</b> to the various split commands.</p> <h2>EXAMPLE</h2>
<p>Using the regular format the record</p>
 <pre>123,&quot;123,521.2&quot;,&quot;Mary says &quot;&quot;Hello, I am Mary&quot;&quot;&quot;,&quot;&quot;
</pre> <p>is parsed into the items</p>
 <pre>a) 123
b) 123,521.2
c) Mary says &quot;Hello, I am Mary&quot;
d) &quot;
</pre> <p>Using the alternate format the result is</p>
 <pre>a) 123
b) 123,521.2
c) Mary says &quot;Hello, I am Mary&quot;
d) (the empty string)
</pre><p>instead. As can be seen only item (d) is different, now the empty string instead of a &quot;.</p><h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>csv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>matrix, queue</p> <h2>KEYWORDS</h2>
<p>csv, matrix, package, queue, tcllib</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002-2015 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
