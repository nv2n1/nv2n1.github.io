---
title: "nxbrowse(1)"
name: "nxbrowse"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxbrowse/"
description: "nxbrowse – browse a NeXus file"
---

<p>nxbrowse – browse a NeXus file</p> <h2>SYNOPSIS</h2>
<pre><code>nxbrowse [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>nxbrowse</b> asks for a filename is none is given on the command line. The file is opened and can be interactively explored using the commands described below.</p> <h2>OPTIONS</h2>
<p>No command line options are supported.</p> <h2>COMMANDS</h2>
<p>When the file is opened <b>nxbrowse</b> will print out its version number and the contents of the NXroot node of the NeXus file followed by its prompt: <b>NX&gt;</b> <br/> These case insensitive commands are recognised:</p>
<dl> 
<dt><b>help</b></dt> 
<dd>Give out list of available commands. Synonym: <b>info</b></dd> 
<dt><b>exit</b></dt> 
<dd>Exit the program. Synonym: <b>quit</b></dd> 
<dt><b>dir</b></dt> 
<dd>List the contents of the current group. Synonym: <b>ls</b></dd> 
<dt><b>open <i>groupName</i></b></dt> 
<dd>Open the NeXus group groupName. Same as: <b>cd <i>groupName</i></b></dd> 
<dt><b>close</b></dt> 
<dd>Closes the NeXus group groupName, i.e. moves up one level in the hierarchy. Same as: <b>cd ..</b></dd> 
<dt><b>read <i>dataItem</i> [<i>dimension indicies ...</i>]</b></dt> 
<dd>Print the contents of the NeXus data item labelled dataItem. <i>dimension indicies</i> is an optional comma separated list of dimensions of the correct rank to specify one value.</dd> 
<dt><b>dump <i>dataItem</i> <i>fileName</i></b></dt> 
<dd>Write the contents of the NeXus data item labelled dataItem to a new file named fileName.</dd> 
<dt><b>byteaschar</b></dt> 
<dd>Toggle treating (signed and unsigned) byte data as characters.</dd>
</dl>
<p>If your version of <b>nxbrowse</b> has been compiled with readline support you can use tab completion for commands, groups and data.</p> <h2>SEE ALSO</h2>
<p><b>nxdir</b>(1) <b>http://www.nexusformat.org</b></p> <h2>AUTHOR</h2>
<p>nxbrowse was originally written by Ray Osborn &lt;ROsborn@anl.gov&gt;</p>
<p>This manual page was written by Tobias Richter &lt;Tobias.Richter@diamond.ac.uk&gt; and may be used by others.</p>
