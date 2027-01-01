---
title: "setCDKMatrixBackgroundAttrib(3)"
name: "setcdkmatrixbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkmatrixbackgroundattrib/"
description: "cdk_matrix – Cdk matrix widget"
---

<p>cdk_matrix – <i>Cdk</i> matrix widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKMatrixCell (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>row</i><b>,</b>
<b>int </b><i>col</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKMatrixBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>char * getCDKMatrixCell (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>row</i><b>,</b>
<b>int </b><i>col</i><b>);</b></pre> </dd> 
<dt><b>int getCDKMatrixCol (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>int getCDKMatrixRow (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>int jumpToCell (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>row</i><b>,</b>
<b>int </b><i>col</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>int moveToCDKMatrixCell (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>row</i><b>,</b>
<b>int </b><i>col</i><b>);</b></pre> </dd> 
<dt><b>CDKMATRIX *newCDKMatrix (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>screenRows</i><b>,</b>
<b>int </b><i>screenCols</i><b>,</b>
<b>int </b><i>actualRows</i><b>,</b>
<b>int </b><i>actualCols</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>rowTitles</i><b>,</b>
<b>CDK_CONST char **</b><i>colTitles</i><b>,</b>
<b>int *</b><i>columnWidths</i><b>,</b>
<b>int *</b><i>columnTypes</i><b>,</b>
<b>int </b><i>rowSpace</i><b>,</b>
<b>int </b><i>colSpace</i><b>,</b>
<b>chtype </b><i>filler</i><b>,</b>
<b>int </b><i>dominantAttribute</i><b>,</b>
<b>boolean </b><i>boxMatrix</i><b>,</b>
<b>boolean </b><i>boxCell</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrix (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>char *</b><i>info</i><b>[MAX_MATRIX_ROWS][MAX_MATRIX_COLS],</b>
<b>int </b><i>rows</i><b>,</b>
<b>int *</b><i>columnLengths</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixBackgroundColor (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>matrix</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixBoxAttribute (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixCB (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>MATRIXCB </b><i>callbackFunction</i><b>);</b></pre> </dd> 
<dt><b>int setCDKMatrixCell (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>int </b><i>row</i><b>,</b>
<b>int </b><i>col</i><b>,</b>
<b>const char *</b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixCells (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>CDK_CONST char **</b><i>info</i><b>,</b>
<b>int </b><i>rows</i><b>,</b>
<b>int </b><i>cols</i><b>,</b>
<b>int *</b><i>columnLengths</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixHorizontalChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixLLChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixLRChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixPostProcess (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixPreProcess (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixULChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixURChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMatrixVerticalChar (</b></dt> 
<dd> <pre><b>CDKMATRIX *</b><i>matrix</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk matrix widget creates a matrix widget. The following are functions which create or manipulate the Cdk matrix box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKMatrix</b></dt> 
<dd>activates the matrix widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>matrix</b> is a pointer to a non-NULL matrix widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd> 
 
<dd>If the character entered into this widget is <i>RETURN</i> then this function will return 1. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The matrix cell contents can be retrieved by using the <b>info</b> array of the matrix widget.</dd>
</dl> <dl> 
<dt><b>cleanCDKMatrix</b></dt> 
<dd>clears the information from all cells of the matrix.</dd> 
<dt><b>cleanCDKMatrixCell</b></dt> 
<dd>clears the information from the specified cell of the matrix.</dd> 
<dt><b>destroyCDKMatrix</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKMatrix</b></dt> 
<dd>draws the matrix widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKMatrix</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKMatrixBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKMatrixCell</b></dt> 
<dd>returns the contents of the cell located by the <b>row</b> and <b>col</b> pair.</dd> 
<dt><b>getCDKMatrixCol</b></dt> 
<dd>returns the current column index.</dd> 
<dt><b>getCDKMatrixRow</b></dt> 
<dd>returns the current row index.</dd> 
<dt><b>injectCDKMatrix</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>matrix</b> is a pointer to a non-NULL matrix widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul>
<dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns 1. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The matrix cell contents can be retrieved by using the <b>info</b> array of the matrix widget.</dd>
</dl> <dl> 
<dt><b>jumpToCell</b></dt> 
<dd>provides an interactive method of moving to a cell. It pops up a scale widget and asks which cell the user wants to go to. Then it performs the jump.</dd> 
<dt><b>moveCDKMatrix</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right.</dd> 
 
<dd>If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>moveToCDKMatrixCell</b></dt> 
<dd>jumps to the given cells dictated by the parameters <b>row</b> and <b>col</b>. It returns a value of <i>TRUE</i> or <i>FALSE</i> depending if the move was successful.</dd> 
<dt><b>newCDKMatrix</b></dt> 
<dd>creates a matrix widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>screenRows</b> and</dt> 
 
<dt><b>screenCols</b></dt> 
<dd>are the number of rows and columns to be displayed on the screen respectively.</dd> 
<dt><b>actualRows</b> and</dt> 
 
<dt><b>actualCols</b></dt> 
<dd>are the number of actual rows and columns the matrix has.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>rowTitles</b> and</dt> 
 
<dt><b>colTitles</b></dt> 
<dd>are the titles along the row and columns respectively.</dd> 
<dt><b>columnWidths</b></dt> 
<dd>is an array of integers stating how wide the individual columns are to be.</dd> 
<dt><b>columnTypes</b></dt> 
<dd>is an array of integers which correspond to the individual column display types. The values of the array should be assigned a value of type <i>EDisplayType</i>. See <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3) for legal values of <i>EDisplayType</i>.</dd> 
<dt><b>rowSpace</b> and</dt> 
 
<dt><b>colSpace</b></dt> 
<dd>dictate how much white space is to be between rows and columns respectively.</dd> 
<dt><b>filler</b></dt> 
<dd>is the character to use in empty space within a cell.</dd> 
<dt><b>dominantAttribute</b></dt> 
<dd>states which (the rows or the columns) will have the dominant character attributes. This is stated when a cell has both a row attribute and a column attribute.</dd>
<dd>If the value of the parameter <b>dominantAttribute</b> is set to <b>ROW</b> then the attribute of the row will be displayed. If it is set to <b>COL</b> then the column's attributes will be displayed instead.</dd></dl>
<dl> 
<dt><b>boxMatrix</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>boxCell</b></dt> 
<dd>is true if the individual cells should have boxes drawn around them.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKMatrix</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKMatrix</b></dt> 
<dd>lets the programmer modify certain elements of an existing matrix widget.</dd>
</dl> <ul> <li>The parameter <b>info</b> is an array of <i>char *</i> which contains the cell information.</li> <li>The parameter <b>rows</b> has the number of rows</li> <li>the parameter <b>info</b> contains,</li> <li><b>columnLengths</b> has the lengths of the individual columns in <b>info</b>.</li>
</ul> <dl> 
 
<dd>Do not use this function. It is obsolete, provided only for compatibility with older versions of CDK. Use <b>setCDKMatrixCells</b>.</dd>
</dl>
<dl> 
<dt><b>setCDKMatrixBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKMatrixBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKMatrixBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKMatrixBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKMatrixCB</b></dt> 
<dd>allows the programmer to set a different widget input handler. The parameter <b>callbackFunction</b> is of type <i>MATRIXCB</i>. The default function is <i>CDKMatrixCallBack</i>.</dd> 
<dt><b>setCDKMatrixCell</b></dt> 
<dd>sets the contents of the cell located by the <b>row</b> and <b>col</b> pair. The value of the cell will be set to <b>value</b>.</dd> 
<dt><b>setCDKMatrixCells</b></dt> 
<dd>lets the programmer initialize elements of an existing matrix widget.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>info</b> is an array of <i>char *</i> which contains the cell information.</dd>
</dl> <ul> <li>The parameter <b>rows</b> has the number of rows</li> <li>The parameter <b>cols</b> has the number of columns</li> <li>The parameter <b>info</b> contains, while <b>columnLengths</b> has the lengths of the individual columns in <b>info</b>.</li>
</ul> <dl> 
<dt><b>setCDKMatrixHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKMatrixLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMatrixLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMatrixPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMatrixPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMatrixULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMatrixURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMatrixVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Moves one cell to the left.</td> </tr> <tr> <td>Right Arrow</td> <td>Moves the cell to the right.</td> </tr> <tr> <td>Tab</td> <td>Moves the cell to the right.</td> </tr> <tr> <td>Up Arrow</td> <td>Moves one cell up.</td> </tr> <tr> <td>Down Arrow</td> <td>Moves one cell down.</td> </tr> <tr> <td>Next Page</td> <td>Moves one page forward.</td> </tr> <tr> <td>Ctrl-F</td> <td>Moves one page forward.</td> </tr> <tr> <td>Prev Page</td> <td>Moves one page backward.</td> </tr> <tr> <td>Ctrl-B</td> <td>Moves one page backward.</td> </tr> <tr> <td>Ctrl-G</td> <td>Calls the function <b>jumpToCell</b> and requests which cell the user wishes to jump to.</td> </tr> <tr> <td>Ctrl-P</td> <td>Pastes whatever is in the paste buffer, into the current cell.</td> </tr> <tr> <td>Ctrl-K</td> <td>Cuts the contents from the current cell and saves a copy in the paste buffer.</td> </tr> <tr> <td>Ctrl-T</td> <td>Copies the contents of the current cell into the paste buffer.</td> </tr> <tr> <td>Ctrl-E</td> <td>Erases the contents of the current cell.</td> </tr> <tr> <td>Delete</td> <td>Deletes the character before the cursor, moves cursor left. There is no function to delete the character at the cursor since there are no functions for moving the cursor within the edited text.</td> </tr> <tr> <td>Backspace</td> <td>Deletes the character before cursor, moves cursor left.</td> </tr> <tr> <td>Ctrl-H</td> <td>Deletes the character before the cursor.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns 1. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns -1. This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
