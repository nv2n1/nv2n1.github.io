---
title: "Term::Clui::FileSelect(3)"
name: "term-clui-fileselect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-clui-fileselect/"
description: "Term::Clui::FileSelect – Perl module to ask the user to select a file."
---

<p>Term::Clui::FileSelect – Perl module to ask the user to select a file.</p> <h2>SYNOPSIS</h2>
<pre><code> use Term::Clui::FileSelect;
 $file = &amp;select_file(-Readable=&gt;1, -TopDir=&gt;"/home", -FPat=&gt;"*.html");
 @files = &amp;select_file(-Chdir=&gt;0, -Path=&gt;$ENV{PWD}, -FPat=&gt;"*.mp3");
 chdir &amp;select_file(-Directory=&gt;1, -Path=&gt;$ENV{PWD});</code></pre><h2>DESCRIPTION</h2>
<p>This module asks the user to select a file from the filesystem. It uses the Command-line user-interface Term::Clui to dialogue with the user. It offers <i>Rescan</i> and <i>ShowAll</i> buttons. To ease the re-learning burden for the programmer, the options are modelled on those of Tk::FileDialog and of Tk::SimpleFileSelect, but various new options are introduced, namely <i>-TopDir</i>, <i>-TextFile</i>, <i>-Readable</i>, <i>-Writeable</i>, <i>-Executable</i>, <i>-Owned</i> and <i>-Directory</i></p>
<p>Multiple choice is possible in a limited circumstance; when <i>file_select</i> is invoked in a list context, with -Chdir=&gt;0 and without -Create. It is currently not possible to select multiple files lying in different directories.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt><i>select_file</i>( %options );</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-Chdir</i></dt> 
<dd>Enable the user to change directories. The default is 1. If it is set to 0, and <i>select_file</i> is invoked in a list context, and <i>-Create</i> is not set, then the user can select multiple files.</dd> 
<dt><i>-Create</i></dt> 
<dd>Enable the user to specify a file that does not exist. The default is 0.</dd> 
<dt><i>-ShowAll</i> or <i>-dotfiles</i></dt> 
<dd>Determines whether hidden files (.*) are displayed. The default is 0.</dd> 
<dt><i>-DisableShowAll</i></dt> 
<dd>Disables the ability of the user to change the status of the ShowAll flag. The default is 0 (i.e. the user is by default allowed to change the status).</dd> 
<dt><i>-SelDir</i></dt> 
<dd>If True, enables selection of a directory rather than a file. The default is 0. To <i>enforce</i> selection of a directory, use the <i>-Directory</i> option.</dd> 
<dt><i>-FPat</i> or <i>-filter</i></dt> 
<dd>Sets the default file selection pattern, in glob format, e.g. <i>*.html</i>. Only files matching this pattern will be displayed. If you want multiple patterns, you can use formats like <i>*.[ch]</i> or <i>{*.cgi,*.pl}</i> - see <i>File::Glob</i> for more details. The default is &quot;*&quot;.</dd> 
<dt><i>-File</i></dt> 
<dd>The file selected, or the default file. The default default is whatever the user selected last time in this directory.</dd> 
<dt><i>-Path</i> or <i>-initialdir</i></dt> 
<dd>The path of the selected file, or the initial path. The default is $ENV{HOME}.</dd> 
<dt><i>-Title</i></dt> 
<dd>The Title of the dialog box. If <i>-Title</i> is specified, then Clui::FileSelect dynamically appends &quot;in <i>/where/ever</i>&quot; to it. If <i>-Title</i> is not specified, Clui::FileSelect displays &quot;in directory <i>/where/ever</i>&quot;.</dd> 
<dt><i>-TopDir</i></dt> 
<dd>Restricts the user to remain within a directory or its subdirectories. The default is &quot;/&quot;. This option, and the following, are not offered by Tk::FileDialog.</dd> 
<dt><i>-TextFile</i></dt> 
<dd>Only text files will be displayed. The default is 0.</dd> 
<dt><i>-Readable</i></dt> 
<dd>Only readable files will be displayed. The default is 0.</dd> 
<dt><i>-Writeable</i></dt> 
<dd>Only writeable files will be displayed. The default is 0.</dd> 
<dt><i>-Executable</i></dt> 
<dd>Only executable files will be displayed. The default is 0.</dd> 
<dt><i>-Owned</i></dt> 
<dd>Only files owned by the current user will be displayed. This is useful if the user is being asked to choose a file for a <i>chmod</i> or <i>chgrp</i> operation, for example. The default is 0.</dd> 
<dt><i>-Directory</i></dt> 
<dd>Only directories will be displayed. The default is 0.</dd>
</dl> <h2>BUGS</h2>
<p>Three problem filenames will, if present in your file-system, cause confusion. They are <i>Create New File</i>, <i>Show DotFiles</i> and <i>Hide DotFiles</i></p> <h2>AUTHOR</h2>
<p>Original author:</p>
<p>Peter J Billam www.pjb.com.au/comp/contact.html</p>
<p>Current maintainer:</p>
<p>Graham Ollis</p> <h2>CREDITS</h2>
<p>Based on an old Perl4 library, <i>filemgr.pl</i>, with the options modelled after <i>Tk::FileDialog</i> and <i>Tk::SimpleFileSelect</i>.</p> <h2>SEE ALSO</h2>
<p>http://www.pjb.com.au/ , http://search.cpan.org/~pjb , File::Glob , Term::Clui , Tk::FileDialog , Tk::SimpleFileSelect , <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) .</p>
