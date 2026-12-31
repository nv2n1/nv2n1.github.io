---

title: "edhead(1)"
name: "edhead"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edhead/"
description: "edhead – Edit header of FITS or IRAF image file"
---

<p>edhead - Edit header of FITS or IRAF image file</p> <h2>Synopsis</h2>
<pre><code>edhead [options] FITS or IRAF file(s)</code></pre><h2>Description</h2>
<p>Edit the header of the specified image file using the editor defined by the EDITOR environment variable. <i>edhead</i> takes care of trailing spaces so they can be ignored while using the editor.</p> <h2>Options</h2>
<dl> 
<dt><b>-e &lt;editor path&gt;</b></dt> 
<dd>Set editor, overriding environment EDITOR</dd> 
<dt><b>-n</b></dt> 
<dd>Write a new file with .e before the file type extension. The default is to overwrite the input file</dd> 
<dt><b>-v</b></dt> 
<dd>List processing steps</dd>
</dl> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
