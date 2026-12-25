---

title: "vidir(1)"
name: "vidir"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vidir/"
description: "vidir – edit directories and filenames"
---

<p>vidir – edit directories and filenames</p> <h2>SYNOPSIS</h2>
<pre><code>vidir [--verbose]
    [directory|file|-]...</code></pre><h2>DESCRIPTION</h2>
<p><b>vidir</b> allows editing of directories and filenames in a text editor. If no <i>directory</i> is specified, the filenames of the current directory are edited.</p>
<p>When editing a directory, each item in the directory will appear on its own numbered line. These numbers are how vidir keeps track of what items are changed. Delete lines to remove files from the directory, or edit filenames to rename files. You can also switch pairs of numbers to swap filenames.</p>
<p>Filenames to be edited may be given any combination of <i>directory</i>s (which will be expanded to the non-recursive list of all files within <i>directory</i>), <i>file</i>s, or <i>-</i>. If the latter is specified, <b>vidir</b> reads a list of filenames from stdin and displays those for editing.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v, --verbose</dt> 
<dd>Verbosely display the actions taken by the program.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>vidir</dt> 
 
<dt>vidir *.jpeg</dt> 
<dd>Typical uses.</dd> 
<dt>find | vidir -</dt> 
<dd>Edit subdirectory contents too. To delete subdirectories, delete all their contents and the subdirectory itself in the editor.</dd> 
<dt>find -type f | vidir -</dt> 
<dd>Edit all files under the current directory and subdirectories.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>EDITOR</dt> 
<dd>Editor to use.</dd> 
<dt>VISUAL</dt> 
<dd>Also supported to determine what editor to use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2006 by Joey Hess &lt;id@joeyh.name&gt;</p>
<p>Licensed under the GNU GPL.</p>
