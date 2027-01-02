---
title: "iclass(1)"
name: "iclass"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iclass/"
description: "iclass – class browser"
---

<p>iclass – class browser</p> <h2>SYNOPSIS</h2>
<pre><code>iclass [-r] [-v] [-c] path [path...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Iclass</i> is a simple class browser that lets you navigate through C++ class hierarchies and view the definition of a particular class. You can select classes from three browsers: the first shows a list of all known classes; the second shows the parents of the selected class, if any; and the third shows the children of the selected class, if any. You can choose a name from any of these lists and tell <i>iclass</i> to show the definition of that class, or you can type the name of a class explicitly in the StringEditor labeled ``selected class.'' The view of the class definition shows the source code from the header file that defines the selected class.</p> <h2>ARGUMENTS</h2>
<p><i>Iclass</i> interprets arguments that specify the header files to search for class definitions. Each non-option argument on the command line should specify a pathname to a header file or a directory containing header files. If the pathname is a filename ending in the suffix ``.h'', then <i>iclass</i> will scan that header file. If the pathname is a directory, then it will scan every header file in that directory. <i>Iclass</i> will ignore filenames that do not end in the suffix ``.h'', unless the ``-c'' option is given. In this case <i>iclass</i> will search both ``.h'' and ``.C'' files for class definitions.</p>
<p>You may use any of the standard options accepted by InterViews programs in addition to the following options:</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Recursively scan subdirectories for additional header files when scanning a directory.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbosely print the name of every header file scanned.</dd> 
<dt><b>-c</b></dt> 
<dd>Allow <i>iclass</i> to search ``.C'' files as well as ``.h'' for class definitions. This option should be used carefully. Because of the way that iclass searches for definitions, it is possible for it to get confused by code in a ``.C'' file and think it is a definition. Nonetheless, this is a useful option if there are C++ input files that contain definitions.</dd>
</dl> <h2>COMMANDS</h2>
<p><i>Iclass</i> provides pull-down menus for issuing commands. The ``File'' menu includes the following commands:</p>
<dl> 
<dt><b>Scan Files/Directories...</b></dt> 
<dd>Prompt for additional pathnames to scan.</dd> 
<dt><b>Clear Classes</b></dt> 
<dd>Purge iclass of all classes it has scanned.</dd> 
<dt><b>Quit</b></dt> 
<dd>Close the window and exit.</dd>
</dl>
<p>Commands in the ``Search'' menu include:</p>
<dl> 
<dt><b>Forward Search...</b></dt> 
<dd>Search forward in the class definition for a match with a given regular expression, wrapping from the end to the beginning of the buffer if necessary.</dd> 
<dt><b>Backward Search...</b></dt> 
<dd>Search backward for a match with a given regexp.</dd> 
<dt><b>Go to Line...</b></dt> 
<dd>Move the cursor to the beginning of the given line, scrolling the display if necessary.</dd>
</dl> <h2>MOUSE BINDINGS</h2>
<p>The left mouse button selects text. Left-clicking inside a browser, StringEditor, or class definition also focuses keyboard input to it, which lets it interpret subsequent keyboard commands as scrolling or selection operations. Double left-clicking inside a browser is equivalent to selecting a class and then pressing the ``Show'' button.</p>
<p>The middle and right mouse buttons scroll text in different ways. Middle-clicking lets you ``grab-scroll'' the text. During grab-scrolling, the text is scrolled to follow the mouse position, making it appear as though you are dragging the text itself. Right-clicking engages ``rate-scrolling,'' a joy-stick-like scrolling interface in which the scrolling rate increases as you drag the mouse away from the initial click point. For example, dragging the mouse downwards after the initial click scrolls a browser downwards at an increasing rate; dragging upwards thereafter reduces the rate until scrolling stops entirely at the initial click point. Dragging up beyond this point makes the browser scroll in the reverse direction.</p> <h2>KEYBOARD BINDINGS</h2>
<p>For convenience, all menu commands have keyboard equivalents:</p>
<dl> 
<dt><b>(^V)</b></dt> 
<dd>Scan a file or directory.</dd> 
<dt><b>(^Q)</b></dt> 
<dd>Quit.</dd> 
<dt><b>(^S)</b></dt> 
<dd>Search forward.</dd> 
<dt><b>(^R)</b></dt> 
<dd>Search backward.</dd> 
<dt><b>(^N)</b></dt> 
<dd>Go to a line.</dd>
</dl>
<p><i>Iclass</i> also provides keyboard commands for changing focus:</p>
<dl> 
<dt><b>ESC or TAB</b></dt> 
<dd>Set focus to the StringEditor showing the selected class.</dd> 
<dt><b>CR</b></dt> 
<dd>Show the selected class (equivalent to pressing the Show button) and set focus to the class definition.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp(3I), StringBrowser(3I), StringEditor(3I), TextEditor(3I)</p>
