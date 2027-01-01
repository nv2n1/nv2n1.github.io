---
title: "Tk::getOpenFile(3)"
name: "tk-getopenfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-getopenfile/"
description: "Tk::getOpenFile – pop up a dialog box for the user to select a file to open."
---

<p>Tk::getOpenFile – pop up a dialog box for the user to select a file to open.</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;getOpenFile(?-option=&gt;value, ...&gt;?)
$widget-&gt;getSaveFile(?-option=&gt;value, ...&gt;?)</code></pre><h2>DESCRIPTION</h2>
<p>The methods <b>getOpenFile</b> and <b>getSaveFile</b> pop up a dialog box for the user to select a file to open or save.</p>
<p>The <b>getOpenFile</b> method is usually associated with the <b>Open</b> command in the <b>File</b> menu. Its purpose is for the user to select an existing file <i>only</i>. If the user enters an non-existent file, the dialog box gives the user an error prompt and requires the user to give an alternative selection. If an application allows the user to create new files, it should do so by providing a separate <b>New</b> menu command.</p>
<p>The <b>getSaveFile</b> method is usually associated with the <b>Save</b> as command in the <b>File</b> menu. If the user enters a file that already exists, the dialog box prompts the user for confirmation whether the existing file should be overwritten or not.</p>
<p>If the user selects a file, both <b>getOpenFile</b> and <b>getSaveFile</b> return the full pathname of this file. If the user cancels the operation, both commands return an undefined value.</p>
<p>The following <i>option-value</i> pairs are possible as command line arguments to these two commands:</p>
<dl> 
<dt><b>-defaultextension</b> =&gt; <i>extension</i></dt> 
<dd>Specifies a string that will be appended to the filename if the user enters a filename without an extension. The default value is the empty string, which means no extension will be appended to the filename in any case. This option is ignored on the Macintosh platform, which does not require extensions to filenames, and the UNIX implementation guesses reasonable values for this from the <b>-filetypes</b> option when this is not supplied.</dd> 
<dt><b>-filetypes</b> =&gt; [<i>filePattern</i> ?, ...?]</dt> 
<dd>If a <b>File types</b> listbox exists in the file dialog on the particular platform, this option gives the <i>filetype</i>s in this listbox. When the user choose a filetype in the listbox, only the files of that type are listed. If this option is unspecified, or if it is set to the empty list, or if the <b>File types</b> listbox is not supported by the particular platform then all files are listed regardless of their types. See &quot;SPECIFYING FILE PATTERNS&quot; below for a discussion on the contents of <i>filePattern</i>s.</dd> 
<dt><b>-initialdir</b> =&gt; <i>directory</i></dt> 
<dd>Specifies that the files in <i>directory</i> should be displayed when the dialog pops up. If this parameter is not specified, then the files in the current working directory are displayed. This option may not always work on the Macintosh. This is not a bug. Rather, the <i>General Controls</i> control panel on the Mac allows the end user to override the application default directory.</dd> 
<dt><b>-initialfile</b> =&gt; <i>filename</i></dt> 
<dd>Specifies a filename to be displayed in the dialog when it pops up. This option is ignored by the <b>getOpenFile</b> method.</dd> 
<dt><b>-multiple</b></dt> 
<dd>Allows the user to choose multiple files from the Open dialog. On the Macintosh, this is only available when Navigation Services are installed.</dd> 
<dt><b>-message</b> =&gt; <i>string</i></dt> 
<dd>Specifies a message to include in the client area of the dialog. This is only available on the Macintosh, and only when Navigation Services are installed.</dd> 
<dt><b>-title</b> =&gt; <i>titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title is displayed. This option is ignored on the Macintosh platform.</dd>
</dl> <h2>SPECIFYING FILE PATTERNS</h2>
<p>The <i>filePattern</i>s given by the <b>-filetypes</b> option are a list of file patterns. Each file pattern is a list of the form</p>

<pre> typeName [extension ?extension ...?] ?[macType ?macType ...?]?
</pre>
<p><i>typeName</i> is the name of the file type described by this file pattern and is the text string that appears in the <b>File types</b> listbox. <i>extension</i> is a file extension for this file pattern. <i>macType</i> is a four-character Macintosh file type. The list of <i>macType</i>s is optional and may be omitted for applications that do not need to execute on the Macintosh platform.</p>
<p>Several file patterns may have the same <i>typeName,</i> in which case they refer to the same file type and share the same entry in the listbox. When the user selects an entry in the listbox, all the files that match at least one of the file patterns corresponding to that entry are listed. Usually, each file pattern corresponds to a distinct type of file. The use of more than one file patterns for one type of file is necessary on the Macintosh platform only.</p>
<p>On the Macintosh platform, a file matches a file pattern if its name matches at least one of the <i>extension</i>(s) AND it belongs to at least one of the <i>macType</i>(s) of the file pattern. For example, the <b>C Source Files</b> file pattern in the sample code matches with files that have a <b>\.c</b> extension AND belong to the <i>macType</i> <b>TEXT</b>. To use the OR rule instead, you can use two file patterns, one with the <i>extensions</i> only and the other with the <i>macType</i> only. The <b>GIF Files</b> file type in the sample code matches files that EITHER have a <b>\.gif</b> extension OR belong to the <i>macType</i> <b>GIFF</b>.</p>
<p>On the Unix and Windows platforms, a file matches a file pattern if its name matches at at least one of the <i>extension</i>(s) of the file pattern. The <i>macType</i>s are ignored.</p> <h2>SPECIFYING EXTENSIONS</h2>
<p>On the Unix and Macintosh platforms, extensions are matched using glob-style pattern matching. On the Windows platforms, extensions are matched by the underlying operating system. The types of possible extensions are: (1) the special extension * matches any file; (2) the special extension &quot;&quot; matches any files that do not have an extension (i.e., the filename contains no full stop character); (3) any character string that does not contain any wild card characters (* and ?).</p>
<p>Due to the different pattern matching rules on the various platforms, to ensure portability, wild card characters are not allowed in the extensions, except as in the special extension *. Extensions without a full stop character (e.g, ~) are allowed but may not work on all platforms.</p> <h2>CAVEATS</h2>
<p>See &quot;CAVEATS&quot; in Tk::chooseDirectory.</p> <h2>EXAMPLE</h2>
<pre> my $types = [
     ['Text Files',       ['.txt', '.text']],
     ['TCL Scripts',      '.tcl'           ],
     ['C Source Files',   '.c',      'TEXT'],
     ['GIF Files',        '.gif',          ],
     ['GIF Files',        '',        'GIFF'],
     ['All Files',        '*',             ],
 ];
 my $filename = $widget-&gt;getOpenFile(-filetypes=&gt;$types);
 if ($filename ne &quot;&quot;) {
     # Open the file ...
 }
</pre> <h2>SEE ALSO</h2>
<p>Tk::FBox, Tk::FileSelect</p> <h2>KEYWORDS</h2>
<p>file selection dialog</p>
