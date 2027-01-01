---
title: "CDKgetDirectoryContents(3)"
name: "cdkgetdirectorycontents"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdkgetdirectorycontents/"
description: "cdk_util – Cdk utility functions"
---

<p>cdk_util – <i>Cdk</i> utility functions</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int CDKchdir (</b></dt> 
<dd> <pre><b>const char *</b><i>directory</i><b>);</b></pre> </dd> 
<dt><b>int CDKgetDirectoryContents (</b></dt> 
<dd> <pre><b>const char *</b><i>directory</i><b>,</b>
<b>char ***</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>int CDKopenFile (</b></dt> 
<dd> <pre><b>const char *</b><i>filename</i><b>,</b>
<b>char *</b><i>mode</i><b>);</b></pre> </dd> 
<dt><b>int CDKreadFile (</b></dt> 
<dd> <pre><b>const char *</b><i>filename</i><b>,</b>
<b>char ***</b><i>info</i><b>);</b></pre> </dd> 
<dt><b>void alignxy (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int *</b><i>xpos</i><b>,</b>
<b>int *</b><i>ypos</i><b>,</b>
<b>int </b><i>boxWidth</i><b>,</b>
<b>int </b><i>boxHeight</i><b>);</b></pre> </dd> 
<dt><b>chtype *char2Chtype (</b></dt> 
<dd> <pre><b>const char *</b><i>string</i><b>,</b>
<b>int *</b><i>length</i><b>,</b>
<b>int *</b><i>align</i><b>);</b></pre> </dd> 
<dt><b>EDisplayType char2DisplayType (</b></dt> 
<dd> <pre><b>const char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>int checkForLink (</b></dt> 
<dd> <pre><b>const char *</b><i>line</i><b>,</b>
<b>char *</b><i>filename</i><b>);</b></pre> </dd> 
<dt><b>char *chtype2String (</b></dt> 
<dd> <pre><b>const chtype *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>void deleteCursesWindow (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>);</b></pre> </dd> 
<dt><b>void enableCursesMarkup (</b></dt> 
<dd> <pre><b>boolean</b><i>flag</i><b>);</b></pre> </dd> 
<dt><b>void eraseCursesWindow (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>);</b></pre> </dd> 
<dt><b>int getListIndex (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>boolean </b><i>numbers</i><b>);</b></pre> </dd> 
<dt><b>char *getString (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>const char *</b><i>init</i><b>);</b></pre> </dd> 
<dt><b>int justifyString (</b></dt> 
<dd> <pre><b>int </b><i>fieldWidth</i><b>,</b>
<b>int </b><i>mesglen</i><b>,</b>
<b>int </b><i>justify</i><b>);</b></pre> </dd> 
<dt><b>int mode2Filetype (</b></dt> 
<dd> <pre><b>mode_t </b><i>fileMode</i><b>);</b></pre> </dd> 
<dt><b>void moveCursesWindow (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xdiff</i><b>,</b>
<b>int </b><i>ydiff</i><b>);</b></pre> </dd> 
<dt><b>int popupDialog (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>CDK_CONST char **</b><i>mesg</i><b>,</b>
<b>int </b><i>mesgCount</i><b>,</b>
<b>CDK_CONST char **</b><i>buttons</i><b>,</b>
<b>int </b><i>buttonCount</i><b>);</b></pre> </dd> 
<dt><b>void popupLabel (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>win</i><b>,</b>
<b>CDK_CONST char **</b><i>mesg</i><b>,</b>
<b>int </b><i>count</i><b>);</b></pre> </dd> 
<dt><b>void popupLabelAttrib (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>win</i><b>,</b>
<b>CDK_CONST char **</b><i>mesg</i><b>,</b>
<b>int </b><i>count</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>char *selectFile (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>const char *</b><i>title</i><b>);</b></pre> </dd> 
<dt><b>int setWidgetDimension (</b></dt> 
<dd> <pre><b>int </b><i>parentDim</i><b>,</b>
<b>int </b><i>proposedDim</i><b>,</b>
<b>int </b><i>adjustment</i><b>);</b></pre> </dd> 
<dt><b>void stripWhiteSpace (</b></dt> 
<dd> <pre><b>EStripType </b><i>stripType</i><b>,</b>
<b>char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>int viewFile (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>filename</i><b>,</b>
<b>CDK_CONST char **</b><i>buttons</i><b>,</b>
<b>int </b><i>buttonCount</i><b>);</b></pre> </dd> 
<dt><b>int viewInfo (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>info</i><b>,</b>
<b>int </b><i>size</i><b>,</b>
<b>CDK_CONST char **</b><i>buttons</i><b>,</b>
<b>int </b><i>buttonCount</i><b>,</b>
<b>boolean </b><i>interpret</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These are utility functions that one may use to initialize, build or customize widgets.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>CDKchdir</b></dt> 
<dd>Change working directory to the given path, possibly expanding tilde (~) and wildcards (*). It returns zero on success.</dd> 
<dt><b>CDKgetDirectoryContents</b></dt> 
<dd>opens and reads the contents of the given directory, filling the array <b>list</b> with the sorted contents of the directory. If the directory cannot be opened then it returns a value of -1.</dd> 
<dt><b>CDKopenFile</b></dt> 
<dd>Open the file, possibly expanding tilde (~) and wildcards (*). It returns a <b>FILE</b> pointer.</dd> 
<dt><b>CDKreadFile</b></dt> 
<dd>Read the file <i>filename</i>, load the contents into a dynamically allocated array, storing its address via <i>info</i>. It returns the number of lines read if the file could be opened, -1 otherwise.</dd> 
<dt><b>alignxy</b></dt> 
<dd>Aligns a box on the given <i>window</i> with the height and width given. See cdk_position (3) for the interpretation of the <i>xpos</i>, <i>ypos</i>, <i>boxWidth</i> and <i>boxHeight</i>, parameters.</dd> 
<dt><b>char2Chtype</b></dt> 
<dd>Translate a character <i>string</i> with embedded HTML-like format markers (e.g., “&lt;/X/Y&gt;Blah Blah”) to a null-terminated array of chtype's.</dd>
</dl> <ul> <li>The length of the array is stored via the <i>length</i> parameter.</li> <li>The <b>align</b> parameter contains justification information (LEFT, CENTER, RIGHT).</li>
</ul>
<dl> 
 
<dd>The caller is responsible for freeing the result.</dd>
<dd>See <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3) for details on formatting.</dd></dl>
<dl> 
<dt><b>char2DisplayType</b></dt> 
<dd>Lookup the given name in <i>string</i> and return the equivalent display type. See also <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd> 
<dt><b>checkForLink</b></dt> 
<dd>Check if the given <i>line</i> is of the form</dd>
</dl>
<p>&lt;F=<i>filename</i>&gt;</p>
<dl> 
 
<dd>If so, extract the filename from the line, storing it in the <i>filename</i> buffer (which must hold at least CDK_PATHMAX characters). Return nonzero if a filename is extracted.</dd>
</dl>
<dl> 
<dt><b>chtype2String</b></dt> 
<dd>Extract the characters and formatting information from a null-terminated array of chtype's <i>string</i>. A dynamically allocated string is returned.</dd>
<dd>See <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3) for details on Cdk's formatting.</dd> 
 
<dd>In addition, this function supports a feature needed to represent multi-line title strings returned by <b>getCdkTitle</b> (see <b><a href="/docs/linux/man/3-cdk_objs/">cdk_objs</a></b>(3)). Each newline separating lines in the title is represented by “&lt;#10&gt;” to allow Cdk to display the string in a text field.</dd></dl>
<dl> 
<dt><b>deleteCursesWindow</b></dt> 
<dd>Safely delete a given window, i.e., first check if the <i>window</i> parameter is nonnull.</dd> 
<dt><b>enableCursesMarkup</b></dt> 
<dd>Normally Cdk checks for HTML-like markup in character strings which it translates to curses strings with <b>char2Chtype</b>. Use this function to disable the feature temporarily.</dd> 
<dt><b>eraseCursesWindow</b></dt> 
<dd>Safely erase a given window, i.e., first check if the <i>window</i> parameter is nonnull.</dd> 
<dt><b>getListIndex</b></dt> 
<dd>Display a scrollable list of strings in a dialog, allow the user to select one. Return the index in the list of the value selected.</dd>
</dl> <ul> <li>The <i>list</i> parameter contains the strings to display; there are <i>listSize</i> strings in the list.</li> <li>If <i>numbers</i> is true, the displayed list items will be numbered.</li>
</ul> <dl> 
<dt><b>getString</b></dt> 
<dd>pops up an entry widget with</dd>
</dl> <ul> <li>a title supplied by the value of the <b>title</b> parameter,</li> <li>a label supplied by the <b>label</b> parameter, and</li> <li>an initial value supplied by the <b>initialValue</b> parameter.</li>
</ul> <dl> 
 
<dd>It returns a pointer to the value typed in or NULL if the widget was exited early.</dd>
</dl>
<dl> 
<dt><b>justifyString</b></dt> 
<dd>Given a string length <i>mesglen</i>, the available field width <i>fieldWidth</i> and a justification type <i>justify</i>, return the number of characters by which to shift the string.</dd> 
<dt><b>mode2Filetype</b></dt> 
<dd>Given a file protection mode <i>fileMode</i>, return ignoring the file-type bits, i.e., ignoring the corresponding permissions data.</dd> 
<dt><b>moveCursesWindow</b></dt> 
<dd>Move a given <i>window</i> by the amounts in <i>xdiff</i> and <i>ydiff</i>.</dd> 
<dt><b>popupDialog</b></dt> 
<dd>creates a quick pop-up dialog box. Pass in</dd>
</dl> <ul> <li>the message in the <b>mesg</b> parameter,</li> <li>the size of the message in the <b>mesgCount</b> parameter,</li> <li>the button labels in the <b>buttons</b> parameter and</li> <li>the number of buttons in the <b>buttonCount</b> parameter.</li>
</ul> <dl> 
 
<dd>The dialog box will be centered on the screen.</dd>
</dl>
<dl> 
<dt><b>popupLabel</b></dt> 
<dd>creates a quick pop-up label widget.</dd>
<dd>The message and the size of the message are passed in via the <b>mesg</b> and <b>count</b> parameters respectively.</dd> 
 
<dd>The label widget waits until the user hits a character and is centered on the screen.</dd></dl>
<dl> 
<dt><b>popupLabelAttrib</b></dt> 
<dd>Display a simple dialog with a list of <i>count</i> message strings <i>mesg</i>. Use the given <i>attribute</i> for the background of the dialog.</dd> 
<dt><b>selectFile</b></dt> 
<dd>Display a file-selection dialog. Return the selected filename, or null if none is selected. The caller should free the return-value.</dd> 
<dt><b>setWidgetDimension</b></dt> 
<dd>This is a helper function used to set the height/width of a widget:</dd>
</dl> <ul> <li>If the proposed dimension <i>proposedDim</i> is FULL or zero, the return value will be <i>parentDim</i>.</li> <li>If the proposed dimension <i>proposedDim</i> is positive,</li>
</ul> <ul> <li>and it is larger than <i>parentDim</i>, return <i>proposedDim</i>,</li> <li>otherwise return <i>proposedDim</i> plus <i>adjustment</i>.</li>
</ul> <ul> <li>If the proposed dimension <i>proposedDim</i> is negative, the return value will be <i>parentDim</i> plus <i>proposedDim</i>.</li> <li>Otherwise, the return value will be <i>proposedDim</i>.</li>
</ul> <dl> 
<dt><b>stripWhiteSpace</b></dt> 
<dd>Strip whitespace from the front and/or back of the given <i>string</i>.</dd>
<dd>The <i>stripType</i> parameter controls the type of stripping done: vFRONT, vBACK or vBOTH.</dd></dl>
<dl> 
<dt><b>viewFile</b></dt> 
<dd>Read the file specified by <i>filename</i> and display it in a CDKVIEWER window. The <i>title</i>, <i>buttons</i> and <i>buttonCount</i> are applied to the CDKVIEWER window.</dd>
</dl> <ul> <li>The viewer shows the contents of the file supplied by the <b>filename</b> value.</li> <li>The buttons on the file viewer are supplied by the <b>buttons</b> parameter.</li>
</ul> <dl> 
 
<dd>It returns the index of the button selected, or -1 if the file does not exist or if the widget was exited early.</dd>
</dl>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Strip_Type</b></td> <td>Result</td> </tr> <tr> <td>vFRONT</td> <td>This tells the function to remove all of the white space from the front of the given string.</td> </tr> <tr> <td>vBACK</td> <td>This tells the function to remove all of the white space from the back of the given string.</td> </tr> <tr> <td>vBOTH</td> <td>This tells the function to remove all of the white space from both the front and the back of the given string.</td> </tr>
</table>
<dl> 
<dt><b>viewInfo</b></dt> 
<dd>Display the list of strings in <i>info</i> in a CDKVIEWER window. The number of strings is given by <i>size</i>. The <i>title</i>, <i>buttons</i> and <i>buttonCount</i> are applied to the CDKVIEWER window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk_dialog/">cdk_dialog</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_misc/">cdk_misc</a></b>(3), <b><a href="/docs/linux/man/3-cdk_objs/">cdk_objs</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3).</p>
