---
title: "VistaIOOpenFile(3)"
name: "vistaioopenfile"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioopenfile/"
description: "VistaIOOpenInputFile, VistaIOOpenOutputFile – open file with error checking"
---

<p>VistaIOOpenInputFile, VistaIOOpenOutputFile – open file with error checking</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
FILE *VistaIOOpenInputFile (VistaIOStringConst filename, VistaIOBoolean nofail);
FILE *VistaIOOpenOutputFile (VistaIOStringConst filename, VistaIOBoolean nofail);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>filename</i></dt> 
<dd>Specifies he name of the file to be opened.</dd> 
<dt><i>nofail</i></dt> 
<dd>Specifies whether the routine should exit the program if the file cannot be opened.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These routines open a file while checking for failure and recognizing the special filename ``-'' as denoting the standard input or output stream.</p>
<p>If <i>filename</i> is <small><b>NULL</b></small> or it is the string ``-'', either <b>stdin</b> or <b>stdout</b> is returned. Otherwise, an attempt is made to open the named file for either reading or writing, as appropriate. If the attempt is successful, the resulting file pointer is returned.</p>
<p>The <i>nofail</i> argument determines what happens if a file cannot be opened. If <i>nofail</i> is <small><b>FALSE</b></small> then a warning message is issued and <small><b>NULL</b></small> is returned. If <i>nofail</i> is <small><b>TRUE</b></small> then a fatal error message is issued and the program is terminated.</p> <h2>RETURN VALUES</h2>
<p>Either routing returns a pointer to the opened <b>FILE</b> if successful. Otherwise it returns <small><b>NULL</b></small> or doesn't return at all (depending on <i>nofail</i>).</p> <h2>SEE ALSO</h2>
<p><b>VistaIOIdentifyFiles</b>(3), <b>VistaIOReadObjects</b>(3), <b>VistaIOWriteObjects</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Unable to open input/output file <i>filename</i>.''</dt> 

</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
