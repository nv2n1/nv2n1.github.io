---
title: "ini(3)"
name: "ini"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ini/"
description: "inifile – Parsing of Windows INI files"
---

<p>inifile – Parsing of Windows INI files</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require inifile ?0.3.3?</p><p>::ini::open file ?-encoding encoding? ?access?</p><p>::ini::close ini</p><p>::ini::commit ini</p><p>::ini::revert ini</p><p>::ini::filename ini</p><p>::ini::sections ini</p><p>::ini::keys ini section</p><p>::ini::get ini section</p><p>::ini::exists ini section ?key?</p><p>::ini::value ini section key ?default?</p><p>::ini::set ini section key value</p><p>::ini::delete ini section ?key?</p><p>::ini::comment ini section ?key? ?text?</p><p>::ini::commentchar ?char?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an interface for easy manipulation of Windows INI files.</p>
<dl> 
<dt><b>::ini::open</b> <i>file</i> ?<b>-encoding</b> <i>encoding</i>? ?<i>access</i>?</dt> 
<dd>Opens an INI file and returns a handle that is used by other commands. <i>access</i> is the same as the first form (non POSIX) of the <b>open</b> command, with the exception that mode <b>a</b> is not supported. The default mode is <b>r+</b>. <p>The default <i>encoding</i> is the system encoding.</p> </dd> 
<dt><b>::ini::close</b> <i>ini</i></dt> 
<dd>Close the specified handle. If any changes were made and not written by <b>commit</b> they are lost.</dd> 
<dt><b>::ini::commit</b> <i>ini</i></dt> 
<dd>Writes the file and all changes to disk. The sections are written in arbitrary order. The keys in a section are written in alphabetical order. If the ini was opened in read only mode an error will be thrown.</dd> 
<dt><b>::ini::revert</b> <i>ini</i></dt> 
<dd>Rolls all changes made to the inifile object back to the last committed state.</dd> 
<dt><b>::ini::filename</b> <i>ini</i></dt> 
<dd>Returns the name of the file the <i>ini</i> object is associated with.</dd> 
<dt><b>::ini::sections</b> <i>ini</i></dt> 
<dd>Returns a list of all the names of the existing sections in the file handle specified.</dd> 
<dt><b>::ini::keys</b> <i>ini</i> <i>section</i></dt> 
<dd>Returns a list of all they key names in the section and file specified.</dd> 
<dt><b>::ini::get</b> <i>ini</i> <i>section</i></dt> 
<dd>Returns a list of key value pairs that exist in the section and file specified.</dd> 
<dt><b>::ini::exists</b> <i>ini</i> <i>section</i> ?<i>key</i>?</dt> 
<dd>Returns a boolean value indicating the existance of the specified section as a whole or the specified key within that section.</dd> 
<dt><b>::ini::value</b> <i>ini</i> <i>section</i> <i>key</i> ?<i>default</i>?</dt> 
<dd>Returns the value of the named key and section. If specified, the default value will be returned if the key does not exist. If the key does not exist and no default is specified an error will be thrown.</dd> 
<dt><b>::ini::set</b> <i>ini</i> <i>section</i> <i>key</i> <i>value</i></dt> 
<dd>Sets the value of the key in the specified section. If the section does not exist then a new one is created.</dd> 
<dt><b>::ini::delete</b> <i>ini</i> <i>section</i> ?<i>key</i>?</dt> 
<dd>Removes the key or the entire section and all its keys. A section is not automatically deleted when it has no remaining keys.</dd> 
<dt><b>::ini::comment</b> <i>ini</i> <i>section</i> ?<i>key</i>? ?<i>text</i>?</dt> 
<dd>Reads and modifies comments for sections and keys. To write a section comment use an empty string for the <i>key</i>. To remove all comments use an empty string for <i>text</i>. <i>text</i> may consist of a list of lines or one single line. Any embedded newlines in <i>text</i> are properly handled. Comments may be written to nonexistant sections or keys and will not return an error. Reading a comment from a nonexistant section or key will return an empty string.</dd> 
<dt><b>::ini::commentchar</b> ?char?</dt> 
<dd>Reads and sets the comment character. Lines that begin with this character are treated as comments. When comments are written out each line is preceded by this character. The default is <b>;</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>inifile</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>CATEGORY</h2>
<p>Text processing</p>
