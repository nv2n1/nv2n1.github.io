---
title: "groff_hdtbl(7)"
name: "groff_hdtbl"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_hdtbl/"
description: "groff_hdtbl – Heidelberger table macros for GNU roff"
---

<p>groff_hdtbl - Heidelberger table macros for GNU <i>roff</i></p> <h2>Description</h2>
<p>The <i>hdtbl</i> macros consist of four base and three optional macros, controlled by about twenty arguments. The syntax is simple and similar to the HTML table model and nearly as flexible: you can write sequences of tokens (macro calls with their arguments and content data), separated by blanks and beginning with a macro call, into the same line to get compact and cleanly arranged input. An advantage of <i>hdtbl</i> is that the tables are constructed without calling a preprocessor; this means that <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)'s full macro capabilities are available. On the other hand, table processing with <i>hdtbl</i> is much slower than using the <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) preprocessor. A further advantage is that the HTML-like syntax of <i>hdtbl</i> will be easily converted to HTML; this is not implemented yet.</p> <h2>Usage</h2>
<p>In this and the next section, we present examples to help users understand the basic workflow of <i>hdtbl</i>. First of all, you must load the <i>hdtbl.tmac</i> file. As with nearly all other <i>groff</i> macro packages, there are two possibilities to do so: Either add the line</p>
 <pre>.mso hdtbl.tmac
</pre> <p>to your <i>roff</i> file before using any macros of the <i>hdtbl</i> package, or add the option</p>
 <pre>-m hdtbl
</pre> <p>to the command line of groff (before the document file which contains <i>hdtbl</i> macros). Then you can include on or more tables in your document, where each one must be started and ended with the .TBL and .ETB macros, respectively.</p>
<p>In this man page, we approximate the result of each example as terminal output to be as generic as possible since <i>hdtbl</i> currently only supports the <b>ps</b> and <b>pdf</b> output drivers.</p>
<p>The simplest well-formed table consists of just single calls to the four base table macros in the right order. Here we construct a table with only one cell.</p>
 <pre>.TBL
.TR
.TD
<i>contents of the table cell</i>
.ETB
</pre> <p>A terminal representation is</p>
 <pre>+------------------------------------------------------+
| <i>contents-of-the-table-cell</i>                           |
+------------------------------------------------------+
</pre> <p>Equivalent to the above is the following notation.</p>
 <pre>.TBL .TR .TD &quot;<i>contents of the table cell</i>&quot; .ETB
</pre> <p>By default, the formatted table is inserted into the surrounding text at the place of its definition. If the vertical space isn't sufficient, it is placed at the top of the next page. Tables can also be stored for later insertion.</p>
<p>Using <i>‘row-number</i>*<i>column-number’</i> as the data for the table cells, a table with two rows and two columns can be written as</p>
 <pre>.TBL cols=2
.  TR .TD 1*1 .TD 1*2
.  TR .TD 2*1 .TD 2*2
.ETB
</pre> <p>A terminal representation is</p>
 <pre>+--------------------------+---------------------------+
| 1*1                      | 1*2                       |
+--------------------------+---------------------------+
| 2*1                      | 2*2                       |
+--------------------------+---------------------------+
</pre> <p>Here we see a difference from HTML tables: The number of columns must be explicitly specified using the ‘cols=<i>m’</i> argument (or indirectly via the ‘width’ argument, see below).</p>
<p>The contents of a table cell is arbitrary; for example, it can be another table, without restriction to the nesting depth. A given table layout can be either constructed with suitably nested tables or with proper arguments to .TD and .TH, controlling column and row spanning. Note, however, that this table</p>
 <pre>.TBL
.  TR
.    TD
.      nop 1*1 1*2
.  TR
.    TD
.      TBL cols=2 border=
.        TR
.          TD
.            nop 2*1
.          TD
.            nop 2*2
.      ETB
.ETB
</pre> <p>and this table</p>
 <pre>.TBL cols=2
.  TR
.    TD colspan=2
.      nop 1*1 1*2
.  TR
.    TD
.      nop 2*1
.    TD
.      nop 2*2
.ETB
</pre> <p>are similar but not identical (the use of .nop is purely cosmetic to get proper indentation).</p>
<p>The first table looks like</p>
 <pre>+------------------------------------------------------+
| 1*1 1*2                                              |
+------------------------------------------------------+
|                                                      |
| 2*1                         2*2                      |
|                                                      |
+------------------------------------------------------+
</pre> <p>and the second one like</p>
 <pre>+------------------------------------------------------+
| 1*1 1*2                                              |
+---------------------------+--------------------------+
| 2*1                       | 2*2                      |
+---------------------------+--------------------------+
</pre> <p>Here is the latter table in a more compact form.</p>
 <pre>.TBL cols=2 .TR &quot;.TD colspan=2&quot; 1*1 1*2
.            TR .TD 2*1 .TD 2*2 .ETB
</pre> <p>If a macro has one or more arguments (see below), and it is not starting a line, everything belonging to this macro including the macro itself must be enclosed in double quotes.</p> <h2>Macros and arguments</h2>
<p>The order of macro calls and other tokens follows the HTML model. In the following list, valid predecessors and successors of all <i>hdtbl</i> macros are given, together with the possible arguments.</p>
<p>Macro arguments are separated by blanks. The order of arguments is arbitrary; they are of the form</p>

<p>key=<i>value</i></p>
<p>or</p>

<p>key='<i>value1 [value2 [...]]</i>'</p>
<p>with the only exception of the optional argument of the macro .ETB, which is the string ‘hold’. Another possible form is</p>

<p>&quot;key=<i>value1 [value2 [...]]</i>&quot;</p>
<p>However, this is limited to the case where the macro is the first one in the line and not already enclosed in double quotes.</p>
<p>Argument values specified below as <i>c</i> are colors predefined by <i>groff</i> or colors defined by the user with the .defcolor request. Argument values <i>d</i> are decimal numbers with or without decimal point. Argument values <i>m</i> are natural numbers. Argument values <i>n</i> are numerical values with the usual <i>groff</i> scaling indicators. Some of the arguments are specific to one or two macros, but most of them can be specified with .TBL, .TR, .TD, and .TH. These common arguments are explained in the next subsection.</p>
<p>Most of the argument default values can be changed by the user by setting corresponding default registers or strings, as listed below.</p>
<dl> 
<dt><b>.TBL </b><i>[args]</i></dt> 
<dd>Begin a new table.</dd>
</dl>
<p><b>predecessor:</b> .TD, .TH, .ETB, cell contents
<br/>
<b>successor:</b> .CPTN, .TR
<br/>
<b>arguments:</b>
</p>
<dl> 
<dt>border=<i>[n]</i></dt> 
<dd>Thickness of the surrounding box border. ‘border=’ (no value) means neither a surrounding box border nor any horizontal or vertical separator lines between the table rows and cells. ‘border=0’ suppresses the surrounding box border, but still allows separator lines between cells and rows. <br/> <b>Default:</b> ‘border=.1n’ (register ‘t*b’).</dd> 
<dt>bc=<i>c</i></dt> 
<dd>Border color. <br/> <b>Default:</b> ‘bc=red4’ (string ‘t*bc’).</dd> 
<dt>cols=<i>m</i></dt> 
<dd>Number of table columns. This argument is necessary if more than one column is in the table and no ‘width’ arguments are present. <br/> <b>Default:</b> ‘cols=1’ (register ‘t*cols’).</dd> 
<dt>cpd=<i>n</i></dt> 
<dd>Cell padding, i.e., the extra space between the cell space border and the cell contents. <br/> <b>Default:</b> ‘cpd=.5n’ (register ‘t*cpd’).</dd> 
<dt>csp=<i>n</i></dt> 
<dd>Cell spacing, i.e., the extra space between the table border or vertical or horizontal lines between cells and the cellspace. <br/> <b>Default:</b> ‘csp=.5n’ (register ‘t*csp’).</dd> 
<dt>tal=l|c|r</dt> 
<dd>Horizontal alignment of the table, if it is smaller than the line width. ‘tal=l’: left alignment. ‘tal=c’: centered alignment. ‘tal=r’: right alignment. <br/> <b>Default:</b> ‘tal=l’ (register ‘t*tal’).</dd> 
<dt>width='<i>w1 [w2 [...]]</i>'</dt> 
<dd>Widths of table cells. <i>w1</i>,<i></i> <i>w2</i>,<i></i> ... are either numbers of type <i>n</i> or natural numbers with the pseudo-scaling indicator ‘%’, with the meaning “percent of the actual line length (or column length for inner tables, respectively)”. If there are less width values than table columns, the last width value is used for the remaining cells. The argument</dd>
<dd>width='1.5i 10%'</dd><dd>for example indicates that the first column is 1.5 inches wide; the remaining columns take 1/10 of the column length each. <br/> <b>Default:</b> The table width equals the outer line length or column length; the columns have equal widths.</dd></dl>
<dl> 
<dt>height=<i>n</i></dt> 
<dd>Height of the table. If the table with its contents is lower than <i>n</i>,<i></i> the last row is stretched to this value.</dd>
</dl> <dl> 
<dt><b>.CPTN </b><i>[args]</i></dt> 
<dd>Text of caption.</dd>
<dd>The (optionally numbered) table caption. .CPTN is optional.</dd></dl>
<p><b>predecessor:</b> .TBL
<br/>
<b>successor:</b> .TR
<br/>
<b>arguments:</b>
</p>
<dl> 
<dt>val=t|b</dt> 
<dd>Vertical alignment of the table caption. ‘val=t’: The caption is placed above the table. ‘val=b’: The caption is placed below the table. <br/> <b>Default:</b> ‘val=t’ (string ‘t*cptn’).</dd>
</dl> <dl> 
<dt><b>.TR </b><i>[args]</i></dt> 
<dd>Begin a new table row.</dd>
</dl>
<p><b>predecessor:</b> .TBL, .CPTN, .TD, .TH, .ETB, cell contents
<br/>
<b>successor:</b> .TD, .TH
<br/>
<b>arguments:</b>
</p>
<dl> 
<dt>height=<i>n</i></dt> 
<dd>The height of the row. If a cell in the row is higher than <i>n</i>,<i></i> this value is ignored; otherwise the row height is stretched to <i>n</i>.<i></i></dd>
</dl> <dl> 
<dt><b>.TD </b><i>[args [cell contents]]</i></dt> 
<dd>Begin a table data cell.</dd> 
<dt><b>.TH </b><i>[args [cell contents]]</i></dt> 
<dd>Begin a table header cell.</dd>
<dd>Arguments and cell contents can be mixed. The macro .TH is not really necessary and differs from .TD only in three default settings, similar to the &lt;TH&gt; and &lt;TD&gt; HTML tags: The contents of .TH is horizontally and vertically centered and typeset in boldface.</dd></dl>
<p><b>predecessor:</b> .TR, .TD, .TH, .ETB, cell contents
<br/>
<b>successor:</b> .TD, .TH, .TR, .ETB, cell contents
<br/>
<b>arguments:</b>
</p>
<dl> 
<dt>colspan=<i>m</i></dt> 
<dd>The width of this cell is the sum of the widths of the <i>m</i> cells above and below this row.</dd> 
<dt>rowspan=<i>m</i></dt> 
<dd>The height of this cell is the sum of the heights of the <i>m</i> cells left and right of this column.</dd>
<dd><b>Remark:</b> Overlapping of column and row spanning, as in the following table fragment (the overlapping happens in the second cell in the second row), is invalid and causes incorrect results.</dd><dd> <pre>.TR .TD 1*1 &quot;.TD 1*2 rowspan=2&quot; .TD 1*3
.TR &quot;.TD 2*1 colspan=2&quot;         .TD 2*3
    </pre> </dd></dl> <p>A working example for headers and cells with <b>colspan</b> is</p>
 <pre>.TBL cols=3
.  TR &quot;.TH colspan=2&quot; header1+2 .TH header3
.  TR .TD 1*1 .TD 1*2 .TD 1*3
.  TR .TD 2*1 &quot;.TD colspan=2&quot; 2*2+3
.ETB
</pre> <p>This looks like</p>
 <pre>+------------------------------+---------------+
|          header1+2           |    header3    |
+--------------+---------------+---------------+
| 1*1          | 1*2           | 1*3           |
+--------------+---------------+---------------+
| 2*1          | 2*2+3                         |
+--------------+-------------------------------+
</pre> <p>A working example with <b>rowspan</b> is</p>
 <pre>.TBL cols=3
.  TR
.  TD 1*1
.  TD rowspan=2 1+2*2
.  TD 1*3
.
.  TR
.  TD 2*1
.  TD 2*3
.ETB
</pre> <p>which looks like</p>
 <pre>+--------------+---------------+---------------+
| 1*1          | 1+2*2         | 1*3           |
+--------------+               +---------------+
| 2*1          |               | 2*3           |
+--------------+---------------+---------------+
</pre> <dl> 
<dt><b>.ETB [hold]</b></dt> 
<dd>End of the table.</dd>
<dd>This macro finishes a table. It causes one of the following actions.</dd></dl> <dl> 
<dt>•</dt> 
<dd>If the argument ‘hold’ is given, the table is held until it is freed by calling the macro .t*free, which in turn prints the table immediately, either at the current position or at the top of the next page if its height is larger than the remaining space on the page.</dd> 
<dt>•</dt> 
<dd>Otherwise, if the table is higher than the remaining space on the page, it is printed at the top of the next page.</dd> 
<dt>•</dt> 
<dd>If neither of the two above constraints hold, the table is printed immediately at the place of its definition.</dd>
</dl> <p><b>predecessor:</b> .TD, .TH, .ETB, cell contents
<br/>
<b>successor:</b> .TBL, .TR, .TD, .TH, .ETB, cell contents
<br/>
<b>arguments:</b>
</p>
<dl> 
<dt>hold</dt> 
<dd>Prevent the table from being printed until it is freed by calling the macro .t*free. This argument is ignored for inner (nested) tables.</dd>
</dl> <dl> 
<dt><b>.t*free </b><i>[n]</i></dt> 
<dd>Free the next held table or <i>n </i>held<i></i> tables. Call this utility macro to print tables which are held by using the ‘hold’ argument of the .ETB macro.</dd>
</dl> <h3>Arguments common to <b>.TBL</b>, <b>.TR</b>, <b>.TD</b>, and <b>.TH</b></h3>
<p>The arguments described in this section can be specified with the .TBL and .TR macros, but they are eventually passed on to the table cells. If omitted, the defaults take place, which the user can change by setting the corresponding default registers or strings, as documented below. Setting an argument with the .TBL macro has the same effect as setting it for all rows in the table. Setting an argument with a .TR macro has the same effect as setting it for all the .TH or .TD macro in this row.</p>
<dl> 
<dt>bgc=<i>[c]</i></dt> 
<dd>The background color of the table cells. This includes the area specified with the ‘csp’ argument. The argument ‘bgc=’ (no value) suppresses a background color; this makes the background transparent. <br/> <b>Default:</b> ‘bgc=bisque’ (string ‘t*bgc’).</dd> 
<dt>fgc=<i>c</i></dt> 
<dd>The foreground color of the cell contents. <br/> <b>Default:</b> ‘fgc=red4’ (string ‘t*fgc’).</dd> 
<dt>ff=<i>name</i></dt> 
<dd>The font family for the table. <i>name</i> is a <i>groff</i> font family identifier, such as A for Avant Garde or HN for Helvetica Narrow. <br/> <b>Default:</b> The font family found before the table (string ‘t*ff’).</dd> 
<dt>fst=<i>style</i></dt> 
<dd>The font style for the table. One of R, B, I, or BI for roman, <b>bold</b>, <i>italic</i>, or <b><i>bold italic</i></b>, respectively. As with <i>roff</i>'s <b>.ft</b> request, the ‘fst’ argument can be used to specify the font family and font style together, for example ‘fst=HNBI’ instead of ‘ff=HN’ and ‘fst=BI’. <br/> <b>Default:</b> The font style in use right before the table (string ‘t*fst’).</dd> 
<dt>fsz='<i>d1 [d2]</i>'</dt> 
<dd>A decimal or fractional factor <i>d1</i>,<i></i> by which the point size for the table is changed, and <i>d2</i>,<i></i> by which the vertical line spacing is changed. If <i>d2</i> is omitted, value <i>d1</i> is taken for both. <br/> <b>Default:</b> ‘fsz='1.0 1.0'’ (string ‘t*fsz’).</dd> 
<dt>hal=l|c|b|r</dt> 
<dd>Horizontal alignment of the cell contents in the table. ‘hal=l’: left alignment. ‘hal=c’: centered alignment. ‘hal=b’: both (left and right) alignment. ‘hal=r’: right alignment. <br/> <b>Default:</b> ‘hal=b’ (string ‘t*hal’).</dd> 
<dt>val=t|m|b</dt> 
<dd>Vertical alignment of the cell contents in the table for cells lower than the current row. ‘val=t’: alignment below the top of the cell. ‘val=m’: alignment in the middle of the cell. ‘val=b’: alignment above the cell bottom. <br/> <b>Default:</b> ‘val=t’ (string ‘t*val’).</dd> 
<dt>hl=[s|d]</dt> 
<dd>Horizontal line between the rows. If specified with .TD or .TH this is a separator line to the cell below. ‘hl=’ (no value): no separator line. ‘hl=s’: a single separator line between the rows. ‘hl=d’: a double separator line.</dd>
<dd>The thickness of the separator lines is the half of the border thickness, but at least 0.1 inches. The distance between the double lines is equal to the line thickness.</dd> 
 
<dd><b>Remark:</b> Together with ‘border=0’ for proper formatting the value of ‘csp’ must be at least .05 inches for single separator lines and .15 inches for double separator lines. <br/> <b>Default:</b> ‘hl=s’ (string ‘t*hl’).</dd></dl>
<dl> 
<dt>vl=[s|d]</dt> 
<dd>Vertical separator line between the cells. If specified with .TD or .TH this is a separator line to the cell on the right. ‘vl=s’: a single separator line between the cells. ‘vl=d’: a double separator line. ‘vl=’ (no value): no vertical cell separator lines. For more information see the documentation of the ‘hl’ argument above. <br/> <b>Default:</b> ‘vl=s’ (string ‘t*vl’).</dd>
</dl> <h2><i>hdtbl</i> customization</h2>
<p>Before creating the first table, you should configure default values to minimize the markup needed in each table. The following example sets up defaults suitable for typical papers:</p>
 <pre>.ds t*bgc white\&quot; background color
.ds t*fgc black\&quot; foreground color
.ds t*bc black\&quot;  border color
.nr t*cpd 0.1n\&quot;  cell padding
</pre> <p>The file <i>/usr/share/doc/groff-base/examples/hdtbl/common.roff</i> provides another example setup in the “minimal Page setup” section.</p>
<p>A table which does not fit on a partially filled page is printed automatically on the top of the next page if you append the little utility macro t*hm to the page header macro of your document's main macro package. For example, say</p>
 <pre>.am pg@top
.  t*hm
..
</pre> <p>if you use the <i>ms</i> macro package.</p>
<p>The macro t*EM checks for held or kept tables, and for missing ETB macros (table not closed). You can call this macro by appending it the to end-of-input macro of the main, or “full-service”, macro package your document uses. For example, try</p> <pre>.am pg@end-text
.  t*EM
..
</pre><p>if you use the <i>ms</i> package.</p><h2>Bugs and suggestions</h2>
<p>Please send your comments to the <a href="mailto:groff@gnu.org"><i>groff</i> mailing list</a> or directly to the author.</p> <h2>Authors</h2>
<p>The <i>hdtbl</i> macro package was written by <a href="mailto:Joachim.Walsdorff@urz.uni-heidelberg.de">Joachim Walsdorff</a>.</p> <h2>See also</h2>
<dl> 
<dt><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)</dt> 
<dd>provides an overview of GNU <i>roff</i> and details how to invoke <i>groff</i> at the command line.</dd> 
<dt><i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)</dt> 
<dd>summarizes the <i>roff</i> language and GNU extensions to it.</dd> 
<dt><i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1)</dt> 
<dd>describes the traditional <i>roff</i> preprocessor for tables.</dd>
</dl>
