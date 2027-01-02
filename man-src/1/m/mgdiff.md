---
title: "mgdiff(1)"
name: "mgdiff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgdiff/"
description: "mgdiff – Motif-based graphical file difference browser"
---

<p>mgdiff – Motif-based graphical file difference browser</p> <h2>SYNOPSIS</h2>
<pre><code>mgdiff [-toolkitoption ...] [-quit] [-file name] [-args diffargs] [file1 file2]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mgdiff</i> is a graphical front end to the <i>diff</i> command. It permits the user to view the differences between two ASCII files in context and, optionally, to write out a third file which is the user-defined merging of those two files. It is inspired by a similar program, called <i>gdiff,</i> which runs only on Silicon Graphics workstations and for which source code is not provided.</p>
<p>The program takes as arguments various flags (described in the next section) and the names of two files to compare. Either filename (but not both) may be given as '-' to use standard input instead.</p>
<p>The resulting display consists mostly of two panes of text; the one on the left is the first file specified and the one on the right is the second file specified. Between and below the text panes are scrollbars that permit changing the visible portions of the two files being compared. In addition, the program implements the Scrolled Region recommendations of Section 2.3.4 of the OSF/Motif Style Guide (release 1.1), meaning that the arrow and paging keys will work to scroll as well. Above each text pane is the name of the file in that text pane and the line number in the file which is being displayed.</p>
<p>The text in each of the text panes is divided into blocks of lines which are color-coded with one of five different colors. This indicates that the block:</p>
<dl> 
 
<dd>differs between the two files</dd> 
 
<dd>is identical between the two files</dd> 
 
<dd>has been inserted in one file or the other</dd> 
 
<dd>is for display purposes (to match an inserted block in the other file)</dd> 
 
<dd>has been selected by the user (for writing to a merged file)</dd>
</dl>
<p>These colors can be modified by the user via X resources; see the RESOURCES section of this manual page. A legend display of the colors and their meanings is available using the Help menu.</p>
<p>On the right-hand side of the display is an overview area; this shows the files in their entirety. The sliders in the overview area track the lines being displayed in the text panes.</p>
<p>At the top of the display is a Motif menu bar; those functions are discussed in the MENUS section of this manual page.</p>
<p>Earlier versions of this program (pre 2003) only allowed the selection of the left hand side difference or the right hand side difference. It also would not allow a file to be saved with unselected blocks. The current version allows the user to select both sides of a difference by selecting blocks using the middle mouse button. When both sides of a difference are selected both blocks will be saved to the merged file and marked in a similar manner to the way <i>CVS</i> marks merges that require manual resolution of conflicting changes. In addition, the current version also allows saving of a merged file with unselected blocks. In this case, the merged file will contain neither the left hand side nor the right hand side of the unselected blocks.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-toolkitoption</b></dt> 
<dd>These are the standard options accepted by all applications that use the X Toolkit Intrinsics. See the OPTIONS section in the <b>X</b>(1) manual page.</dd> 
<dt><b>-quit</b></dt> 
<dd>This option sets the resource <i>Mgdiff.quitIfSame</i> to &quot;true&quot;. This will cause the program to exit immediately without bringing up a window if the two files have no differences (as determined by the <i>diff</i> command).</dd> 
<dt><b>-args</b> <i>diffargs</i></dt> 
<dd>This option sets the resource <i>Mgdiff.diffArgs</i> to the value of the <i>diffargs</i> argument. These flags are passed to the <i>diff</i> command that actually computes the differences between the two files. Since any argument can be passed, it is possible to specify flags that cause the <i>diff</i> command to fail or to generate output in a different format that will cause <i>mgdiff</i> to fail. For most versions of <i>diff,</i> only three flags make any sense. The first is '-b'; this causes <i>diff</i> to ignore trailing blanks (spaces and tabs) and to treat all other strings of blanks as equivalent. The second flag is '-w'; this ignores blanks and treats strings of blanks as equivalent. The last flag is '-i'; this ignores case when comparing letters.</dd> 
<dt><b>-file</b> <i>name</i></dt> 
<dd>This command sets the resource <i>Mgdiff.filename</i> to the value of the <i>name</i> argument. <i>mgdiff</i> uses this string to display over a file read from standard input.</dd>
</dl> <h2>MENUS</h2>
<p>The menubar contains the following menu topics as CascadeButtons: <b>File</b>, <b>View</b>, <b>Select</b>, <b>Options</b> and <b>Help</b>. The rest of this section discusses each menu entry, showing it's name and accelerator, if any.</p>

<dl> 
<dt><b>File</b></dt> 

</dl>
<p>This pulldown menu controls file access:</p> <dl> 
<dt><b>Open...</b></dt> 
<dd><b>Ctrl+O</b></dd>
</dl>
<p>Brings up the &quot;Open Files&quot; FileSelectionDialog to allow the user to open two files for comparison.</p>
<dl> 
<dt><b>Open Left...</b></dt> 
<dd><b>Ctrl+L</b></dd>
</dl>
<p>Brings up the &quot;Open File&quot; FileSelectionDialog to allow the user to specify a file to open and compare with the already opened right-hand file.</p>
<dl> 
<dt><b>Open Right...</b></dt> 
<dd><b>Ctrl+R</b></dd>
</dl>
<p>Brings up the &quot;Open File&quot; FileSelectionDialog to allow the user to specify a file to open and compare with the already opened left-hand file.</p>
<dl> 
<dt><b>Reload Both</b></dt> 
<dd><b>Meta+R</b></dd>
</dl>
<p>Re-runs diff on both the currently opened files.</p>
<dl> 
<dt><b>Save As...</b></dt> 
<dd><b>Ctrl+S</b></dd>
</dl>
<p>Brings up the &quot;Save File&quot; FileSelectionDialog to allow the user to specify an output file for writing the merged file; this is an application modal dialog. The program will allow the user to overwrite an existing file but pops up a QuestionDialog to allow the user to cancel the operation if desired. If there are any unselected areas of difference between the two files the user is asked whether they want to continue or cancel the operation. If the user continues, the output file will contain none of the unselected blocks.</p>
<dl> 
<dt><b>Save As Left...</b></dt> 

</dl>
<p>Saves the merged file to the location given by the left hand side file location. The user will be asked if they are sure they wish the existing file to be overwritten. As with the &quot;Save As&quot;, if there are any unselected areas of difference between the two files the user asked whether they want to continue or cancel the operation. If the user continues, the output file will contain none of the data in the unselected blocks.</p>
<dl> 
<dt><b>Save As Right...</b></dt> 

</dl>
<p>Saves the merged file to the location given by the right hand side file location. The user will be asked if they are sure they wish the existing file to be overwritten. As with the &quot;Save As&quot;, if there are any unselected areas of difference between the two files the user asked whether they want to continue or cancel the operation. If the user continues, the output file will contain none of the data in the unselected blocks.</p>
<dl> 
<dt><b>Exit</b></dt> 
<dd><b>Ctrl+C</b></dd>
</dl>
<p>Exits the program immediately.</p> 
<dl> 
<dt><b>View</b></dt> 

</dl>
<p>This pulldown menu contains commands for moving through the files.</p> <dl> 
<dt><b>Previous</b></dt> 
<dd><b>Ctrl+P</b></dd>
</dl>
<p>Scrolls both file views so that the previous area of difference is <i>Mgdiff.linesOfContext</i> lines from the top of the application window.</p>
<dl> 
<dt><b>Next</b></dt> 
<dd><b>Ctrl+N</b></dd>
</dl>
<p>Scrolls both file views so that the next area of difference is <i>Mgdiff.linesOfContext</i> lines from the top of the application window.</p>
<dl> 
<dt><b>Next Unselected</b></dt> 
<dd><b>Ctrl+U</b></dd>
</dl>
<p>Scrolls both file views so that the next unselected area of difference is <i>Mgdiff.linesOfContext</i> lines from the top of the application window.</p> 
<dl> 
<dt><b>Select</b></dt> 

</dl>
<p>The two files being compared can be optionally merged into one file. To do this, the user must select for each area of difference between the two files which version should be written to the merged file. The menu entries in this pulldown menu allow the user to select or unselect differences in groups rather than individually.</p> <dl> 
<dt><b>Left All</b></dt> 

</dl>
<p>For all areas of difference between the two files select the left-hand file version.</p>
<dl> 
<dt><b>Right All</b></dt> 

</dl>
<p>For all areas of difference between the two files select the right-hand file version.</p>
<dl> 
<dt><b>Unselect All</b></dt> 

</dl>
<p>Unselects all areas of difference in both files.</p> 
<dl> 
<dt><b>Options</b></dt> 

</dl>
<p>This pulldown menu controls miscellaneous appearance and/or behavior options.</p> <dl> 
<dt><b>Overview</b></dt> 
<dd><b>Ctrl+W</b></dd>
</dl>
<p>This menu entry toggles the presence of the overview area on the right-hand side of the application window. The default value for this toggle is controlled by a resource, <i>Mgdiff.overview</i>, which is described in the RESOURCES section.</p>
<dl> 
<dt><b>Horizontal Scrollbar</b></dt> 
<dd><b>Ctrl+H</b></dd>
</dl>
<p>This menu entry toggles the presence of the horizontal scrollbar at the bottom of the application window. The default value for this toggle is controlled by a resource, <i>Mgdiff.horzScrollbar</i>, which is described in the RESOURCES section.</p>
<dl> 
<dt><b>Drag Scroll</b></dt> 
<dd><b>Ctrl+D</b></dd>
</dl>
<p>This menu entry toggles the behaviour of the scrollbars in the application window. When set, dragging the slider of a scrollbar results in a immediate change in the view of the text being compared. When unset, the view is only changed at the end of a slider drag (when the mouse button is released.) This setting might be preferred on a slower X server. The default value for this toggle is controlled by a resource, <i>Mgdiff.dragScroll</i>, which is described in the RESOURCES section.</p> 
<dl> 
<dt><b>Help</b></dt> 

</dl>
<p>This pulldown menu displays commands for obtaining help on or information about <i>mgdiff</i>.</p> <dl> 
<dt><b>Version...</b></dt> 
<dd><b>Ctrl+V</b></dd>
</dl>
<p>Brings up an InformationDialog with author and version information.</p>
<dl> 
<dt><b>Manual Page...</b></dt> 
<dd><b>Ctrl+M</b></dd>
</dl>
<p>Brings up a DialogShell with a ScrolledText widget containing this manual page. The command for generating this is customizable via a resource, <i>Mgdiff.manCommand</i>, which is described in the RESOURCES section.</p>
<dl> 
<dt><b>Color Legend...</b></dt> 
<dd><b>Ctrl+G</b></dd>
</dl>
<p>Brings up a DialogShell which summarizes the use of color in encoding the types of differences between the two files being compared.</p>  <h2>OTHER DISPLAYS/CONTROLS</h2>
<p>You can move directly to a particular spot in the two files by using <b>BDrag</b> in the overview area.</p>
<p>The program uses what the OSF/Motif Style Guide calls &quot;multiple selection&quot; to select individual blocks for writing to a merged file. Clicking <b>BSelect</b> on an unselected block adds it to the list of selected blocks. Clicking <b>BSelect</b> on a selected block removes it from the list of selected blocks. In addition, Clicking <b>BSelect</b> on an unselected block which is opposite a selected block (in the other text panes) removes the selected block from the list of selected blocks.</p>
<p>The numbers in the small boxes next to the file names are the line numbers of the lines at the top of the text panes.</p>
 <h2>WIDGETS</h2>
<p>What follows is the hierarchy of Motif widgets, as generated by <b><a href="/docs/linux/man/1-editres/">editres</a></b>(1). The hierarchical structure of the widget tree is reflected in the indentation. Each line consists of the widget class name followed by the widget instance name. This information might be useful if you wish to customize the appearance of the program via resource settings.</p>

<pre>Mgdiff  mgdiff
	XmMainWindow  mainw
		XmSeparatorGadget  MainWinSep1
		XmSeparatorGadget  MainWinSep2
		XmSeparatorGadget  MainWinSep3
		XmRowColumn  menubar
			XmCascadeButtonGadget  button_0
			XmCascadeButtonGadget  button_1
			XmCascadeButtonGadget  button_2
			XmCascadeButtonGadget  button_3
			XmCascadeButtonGadget  button_4
			XmMenuShell  popup_file_menu
				XmRowColumn  select_menu
					XmPushButtonGadget  button_0
					XmPushButtonGadget  button_1
					XmSeparatorGadget  separator_0
					XmPushButtonGadget  button_2
				XmRowColumn  file_menu
					XmPushButtonGadget  button_0
					XmPushButtonGadget  button_1
					XmPushButtonGadget  button_2
					XmPushButtonGadget  button_3
					XmPushButtonGadget  button_4
					XmSeparatorGadget  separator_0
					XmPushButtonGadget  button_5
					XmPushButtonGadget  button_6
					XmSeparatorGadget  separator_1
					XmPushButtonGadget  button_7
				XmRowColumn  options_menu
					XmToggleButtonGadget  button_0
					XmToggleButtonGadget  button_1
					XmToggleButtonGadget  button_2
				XmRowColumn  help_menu
					XmPushButtonGadget  button_0
					XmPushButtonGadget  button_1
					XmPushButtonGadget  button_2
				XmRowColumn  view_menu
					XmPushButtonGadget  button_0
					XmPushButtonGadget  button_1
					XmPushButtonGadget  button_2
		XmForm  form1
			XmFrame  frame1
				XmForm  form3
					XmScrollBar  sbl
					XmDrawingArea  dam
					XmScrollBar  sbr
			XmFrame  frame2
				XmForm  form4
					XmForm  form2
						XmScrollBar  sb
						XmForm  form21
							XmFrame  frame3
								XmLabel  fnamel
							XmFrame  frame31
								XmTextField  linenuml
						XmForm  form22
							XmFrame  frame4
								XmLabel  fnamer
							XmFrame  frame41
								XmTextField  linenumr
						XmDrawingArea  textl
						XmDrawingArea  textr
					XmScrollBar  sbh
	XmDialogShell  version_popup
		XmMessageBox  version
			XmLabelGadget  symbol
			XmLabelGadget  
			XmSeparatorGadget  separator
			XmPushButtonGadget  OK
			XmPushButtonGadget  Cancel
			XmPushButtonGadget  Help
	XmDialogShell  manualpage_popup
		XmForm  manualpage
			XmPanedWindow  pane
				XmScrolledWindow  help_textSW
					XmScrollBar  vbar
					XmText  help_text
				XmForm  form2a
					XmPushButton  OK
				XmSash  sash
				XmSeparatorGadget  separator
				XmSash  sash
				XmSeparatorGadget  separator
	XmDialogShell  legend_popup
		XmForm  legend
			XmPanedWindow  pane
				XmRowColumn  rc
					XmLabel  label1
					XmLabel  label2
					XmLabel  label3
					XmLabel  label4
					XmLabel  label5
				XmForm  form2a
					XmPushButton  OK
				XmSash  sash
				XmSeparatorGadget  separator
				XmSash  sash
				XmSeparatorGadget  separator
	XmDialogShell  werror_popup
		XmMessageBox  werror
			XmLabelGadget  symbol
			XmLabelGadget  
			XmSeparatorGadget  separator
			XmPushButtonGadget  OK
			XmPushButtonGadget  Cancel
			XmPushButtonGadget  Help</pre>
 <h2>X RESOURCES</h2>
<dl> 
<dt><b>Mgdiff.diffForeground:</b></dt> 
<dd><b>black</b></dd> 
<dt><b>Mgdiff.diffBackground:</b></dt> 
<dd><b>yellow</b></dd>
</dl>
<p>These colors are for blocks which differ between files.</p>

<dl> 
<dt><b>Mgdiff.sameForeground:</b></dt> 
<dd><b>black</b></dd> 
<dt><b>Mgdiff.sameBackground:</b></dt> 
<dd><b>grey</b></dd>
</dl>
<p>These colors are for blocks which are identical between files.</p>

<dl> 
<dt><b>Mgdiff.insertForeground:</b></dt> 
<dd><b>black</b></dd> 
<dt><b>Mgdiff.insertBackground:</b></dt> 
<dd><b>orange</b></dd>
</dl>
<p>These colors are for blocks which have been inserted in one file.</p>

<dl> 
<dt><b>Mgdiff.blankForeground:</b></dt> 
<dd><b>black</b></dd> 
<dt><b>Mgdiff.blankBackground:</b></dt> 
<dd><b>grey66</b></dd>
</dl>
<p>These colors are for blocks which are for display purposes.</p>

<dl> 
<dt><b>Mgdiff.selectForeground:</b></dt> 
<dd><b>black</b></dd> 
<dt><b>Mgdiff.selectBackground:</b></dt> 
<dd><b>light slate blue</b></dd>
</dl>
<p>These colors are for blocks which have been selected by the user.</p>

<dl> 
<dt><b>Mgdiff.font:</b></dt> 
<dd><b>7x13bold</b></dd>
</dl>
<p>Font for displaying text blocks.</p>

<dl> 
<dt><b>Mgdiff.dragScroll:</b></dt> 
<dd><b>true</b></dd>
</dl>
<p>Set to true if scrollbar dragging should cause immediate changes in the viewed text, and false if the view should only change after the scrollbar has been moved.</p>

<dl> 
<dt><b>Mgdiff.overview:</b></dt> 
<dd><b>true</b></dd>
</dl>
<p>Set to true if the file overview section should appear.</p>

<dl> 
<dt><b>Mgdiff.horzScrollbar:</b></dt> 
<dd><b>true</b></dd>
</dl>
<p>Set to true if the horizontal scrollbar should appear.</p>

<dl> 
<dt><b>Mgdiff.linesOfContext:</b></dt> 
<dd><b>3</b></dd>
</dl>
<p>Number of lines that should appear above a difference block gotten to using the Previous or Next commands. Should be greater or equal to zero.</p>

<dl> 
<dt><b>Mgdiff.manCommand:</b></dt> 
<dd><b>(man mgdiff | col -b) 2&gt;&amp;1</b></dd>
</dl>
<p>The command (or pipeline) used to produce a formatted manual page without escape codes.</p>

<dl> 
<dt><b>Mgdiff.diffCommand:</b></dt> 
<dd><b>diff</b></dd>
</dl>
<p>The <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) compatible command to use for calculating differences between text files.</p>

<dl> 
<dt><b>Mgdiff.diffArgs:</b></dt> 
<dd><b> </b></dd>
</dl>
<p>The arguments to be provided to the <i>diff</i> command. This resource can also be set via the <i>-args</i> command line option.</p>

<dl> 
<dt><b>Mgdiff.quitIfSame:</b></dt> 
<dd><b>false</b></dd>
</dl>
<p>If the two files have no differences (as determined by the <i>diff</i> command) then exit immediately without bringing up a window. This resource can also be set to &quot;true&quot; via the <i>-quit</i> command line option.</p>

<dl> 
<dt><b>Mgdiff.filename:</b></dt> 
<dd><b>(stdin)</b></dd>
</dl>
<p><i>mgdiff</i> uses this string to display over a file read from standard input. This resource can also be set via the <i>-file</i> command line option.</p>
 <h2>DIAGNOSTICS</h2>
<p>Returns the exit status generated by the <i>diff</i> command. This is usually 0 for no differences, 1 for some differences and 2 for errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b>X</b>(1)</p> <h2>RESTRICTIONS</h2>
<p>Using <b>BDrag</b> in the overview area doesn't work well when drag scrolling is turned off.</p>
<p>Doesn't support monochrome displays.</p>
<p>Input lines longer than BUFSIZ (see /usr/include/stdio.h) are silently truncated.</p>
<p>The code for parsing and passing arguments to the <i>diff</i> command assumes arguments are delimited by white space and does not do any quote processing.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1994, Daniel Williams <br/> Copyright (c) 2003, Erik de Castro Lopo <br/> See <b>X (1)</b> for a full statement of rights and permissions.</p> <h2>AUTHORS</h2>
<p>Daniel Williams (dan@sass.com) <br/> Erik de Castro Lopo (erikd AT mega-nerd DOT com) added &quot;<b>Save as Left/Right</b>&quot; and saving both and neither sides.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>To Andrew C. Myers for writing <i>gdiff.</i></p>
