---
title: "TixIntro(3)"
name: "tixintro"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixintro/"
description: "TixIntro – Introduction to the Tix library"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>TixIntro - Introduction to the Tix library</p> <h2>DESCRIPTION</h2>
<p>Tix, which stands for Tk Interface Extension, is an extension library for Tcl/Tk. Tix adds many new widgets, image types and other commands that allows you to create compelling Tcl/Tk-based GUI applications.</p>
<p>One advantage of Tix over other Tk widget libraries is many of the Tix standard widgets are implemented in native code. This enhances performance and provides native look-and-feel for your applications.</p>
<p>This version of Tix works with Tcl/Tk version 8.0 or above. If Tix has been installed properly on your system, you can load the package into any Tk script by invoking the command package require Tix After this command has successfully returned, you can start using the functionalities of the Tix library. See the <b>EXAMPLES</b> section below for example scripts that use Tix.</p>
<p>If the &quot;package require Tix&quot; command fails, you probably need to install a new copy of Tix on your system. You can download the latest version of Tix from the web site http://tix.sourceforge.net/.</p> <h2>STANDARD WIDGETS</h2>
<p>Tix includes the following standard widgets which, like their counterparts in Tk, are implemented in native code to achieve high performance and native look-and-feel.</p>
<dl> 
<dt><b>tixGrid</b></dt> 
<dd>The <b>tixGrid</b> widget displays items in a spread-sheet format.</dd> 
<dt><b>tixHList</b></dt> 
<dd>Hierarchical listbox widget. This widget display entries in a tree-like format.</dd> 
<dt><b>tixInputOnly</b></dt> 
<dd>A transparent window that can be used to cover another widget so as to disable mouse input.</dd> 
<dt><b>tixNBFrame</b></dt> 
<dd>The <b>tixNBFrame</b> widget is used internally by the <b>tixNoteBook</b> widget to display choices among a set of overlapping pages.</dd> 
<dt><b>tixTList</b></dt> 
<dd>Tabular listbox widget. This widget is similar to the built-in Tk <b>listbox</b> widget but provides more flexibility in displaying the list entries.</dd>
</dl> <h2>MEGA WIDGETS</h2>
<p>Tix provides many new types of <i>mega widgets</i>: these are widgets that are composed of built-in Tk widgets and the Tix standard widgets mentioned above.</p>
<dl> 
<dt><b>tixBalloon</b></dt> 
<dd>The <b>tixBalloon</b> widget provides context-sensitive on-screen help.</dd> 
<dt><b>tixButtonBox</b></dt> 
<dd>A convenience class for creating a box of <b>button</b> widgets.</dd> 
<dt><b>tixCheckList</b></dt> 
<dd>A subclass of <b>tixTree</b> that presents single- or multiple choices to the user in a tree-like format.</dd> 
<dt><b>tixComboBox</b></dt> 
<dd>A combination of the <b>listbox</b> and <b>entry</b> widgets that allows the user to input an item by typing or by selecting from a list of items.</dd> 
<dt><b>tixControl</b></dt> 
<dd>The <b>tixControl</b> widget allows the user to adjust a value using arrow buttons.</dd> 
<dt><b>tixDirList</b></dt> 
<dd>A directory selection widget that displays the file system as a cascading list.</dd> 
<dt><b>tixDirSelectDialog</b></dt> 
<dd>A dialog for selecting a directory. <i>This widget is</i> <i>deprecated.</i> Use <b>tk_chooseDirectory</b> instead.</dd> 
<dt><b>tixDirTree</b></dt> 
<dd>A directory selection widget that displays the file system in a tree format.</dd> 
<dt><b>tixExFileSelectBox</b></dt> 
<dd>A widget for selecting a file. <i>This widget is</i> <i>deprecated.</i> Use <b>tk_getOpenFile</b> instead.</dd> 
<dt><b>tixExFileSelectDialog</b></dt> 
<dd>A dialog for selecting a file. <i>This widget is</i> <i>deprecated.</i> Use <b>tk_getOpenFile</b> instead.</dd> 
<dt><b>tixFileEntry</b></dt> 
<dd>A special entry widget that allows the user to choose a file by typing in its name or by selecting from a file dialog.</dd> 
<dt><b>tixFileSelectBox</b></dt> 
<dd>A widget for selecting a file. <i>This widget is</i> <i>deprecated.</i> Use <b>tk_getOpenFile</b> instead.</dd> 
<dt><b>tixFileSelectDialog</b></dt> 
<dd>A dialog for selecting a file. <i>This widget is</i> <i>deprecated.</i> Use <b>tk_getOpenFile</b> instead.</dd> 
<dt><b>tixLabelEntry</b></dt> 
<dd>A convenience class for creating an <b>entry</b> with an associated <b>label</b> widget.</dd> 
<dt><b>tixLabelFrame</b></dt> 
<dd>A labelled <b>frame</b> widget for grouping together a set of related widgets.</dd> 
<dt><b>tixListNoteBook</b></dt> 
<dd>The <b>tixListNoteBook</b> widget allows the user to choose from a set of over-lapping pages by selecting from a list box.</dd> 
<dt><b>tixMeter</b></dt> 
<dd>The <b>tixMeter</b> widget displays a bar graph to indicate progress.</dd> 
<dt><b>tixNoteBook</b></dt> 
<dd>The <b>tixNoteBook</b> widget allows the user to choose from a set of over-lapping pages with a tabbed notebook metaphore.</dd> 
<dt><b>tixOptionMenu</b></dt> 
<dd>The <b>tixOptionMenu</b> widget allows the user to choose a value from a pop-up menu.</dd> 
<dt><b>tixPanedWindow</b></dt> 
<dd>The <b>tixPanedWindow</b> widgets allows the user to adjust the visible size of several <b>frame</b> widgets with handle bars.</dd> 
<dt><b>tixPopupMenu</b></dt> 
<dd>The <b>tixPopupMenu</b> widget can be used to implement context-sensitive pop-up menu.</dd> 
<dt><b>tixScrolledHList</b></dt> 
<dd>A <b>tixHList</b> widget with smart scrollbars. Like other Tix scrolled widgets, the scroll bars can be displayed on an as-needed basis.</dd> 
<dt><b>tixScrolledListBox</b></dt> 
<dd>A Tk <b>listbox</b> widget with smart scrollbars.</dd> 
<dt><b>tixScrolledText</b></dt> 
<dd>A Tk <b>text</b> widget with smart scrollbars.</dd> 
<dt><b>tixScrolledWindow</b></dt> 
<dd>A Tk <b>frame</b> widget with smart scrollbars.</dd> 
<dt><b>tixSelect</b></dt> 
<dd>The <b>tixSelect</b> widget uses a set of buttons to present single- or multiple selection options to the user.</dd> 
<dt><b>tixStdButtonBox</b></dt> 
<dd>A subclass of <b>tixButtonBox</b> that provides four standard buttons (OK, Apply, Cancel Help) for Motif(TM)-like dialog boxes.</dd> 
<dt><b>tixTree</b></dt> 
<dd>A subclass of <b>tixScrolledHList</b> that supports expanding and collapsing of entries in a hierarchical list.</dd>
</dl> <h2>DISPLAY ITEMS</h2>
<p>Three Tix standard widgets <b>tixGrid</b>, <b>tixHList</b> and <b>tixTList</b> support the <i>Display Items</i> mechanism. Display items are created by the widget command of these standard widgets. You can customize the items using <i>styles</i> objects.</p>
<dl> 
<dt><b>tixDisplayStyle</b></dt> 
<dd>Create style objects to customize display items.</dd>
</dl> <h2>IMAGE TYPES</h2>
<p>Tix provides two additional image types to the Tk <b>image</b> framework.</p>
<dl> 
<dt><b>compound</b></dt> 
<dd>The <b>compound</b> image type allows you to combine images, widgets, and text strings into a single Tk <b>image</b> object.</dd> 
<dt><b>pixmap</b></dt> 
<dd>The <b>pixmap</b> image type supports the XPM format.</dd>
</dl> <h2>OTHER COMMANDS</h2>
<p>The following Tcl command are also included in the Tix library to perform various functions.</p>
<dl> 
<dt><b>tixDestroy</b></dt> 
<dd>Destroy Tix objects instances of classes defined by <b>tixClass</b> construct.</dd> 
<dt><b>tixForm</b></dt> 
<dd>A geometry manager based on attachment rules. <i>This geometry manager</i> <i>is deprecated</i>. Use the Tk <b>grid</b> geometry manager instead.</dd> 
<dt><b>tixMwm</b></dt> 
<dd>A command to communicate with the Mwm, the Motif(TM) Window Manager. Works on Unix only.</dd> 
<dt><b>tix</b></dt> 
<dd>The <b>tix</b> command controls the Tix application context.</dd> 
<dt><b>tixGetBoolean</b></dt> 
<dd>The <b>tixGetBoolean</b> command converts a string to a boolean value.</dd> 
<dt><b>tixGetInt</b></dt> 
<dd>The <b>tixGetInt</b> command converts a string to a integer value.</dd> 
<dt><b>tixUtils</b></dt> 
<dd>The <b>tixUtils</b> manual page describes some utility Tix commands.</dd>
</dl> <h2>EXECUTABLE PROGRAM</h2>
<dl> 
<dt><b>tixwish</b></dt> 
<dd>The <b>tixwish</b> program can be used to execute Tix-based applications. <b>tixwish</b> <i>is deprecated</i>. You shuld use the standard wish program from Tk and access Tix via the &quot;package require Tix&quot; command.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is an example script that uses a <b>tixTree</b> widget.</p>
<p>set tree [tixTree .t] pack $tree -expand yes -fill both for {set i 0} {$i &lt; 2} {incr i} { <br/> $tree subwidget hlist add $i -itemtype imagetext \ <br/> -text &quot;Folder $i&quot; -image [tix getimage folder] <br/> for {set j 0} {$j &lt; 5} {incr j} { <br/> $tree subwidget hlist add $i.$j -itemtype imagetext \ <br/> -text &quot;File $i.$j&quot; -image [tix getimage textfile] <br/> } } $tree autosetmode</p> <h2>KEYWORDS</h2>
<p>Tix, mega widgets</p>
