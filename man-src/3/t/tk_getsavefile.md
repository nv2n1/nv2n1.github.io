---
title: "tk_getSaveFile(3)"
name: "tk_getsavefile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getsavefile/"
description: "tk_getOpenFile, tk_getSaveFile – pop up a dialog box for the user to select a file to open or save."
---

<p>tk_getOpenFile, tk_getSaveFile – pop up a dialog box for the user to select a file to open or save.</p> <h2>SYNOPSIS</h2>
<pre><code>tk_getOpenFile ?option value ...?
tk_getSaveFile ?option value ...?
</code></pre><h2>DESCRIPTION</h2>
<p>The procedures <b>tk_getOpenFile</b> and <b>tk_getSaveFile</b> pop up a dialog box for the user to select a file to open or save. The <b>tk_getOpenFile</b> command is usually associated with the <b>Open</b> command in the <b>File</b> menu. Its purpose is for the user to select an existing file <i>only</i>. If the user enters a non-existent file, the dialog box gives the user an error prompt and requires the user to give an alternative selection. If an application allows the user to create new files, it should do so by providing a separate <b>New</b> menu command.</p>
<p>The <b>tk_getSaveFile</b> command is usually associated with the <b>Save</b> <b>as</b> command in the <b>File</b> menu. If the user enters a file that already exists, the dialog box prompts the user for confirmation whether the existing file should be overwritten or not.</p>
<p>The following <i>option-value</i> pairs are possible as command line arguments to these two commands:</p>
<dl> 
<dt><b>-command</b><i> string</i></dt> 
<dd>Specifies the prefix of a Tcl command to invoke when the user closes the dialog after having selected an item. This callback is not called if the user cancelled the dialog. The actual command consists of <i>string</i> followed by a space and the value selected by the user in the dialog. This is only available on macOS.</dd> 
<dt><b>-confirmoverwrite</b><i> boolean</i></dt> 
<dd>Configures how the Save dialog reacts when the selected file already exists, and saving would overwrite it. A true value requests a confirmation dialog be presented to the user. A false value requests that the overwrite take place without confirmation. Default value is true.</dd> 
<dt><b>-defaultextension</b><i> extension</i></dt> 
<dd>Specifies a string that will be appended to the filename if the user enters a filename without an extension. The default value is the empty string, which means no extension will be appended to the filename in any case. This option is ignored on macOS, which does not require extensions to filenames, and the UNIX implementation guesses reasonable values for this from the <b>-filetypes</b> option when this is not supplied.</dd> 
<dt><b>-filetypes</b><i> filePatternList</i></dt> 
<dd>If a <b>File types</b> listbox exists in the file dialog on the particular platform, this option gives the <i>filetype</i>s in this listbox. When the user choose a filetype in the listbox, only the files of that type are listed. If this option is unspecified, or if it is set to the empty list, or if the <b>File types</b> listbox is not supported by the particular platform then all files are listed regardless of their types. See the section <b>SPECIFYING FILE PATTERNS</b> below for a discussion on the contents of <i>filePatternList</i>.</dd> 
<dt><b>-initialdir</b><i> directory</i></dt> 
<dd>Specifies that the files in <i>directory</i> should be displayed when the dialog pops up. If this parameter is not specified, the initial directory defaults to the current working directory on non-Windows systems and on Windows systems prior to Vista. On Vista and later systems, the initial directory defaults to the last user-selected directory for the application. If the parameter specifies a relative path, the return value will convert the relative path to an absolute path.</dd> 
<dt><b>-initialfile</b><i> filename</i></dt> 
<dd>Specifies a filename to be displayed in the dialog when it pops up.</dd> 
<dt><b>-message</b><i> string</i></dt> 
<dd>Specifies a message to include in the client area of the dialog. This is only available on macOS.</dd> 
<dt><b>-multiple</b><i> boolean</i></dt> 
<dd>Allows the user to choose multiple files from the Open dialog.</dd> 
<dt><b>-parent</b><i> window</i></dt> 
<dd>Makes <i>window</i> the logical parent of the file dialog. The file dialog is displayed on top of its parent window. On macOS, this turns the file dialog into a sheet attached to the parent window.</dd> 
<dt><b>-title</b><i> titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title is displayed.</dd> 
<dt><b>-typevariable</b><i> variableName</i></dt> 
<dd>The global variable <i>variableName</i> is used to preselect which filter is used from <i>filterList</i> when the dialog box is opened and is updated when the dialog box is closed, to the last selected filter. The variable is read once at the beginning to select the appropriate filter. If the variable does not exist, or its value does not match any filter typename, or is empty (<b>{}</b>), the dialog box will revert to the default behavior of selecting the first filter in the list. If the dialog is canceled, the variable is not modified.</dd>
</dl>
<p>If the user selects a file, both <b>tk_getOpenFile</b> and <b>tk_getSaveFile</b> return the full pathname of this file. If the user cancels the operation, both commands return the empty string.</p> <h2>SPECIFYING FILE PATTERNS</h2>
<p>The <i>filePatternList</i> value given by the <b>-filetypes</b> option is a list of file patterns. Each file pattern is a list of the form</p> <pre><i>typeName</i> {<i>extension</i> ?<i>extension ...</i>?} ?{<i>macType</i> ?<i>macType ...</i>?}?</pre><p><i>typeName</i> is the name of the file type described by this file pattern and is the text string that appears in the <b>File types</b> listbox. <i>extension</i> is a file extension for this file pattern. <i>macType</i> is a four-character Macintosh file type. The list of <i>macType</i>s is optional and may be omitted for applications that do not need to execute on the Macintosh platform.</p><p>Several file patterns may have the same <i>typeName,</i> in which case they refer to the same file type and share the same entry in the listbox. When the user selects an entry in the listbox, all the files that match at least one of the file patterns corresponding to that entry are listed. Usually, each file pattern corresponds to a distinct type of file. The use of more than one file pattern for one type of file is only necessary on the Macintosh platform.</p>
<p>On the Macintosh platform, a file matches a file pattern if its name matches at least one of the <i>extension</i>(s) AND it belongs to at least one of the <i>macType</i>(s) of the file pattern. For example, the <b>C Source Files</b> file pattern in the sample code matches with files that have a <b>.c</b> extension AND belong to the <i>macType</i> <b>TEXT</b>. To use the OR rule instead, you can use two file patterns, one with the <i>extensions</i> only and the other with the <i>macType</i> only. The <b>GIF Files</b> file type in the sample code matches files that <i>either</i> have a <b>.gif</b> extension OR belong to the <i>macType</i> <b>GIFF</b>.</p>
<p>On the Unix and Windows platforms, a file matches a file pattern if its name matches at least one of the <i>extension</i>(s) of the file pattern. The <i>macType</i>s are ignored.</p> <h2>SPECIFYING EXTENSIONS</h2>
<p>On the Unix and Macintosh platforms, extensions are matched using glob-style pattern matching. On the Windows platform, extensions are matched by the underlying operating system. The types of possible extensions are:</p>
<dl> 
<dt>(1)</dt> 
<dd>the special extension “*” matches any file;</dd> 
<dt>(2)</dt> 
<dd>the special extension “” matches any files that do not have an extension (i.e., the filename contains no full stop character);</dd> 
<dt>(3)</dt> 
<dd>any character string that does not contain any wild card characters (* and ?).</dd>
</dl>
<p>Due to the different pattern matching rules on the various platforms, to ensure portability, wild card characters are not allowed in the extensions, except as in the special extension “*”. Extensions without a full stop character (e.g. “~”) are allowed but may not work on all platforms.</p> <h2>EXAMPLE</h2> <pre>set types {
    {{Text Files}       {.txt}        }
    {{TCL Scripts}      {.tcl}        }
    {{C Source Files}   {.c}      TEXT}
    {{GIF Files}        {.gif}        }
    {{GIF Files}        {}        GIFF}
    {{All Files}        *             }
}
set filename [<b>tk_getOpenFile</b> -filetypes $types]
if {$filename ne &quot;&quot;} {
    # Open the file ...
}</pre> <h2>SEE ALSO</h2>
<p>tk_chooseDirectory</p> <h2>KEYWORDS</h2>
<p>file selection dialog</p>
