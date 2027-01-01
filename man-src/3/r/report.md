---
title: "report(3)"
name: "report"
section: "3"
letter: "r"
url: "/docs/linux/man/3-report/"
description: "report – Create and manipulate report objects"
---

<p>report – Create and manipulate report objects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require report ?0.5?</p><p>::report::report reportName columns ?style style arg...?</p><p>reportName option ?arg arg ...?</p><p>::report::defstyle styleName arguments script</p><p>::report::rmstyle styleName</p><p>::report::stylearguments styleName</p><p>::report::stylebody styleName</p><p>::report::styles</p><p>reportName destroy</p><p>reportName templatecode disable|enable</p><p>reportName templatecode enabled</p><p>reportName templatecode get</p><p>reportName templatecode set templatedata</p><p>reportName tcaption ?size?</p><p>reportName bcaption size</p><p>reportName size column ?number|dyn?</p><p>reportName sizes ?size-list?</p><p>reportName pad column ?left|right|both ?padstring??</p><p>reportName justify column ?left|right|center?</p><p>reportName printmatrix matrix</p><p>reportName printmatrix2channel matrix chan</p><p>reportName columns</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides report objects which can be used by the formatting methods of matrix objects to generate tabular reports of the matrix in various forms. The report objects defined here break each report down into three <b>REGIONS</b> and ten classes of <i>lines</i> (various separator- and data-lines). See the following section for more detailed explanations.</p>
<dl> 
<dt><b>::report::report</b> <i>reportName</i> <i>columns</i> ?<b>style</b> <i>style arg...</i>?</dt> 
<dd>Creates a new report object for a report having <i>columns</i> columns with an associated global Tcl command whose name is <i>reportName</i>. This command may be used to invoke various configuration operations on the report. It has the following general form:</dd>
</dl> <dl> 
<dt><b>reportName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. See section <b>REPORT METHODS</b> for more explanations. If no <b>style</b> is specified the report will use the builtin style <b>plain</b> as its default configuration.</dd>
</dl> <dl> 
<dt><b>::report::defstyle</b> <i>styleName arguments script</i></dt> 
<dd>Defines the new style <i>styleName</i>. See section <b>STYLES</b> for more information.</dd> 
<dt><b>::report::rmstyle</b> <i>styleName</i></dt> 
<dd>Deletes the style <i>styleName</i>. Trying to delete an unknown or builtin style will result in an error. Beware, this command will not check that there are no other styles depending on the deleted one. Deleting a style which is still used by another style FOO will result in a runtime error when FOO is applied to a newly instantiated report.</dd> 
<dt><b>::report::stylearguments</b> <i>styleName</i></dt> 
<dd>This introspection command returns the list of arguments associated with the style <i>styleName</i>.</dd> 
<dt><b>::report::stylebody</b> <i>styleName</i></dt> 
<dd>This introspection command returns the script associated with the style <i>styleName</i>.</dd> 
<dt><b>::report::styles</b></dt> 
<dd>This introspection command returns a list containing the names of all styles known to the package at the time of the call. The order of the names in the list reflects the order in which the styles were created. In other words, the first item is the predefined style <b>plain</b>, followed by the first style defined by the user, and so on.</dd>
</dl> <h2>REGIONS</h2>
<p>The three regions are the <i>top caption</i>, <i>data area</i> and <i>bottom caption</i>. These are, roughly speaking, the title, the values to report and a title at the bottom. The size of the caption regions can be specified by the user as the number of rows they occupy in the matrix to format. The size of the data area is specified implicitly.</p> <h2>LINES</h2>
<p><b>TEMPLATES</b> are associated with each of the ten line classes, defining the formatting for this kind of line. The user is able to enable and disable the separator lines at will, but not the data lines. Their usage is solely determined by the number of rows contained in the three regions. Data lines and all enabled separators must have a template associated with them.</p>
<p>Note that the data-lines in a report and the rows in the matrix the report was generated from are <i>not</i> in a 1:1 relationship if any row in the matrix has a height greater than one.</p>
<p>The different kinds of lines and the codes used by the report methods to address them are:</p>
<dl> 
<dt><b>top</b></dt> 
<dd>The topmost line of a report. Separates the report from anything which came before it. The user can enable the usage of this line at will.</dd> 
<dt><b>topdatasep</b></dt> 
<dd>This line is used to separate the data rows in the top caption region, if it contains more than one row and the user enabled its usage.</dd> 
<dt><b>topcapsep</b></dt> 
<dd>This line is used to separate the top caption and data regions, if the top caption is not empty and the user enabled its usage.</dd> 
<dt><b>datasep</b></dt> 
<dd>This line is used to separate the data rows in the data region, if it contains more than one row and the user enabled its usage.</dd> 
<dt><b>botcapsep</b></dt> 
<dd>This line is used to separate the data and bottom caption regions, if the bottom caption is not empty and the user enabled its usage.</dd> 
<dt><b>botdatasep</b></dt> 
<dd>This line is used to separate the data rows in the bottom caption region, if it contains more than one row and the user enabled its usage.</dd> 
<dt><b>bottom</b></dt> 
<dd>The bottommost line of a report. Separates the report from anything which comes after it. The user can enable the usage of this line at will.</dd> 
<dt><b>topdata</b></dt> 
<dd>This line defines the format of data lines in the top caption region of the report.</dd> 
<dt><b>data</b></dt> 
<dd>This line defines the format of data lines in the data region of the report.</dd> 
<dt><b>botdata</b></dt> 
<dd>This line defines the format of data lines in the bottom caption region of the report.</dd>
</dl> <h2>TEMPLATES</h2>
<p>Each template is a list of strings used to format the line it is associated with. For a report containing <b>n</b> columns a template for a data line has to contain &quot;<b>n</b>+1&quot; items and a template for a separator line &quot;2*<b>n</b>+1&quot; items.</p>
<p>The items in a data template specify the strings used to separate the column information. Together with the corresponding items in the separator templates they form the vertical lines in the report.</p>
<p><i>Note</i> that the corresponding items in all defined templates have to be of equal length. This will be checked by the report object. The first item defines the leftmost vertical line and the last item defines the rightmost vertical line. The item at index <b>k</b> (&quot;1&quot;,...,&quot;<b>n</b>-2&quot;) separates the information in the columns &quot;<b>k</b>-1&quot; and &quot;<b>k</b>&quot;.</p>
<p>The items in a separator template having an even-numbered index (&quot;0&quot;,&quot;2&quot;,...) specify the column separators. The item at index &quot;2*<b>k</b>&quot; (&quot;0&quot;,&quot;2&quot;,...,&quot;2*<b>n</b>&quot;) corresponds to the items at index &quot;<b>k</b>&quot; in the data templates.</p>
<p>The items in a separator template having an odd-numbered index (&quot;1&quot;,&quot;3&quot;,...) specify the strings used to form the horizontal lines in the separator lines. The item at index &quot;2*<b>k</b>+1&quot; (&quot;1&quot;,&quot;3&quot;,...,&quot;2*<b>n</b>+1&quot;) corresponds to column &quot;<b>k</b>&quot;. When generating the horizontal lines the items are replicated to be at least as long as the size of their column and then cut to the exact size.</p> <h2>STYLES</h2>
<p>Styles are a way for the user of this package to define common configurations for report objects and then use them later during the actual instantiation of report objects. They are defined as tcl scripts which when executed configure the report object into the requested configuration.</p>
<p>The command to define styles is <b>::report::defstyle</b>. Its last argument is the tcl <b>script</b> performing the actual reconfiguration of the report object to obtain the requested style.</p>
<p>In this script the names of all previously defined styles are available as commands, as are all commands found in a safe interpreter and the configuration methods of report objects. The latter implicitly operate on the object currently executing the style script. The <b>arguments</b> declared here are available in the <b>script</b> as variables. When calling the command of a previously declared style all the arguments expected by it have to be defined in the call.</p> <h2>REPORT METHODS</h2>
<p>The following commands are possible for report objects:</p>
<dl> 
<dt><i>reportName</i> <b>destroy</b></dt> 
<dd>Destroys the report, including its storage space and associated command.</dd> 
<dt><i>reportName</i> <i>templatecode</i> <b>disable</b>|<b>enable</b></dt> 
<dd>Enables or disables the usage of the template addressed by the <i>templatecode</i>. Only the codes for separator lines are allowed here. It is not possible to enable or disable data lines. <p>Enabling a template causes the report to check all used templates for inconsistencies in the definition of the vertical lines (See section <b>TEMPLATES</b>).</p> </dd> 
<dt><i>reportName</i> <i>templatecode</i> <b>enabled</b></dt> 
<dd>Returns the whether the template addressed by the <i>templatecode</i> is currently enabled or not.</dd> 
<dt><i>reportName</i> <i>templatecode</i> <b>get</b></dt> 
<dd>Returns the template currently associated with the kind of line addressed by the <i>templatecode</i>. All known templatecodes are allowed here.</dd> 
<dt><i>reportName</i> <i>templatecode</i> <b>set</b> <i>templatedata</i></dt> 
<dd>Sets the template associated with the kind of line addressed by the <i>templatecode</i> to the new value in <i>templatedata</i>. See section <b>TEMPLATES</b> for constraints on the length of templates.</dd> 
<dt><i>reportName</i> <b>tcaption</b> ?<i>size</i>?</dt> 
<dd>Specifies the <i>size</i> of the top caption region as the number rows it occupies in the matrix to be formatted. Only numbers greater than or equal to zero are allowed. If no <i>size</i> is specified the command will return the current size instead. <p>Setting the size of the top caption to a value greater than zero enables the corresponding data template and causes the report to check all used templates for inconsistencies in the definition of the vertical lines (See section <b>TEMPLATES</b>).</p> </dd> 
<dt><i>reportName</i> <b>bcaption</b> <i>size</i></dt> 
<dd>Specifies the <i>size</i> of the bottom caption region as the number rows it occupies in the matrix to be formatted. Only numbers greater than or equal to zero are allowed. If no <i>size</i> is specified the command will return the current size instead. <p>Setting the size of the bottom caption to a value greater than zero enables the corresponding data template and causes the report to check all used templates for inconsistencies in the definition of the vertical lines (See section <b>TEMPLATES</b>).</p> </dd> 
<dt><i>reportName</i> <b>size</b> <i>column</i> ?<i>number</i>|<b>dyn</b>?</dt> 
<dd>Specifies the size of the <i>column</i> in the output. The value <b>dyn</b> means that the columnwidth returned by the matrix to be formatted for the specified column shall be used. The formatting of the column is dynamic. If a fixed <i>number</i> is used instead of <b>dyn</b> it means that the column has a width of that many characters (padding excluded). Only numbers greater than zero are allowed here. <p>If no size specification is given the command will return the current size of the <i>column</i> instead.</p> </dd> 
<dt><i>reportName</i> <b>sizes</b> ?<i>size-list</i>?</dt> 
<dd>This method allows the user to specify the sizes of all columns in one call. Its argument is a list containing the sizes to associate with the columns. The first item is associated with column 0, the next with column 1, and so on. <p>If no <i>size-list</i> is specified the command will return a list containing the currently set sizes instead.</p> </dd> 
<dt><i>reportName</i> <b>pad</b> <i>column</i> ?<b>left</b>|<b>right</b>|<b>both</b> ?<i>padstring</i>??</dt> 
<dd>This method allows the user to specify padding on the left, right or both sides of a <i>column</i>. If the <i>padstring</i> is not specified it defaults to a single space character. <i>Note</i>: An alternative way of specifying the padding is to use vertical separator strings longer than one character in the templates (See section <b>TEMPLATES</b>). <p>If no pad specification is given at all the command will return the current state of padding for the column instead. This will be a list containing two elements, the first element the left padding, the second describing the right padding.</p> </dd> 
<dt><i>reportName</i> <b>justify</b> <i>column</i> ?<b>left</b>|<b>right</b>|<b>center</b>?</dt> 
<dd>Declares how the cell values for a <i>column</i> are filled into the report given the specified size of a column in the report. <p>For <b>left</b> and <b>right</b> justification a cell value shorter than the width of the column is bound with its named edge to the same edge of the column. The other side is filled with spaces. In the case of <b>center</b> the spaces are placed to both sides of the value and the left number of spaces is at most one higher than the right number of spaces.</p> <p>For a value longer than the width of the column the value is cut at the named edge. This means for <b>left</b> justification that the <i>tail</i> (i.e. the <b>right</b> part) of the value is made visible in the output. For <b>center</b> the value is cut at both sides to fit into the column and the number of characters cut at the left side of the value is at most one less than the number of characters cut from the right side.</p> <p>If no justification was specified the command will return the current justification for the column instead.</p> </dd> 
<dt><i>reportName</i> <b>printmatrix</b> <i>matrix</i></dt> 
<dd>Formats the <i>matrix</i> according to the configuration of the report and returns the resulting string. The matrix has to have the same number of columns as the report. The matrix also has to have enough rows so that the top and bottom caption regions do not overlap. The data region is allowed to be empty.</dd> 
<dt><i>reportName</i> <b>printmatrix2channel</b> <i>matrix chan</i></dt> 
<dd>Formats the <i>matrix</i> according to the configuration of the report and writes the result into the channel <i>chan</i>. The matrix has to have the same number of columns as the report. The matrix also has to have enough rows so that the top and bottom caption regions do not overlap. The data region is allowed to be empty.</dd> 
<dt><i>reportName</i> <b>columns</b></dt> 
<dd>Returns the number of columns in the report.</dd>
</dl>
<p>The methods <b>size</b>, <b>pad</b> and <b>justify</b> all take a column index as their first argument. This index is allowed to use all the forms of an index as accepted by the <b>lindex</b> command. The allowed range for indices is &quot;0,...,[<b>reportName</b> columns]-1&quot;.</p> <h2>EXAMPLES</h2>
<p>Our examples define some generally useful report styles.</p>
<p>A simple table with lines surrounding all information and vertical separators, but without internal horizontal separators.</p>
 <pre>    ::report::defstyle simpletable {} {
	data	set [split &quot;[string repeat &quot;| &quot;   [columns]]|&quot;]
	top	set [split &quot;[string repeat &quot;+ - &quot; [columns]]+&quot;]
	bottom	set [top get]
	top	enable
	bottom	enable
    }
</pre> <p>An extension of a <b>simpletable</b>, see above, with a title area.</p>
 <pre>    ::report::defstyle captionedtable {{n 1}} {
	simpletable
	topdata   set [data get]
	topcapsep set [top get]
	topcapsep enable
	tcaption $n
    }
</pre> <p>Given the definitions above now an example which actually formats a matrix into a tabular report. It assumes that the matrix actually contains useful data.</p>
 <pre>    % ::struct::matrix m
    % # ... fill m with data, assume 5 columns
    % ::report::report r 5 style captionedtable 1
    % r printmatrix m
    +---+-------------------+-------+-------+--------+
    |000|VERSIONS:          |2:8.4a3|1:8.4a3|1:8.4a3%|
    +---+-------------------+-------+-------+--------+
    |001|CATCH return ok    |7      |13     |53.85   |
    |002|CATCH return error |68     |91     |74.73   |
    |003|CATCH no catch used|7      |14     |50.00   |
    |004|IF if true numeric |12     |33     |36.36   |
    |005|IF elseif          |15     |47     |31.91   |
    |   |true numeric       |       |       |        |
    +---+-------------------+-------+-------+--------+
    %
    % # alternate way of doing the above
    % m format 2string r
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>report</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>matrix, report, table</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002-2014,2022 Andreas Kupries &lt;andreas.kupries@gmail.com&gt;
</pre>
