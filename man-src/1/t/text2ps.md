---
title: "text2ps(1)"
name: "text2ps"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2ps/"
description: "text2ps – convert text files to PostScript"
---

<p>text2ps – convert text files to PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>text2ps [ options ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Text2ps</i> reads the input files (standard input if none are specified) and produces PostScript code which, when fed to a PostScript printer, will print the files. With <i>text2ps</i> it is possible to select any font, point size and number of columns. Options and files can be intermixed on the command line. Options are effective for all following files until they are overridden.</p>
<p><b>Options</b></p>
<p>Here follows a list of options that <i>text2ps</i> recognizes. Most numeric arguments are significant to one decimal place. Options are evaluated from left to right. Later options override earlier ones.</p>
<dl> 
<dt><b>-#</b> <i>n</i></dt> 
<dd>Print <i>n</i> copies of each page. (Default <b>1</b>.)</dd> 
<dt><b>-c</b> <i>n</i></dt> 
<dd>Print in <i>n</i> columns. (Default <b>1</b>.)</dd> 
<dt><b>-f</b> <i>font</i></dt> 
<dd>Print using font <i>font</i>. (Default <b>Courier</b>.)</dd> 
<dt><b>-p</b> <i>n</i></dt> 
<dd>Print with point size <i>n</i>. (Default <b>9</b>.)</dd> 
<dt><b>-v</b> <i>n</i></dt> 
<dd>Use a vertical spacing of <i>n</i> points. If the vertical spacing is set to 0, the spacing will be 1.2 times the point size. (Default <b>0</b>.)</dd> 
<dt><b>-l</b> <i>n</i></dt> 
<dd>Print <i>n</i> lines per column. When the line count is 0, print as many lines as will fit. (Default <b>0</b>.)</dd> 
<dt><b>-r</b> [<b>p</b>|<b>l</b>]</dt> 
<dd>Set the orientation to either portrait mode (<b>p</b>) or landscape mode (<b>l</b>). (Default <b>p</b>.)</dd> 
<dt><b>-b</b> [<b>+</b>|<b>-</b>]</dt> 
<dd>Set page break mode. An argument <b>+</b> will force new files to be always printed on a new page (this is the default). After <b>-</b> new files will be put on the same page if there are still empty columns and the number of columns, the orientation or the number of copies didn't change. New files always start new columns. (Default <b>-</b>.)</dd> 
<dt><b>-mt</b> <i>n</i></dt> 
<dd>The top margin is <i>n</i> points. (Default <b>63</b>.)</dd> 
<dt><b>-mb</b> <i>n</i></dt> 
<dd>The bottom margin is <i>n</i> points. (Default <b>63</b>.)</dd> 
<dt><b>-ml</b> <i>n</i></dt> 
<dd>The left margin is <i>n</i> points. (Default <b>59</b>.)</dd> 
<dt><b>-mr</b> <i>n</i></dt> 
<dd>The right margin is <i>n</i> points. (Default <b>59</b>.)</dd> 
<dt><b>-mg</b> <i>n</i></dt> 
<dd>The inter-column gap is <i>n</i> points. (Default <b>25</b>.)</dd> 
<dt><b>-t</b> [<b>+</b>|<b>-</b>]</dt> 
<dd>If the argument is <b>+</b> the name of the file being printed will be printed on each page. If the argument is <b>-</b> the file name will not be printed. <b>-t +</b> implies <b>-b +</b>.</dd> 
<dt><b>-T</b> <i>text</i></dt> 
<dd>Print <i>text</i> as title on each page. This implies <b>-t -</b> and <b>-b +</b>. This option can be switched off by specifying <b>-t -</b> or <b>-t +</b>. (Default no title.)</dd> 
<dt><b>-F</b> <i>font</i></dt> 
<dd>Set the title font to <i>font</i>. (Default <b>Helvetica</b>.)</dd> 
<dt><b>-P</b> <i>n</i></dt> 
<dd>Set the title point size to <i>n</i>. (Default <b>12</b>.)</dd> 
<dt><b>-B</b> <i>n</i></dt> 
<dd>Draw borders around each page. The number <i>n</i> specifies how to draw borders. <i>N</i> can have any of the following values or-ed in:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>Draw a line along the left of the page.</dd> 
<dt>2</dt> 
<dd>Draw a line along the bottom of the page.</dd> 
<dt>4</dt> 
<dd>Draw a line along the right of the page.</dd> 
<dt>8</dt> 
<dd>Draw a line along the top of the page.</dd> 
<dt>16</dt> 
<dd>Draw a line between columns. This line does not connect to the lines along the top or bottom.</dd> 
<dt>32</dt> 
<dd>Draw a connecting line between the line between columns and the line along the top.</dd> 
<dt>64</dt> 
<dd>Draw a connecting line between the line between columns and the line along the bottom.</dd>
</dl>
<p>When <i>n</i> is 0, no border lines are drawn. (Default no bordering lines.)</p> <dl> 
<dt><b>-w</b> <i>n</i></dt> 
<dd>Tab stops are set every <i>n</i> spaces. Set the width of the TAB character. (Default <b>8</b>.)</dd> 
<dt><b>-1</b></dt> 
<dd>Sets up options to print in one column in portrait mode with the <b>Courier</b> font, so that you get 66 lines on a page. Equivalent to specifying the options <b>-c 1 -f Courier -p 9 -v 0 -r p -l 0 -mt 63 -mb 63 -ml 59 -mr 59.</b> <br/> This is the default.</dd> 
<dt><b>-2</b></dt> 
<dd>Sets up options to print in two columns in landscape mode with the <b>Courier</b> font, so that you get two 66-line columns on a page. Equivalent to specifying the options <b>-c 2 -f Courier -p 6 -v 0 -r l -l 0 -mt 63 -mb 63 -ml 59 -mr 59 -mg 25.</b> Together with the <b>-1</b> option, this is probably the most useful option.</dd>
</dl>
<p>The name <b>-</b> means standard input.</p> <h2>BUGS</h2>
<p>Too many options.</p>
<p>There is no way to specify where the title will be placed.</p>
<p>If the font being used is not a constant width font and there are other characters than just tabs and spaces in front of a tab, the next character may not align properly.</p>
