---
title: "setCDKFselectBackgroundAttrib(3)"
name: "setcdkfselectbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkfselectbackgroundattrib/"
description: "cdk_fselect – Cdk file selector widget"
---

<p>cdk_fselect – <i>Cdk</i> file selector widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>char *activateCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void deleteFileCB (</b></dt> 
<dd> <pre><b>EObjectType </b><i>objectType</i><b>,</b>
<b>void *</b><i>object</i><b>,</b>
<b>void *</b><i>clientData</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKFselectBox (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char **getCDKFselectContents (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>widget</i><b>,</b>
<b>int *</b><i>size</i><b>);</b></pre> </dd> 
<dt><b>int getCDKFselectCurrentItem (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>widget</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKFselectDirAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char **getCDKFselectDirContents (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>int *</b><i>count</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKFselectDirectory (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKFselectFileAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKFselectFillerChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKFselectHighlight (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKFselectLinkAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKFselectSocketAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>char *injectCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKFSELECT *newCDKFselect (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>chtype </b><i>fieldAttribute</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>const char *</b><i>dirAttribute</i><b>,</b>
<b>const char *</b><i>fileAttribute</i><b>,</b>
<b>const char *</b><i>linkAttribute</i><b>,</b>
<b>const char *</b><i>sockAttribute</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselect (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>directory</i><b>,</b>
<b>chtype </b><i>fieldAttribute</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>const char *</b><i>dirAttribute</i><b>,</b>
<b>const char *</b><i>fileAttribute</i><b>,</b>
<b>const char *</b><i>linkAttribute</i><b>,</b>
<b>const char *</b><i>sockAttribute</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectBackgroundColor (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectBox (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectBoxAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectContents (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>widget</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectCurrentItem (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>widget</i><b>,</b>
<b>int </b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectDirAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>int setCDKFselectDirContents (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>);</b></pre> </dd> 
<dt><b>int setCDKFselectDirectory (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>directory</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectFileAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectFillerChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>filler</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectHighlight (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectHorizontalChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectLLChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectLRChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectLinkAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectSocketAttribute (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>const char *</b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectULChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectURChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKFselectVerticalChar (</b></dt> 
<dd> <pre><b>CDKFSELECT *</b><i>fselect</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk file selector widget creates a widget which allows a user to interact with the Unix file system. This widget allows the user to traverse the file system and even delete files. (See <i>NOTES</i> below for more information)</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKFselect</b></dt> 
<dd>activates the file selector widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>fselect</b> is a pointer to a non-NULL file selector widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a <i>char *</i> representing the information typed into the widget and the widget data <i>exitType</i> will be set to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered was <i>ESCAPE</i> then the function will return <i>NULL</i> pointer and the widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>deleteFileCB</b></dt> 
<dd>Prompts the user to confirm, and deletes the current item in the file-list.</dd> 
<dt><b>destroyCDKFselect</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKFselect</b></dt> 
<dd>draws the fselect widget on the screen. If the <b>box</b> option is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKFselect</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKFselectBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKFselectContents</b></dt> 
<dd>returns the directory-contents (which are formatted), and sets the number of entries via the <i>size</i> parameter.</dd> 
<dt><b>getCDKFselectCurrentItem</b></dt> 
<dd>returns the current position in the scroll-widget.</dd> 
<dt><b>getCDKFselectDirAttribute</b></dt> 
<dd>returns the attribute that directories are drawn with in the scrolling region of the widget.</dd> 
<dt><b>getCDKFselectDirContents</b></dt> 
<dd>returns the list of files and the corresponding count as a side-effect. If no files are found, this function returns zero, otherwise one.</dd> 
<dt><b>getCDKFselectDirectory</b></dt> 
<dd>returns the current directory of the widget.</dd> 
<dt><b>getCDKFselectFileAttribute</b></dt> 
<dd>returns the attribute that plain files are drawn with in the scrolling region of the widget.</dd> 
<dt><b>getCDKFselectFillerChar</b></dt> 
<dd>returns the character being used as the filler character in the entry field portion of the widget.</dd> 
<dt><b>getCDKFselectHighlight</b></dt> 
<dd>returns the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>getCDKFselectLinkAttribute</b></dt> 
<dd>returns the attribute that symbolic links are drawn with in the scrolling region of the widget.</dd> 
<dt><b>getCDKFselectSocketAttribute</b></dt> 
<dd>returns the attribute that sockets are drawn with in the scrolling region of the widget.</dd> 
<dt><b>injectCDKFselect</b></dt> 
<dd>injects a single character into the widget. The parameter <b>fselect</b> is a pointer to a non-NULL file selector widget. The parameter <b>character</b> is the character to inject into the widget. The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a <i>char *</i> representing the information typed into the widget. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKFselect</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <ul> <li>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</li> <li>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</li>
</ul>
<dl> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2). Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKFselect</b></dt> 
<dd>creates an fselect widget and returns a pointer to it. Parameters:</dd>
</dl> <ul> <li>The <b>screen</b> parameter is the screen you wish this widget to be placed in.</li> <li>The parameter <b>xpos</b> controls the placement of the object along the horizontal axis. This parameter may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li><b>ypos</b> controls the placement of the object along the vertical axis. It may be an integer value or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li><b>height</b> and <b>width</b> control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</li> <li><b>title</b> is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</li> <li><b>label</b> is the text to use as the label of the file selector.</li> <li><b>fieldAttribute</b> is the attribute of the entry field at the top of the widget;</li> <li><b>fillerCharacter</b> is the filler character for the entry field.</li> <li><b>highlight</b> is the highlight attribute on the scrolling list.</li> <li><b>dirAttribute</b>, <b>fileAttribute</b>, <b>linkAttribute</b> and <b>sockAttribute</b> are the attributes of directories, files, links, and sockets found in the directory list.</li> <li><b>box</b> is true if the widget should be drawn with a box around it.</li> <li><b>shadow</b> turns the shadow on or off around this widget.</li>
</ul> <dl> 
 
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd>
</dl>
<dl> 
<dt><b>positionCDKFselect</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKFselect</b></dt> 
<dd>lets the programmer modify certain elements of an existing fselect widget. The parameter names correspond to the same parameter names listed in the <b>newCDKFselect</b> function.</dd> 
<dt><b>setCDKFselectBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKFselectBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKFselectBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKFselectBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKFselectContents</b></dt> 
<dd>sets the contents of the widget.</dd> 
<dt><b>setCDKFselectCurrentItem</b></dt> 
<dd>set the current position in the scroll-widget.</dd> 
<dt><b>setCDKFselectDirAttribute</b></dt> 
<dd>sets the attribute that directories will be drawn with in the scrolling region of the widget. <b><b>setCDKFselectDirContents</b></b> This creates a list of the files in the current directory. See <b>getCDKFselectDirContents.</b></dd> 
<dt><b>setCDKFselectDirectory</b></dt> 
<dd>sets the current directory of the widget.</dd> 
<dt><b>setCDKFselectFileAttribute</b></dt> 
<dd>sets the attribute that plain files will be drawn with in the scrolling region of the widget.</dd> 
<dt><b>setCDKFselectFillerChar</b></dt> 
<dd>sets the character to use when drawing the entry field portion of the widget.</dd> 
<dt><b>setCDKFselectHighlight</b></dt> 
<dd>sets the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>setCDKFselectHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKFselectLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKFselectLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKFselectLinkAttribute</b></dt> 
<dd>sets the attribute that symbolic links will be drawn with in the scrolling region of the widget.</dd> 
<dt><b>setCDKFselectSocketAttribute</b></dt> 
<dd>sets the attribute that sockets will be drawn with in the scrolling region of the widget.</dd> 
<dt><b>setCDKFselectULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKFselectURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKFselectVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. Since this widget is built from both the scrolling list widget and the entry field widget, the key bindings are the same for the respective fields. The extra key bindings are listed below.</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>CTRL-^</td> <td>Displays statistics about the current filename.</td> </tr> <tr> <td>Tab</td> <td>Tries to complete the current filename.</td> </tr> <tr> <td>Up Arrow</td> <td>Scrolls the scrolling list up one line.</td> </tr> <tr> <td>Down Arrow</td> <td>Scrolls the scrolling list down one line.</td> </tr> <tr> <td>Page Up</td> <td>Scrolls the scrolling list up one page.</td> </tr> <tr> <td>CTRL-B</td> <td>Scrolls the scrolling list up one page.</td> </tr> <tr> <td>Page Down</td> <td>Scrolls the scrolling list down one page.</td> </tr> <tr> <td>CTRL-F</td> <td>Scrolls the scrolling list down one page.</td> </tr> <tr> <td>Return</td> <td>Returns the filename in the entry field of the file selector. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns a <i>NULL</i> pointer. It also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr>
</table> <h2>NOTES</h2>
<p>This widget is created from the scrolling list widget, and the entry field widget. This is a good example on how to build your own widgets using the base widgets provided in this distribution. In order for you to delete files using the file selector, you must add the following call into your program. (the character X is the character you wish to use to tell the file selector you want to delete a file.)</p>
<p><b>bindCDKObject (vSCROLL, fselect-&gt;filelist, X, deleteFile, fselect);</b></p><p>where <b>fselect</b> is a pointer to the object. This was originally turned on, but I thought it better to put the control of file deletion on an 'as-need' basis.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
