---

title: "gdalmanage(1)"
name: "gdalmanage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalmanage/"
description: "gdalmanage – Identify, delete, rename and copy raster data files."
---

<p>gdalmanage – Identify, delete, rename and copy raster data files.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalmanage [--help] [--help-general]
                  &lt;mode&gt; [-r] [-fr] [-u] [-f &lt;format&gt;]
                  &lt;datasetname&gt; [&lt;newdatasetname&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdalmanage</b> program can perform various operations on dataset files, depending on the chosen <i>mode</i>. This includes identifying dataset types and deleting, renaming or copying the files.</p> <dl> 
<dt><b>&lt;mode&gt;</b></dt> 
<dd>Mode of operation</dd>
</dl> <dl> 
<dt><b>identify</b> <i>&lt;datasetname&gt;</i>:</dt> 
<dd>List data format of file(s).</dd> 
<dt><b>copy</b> <i>&lt;datasetname&gt;</i> <i>&lt;newdatasetname&gt;</i>:</dt> 
<dd>Create a copy of the dataset file with a new name.</dd> 
<dt><b>rename</b> <i>&lt;datasetname&gt;</i> <i>&lt;newdatasetname&gt;</i>:</dt> 
<dd>Change the name of the dataset file.</dd> 
<dt><b>delete</b> <i>&lt;datasetname&gt;</i>:</dt> 
<dd>Delete dataset file(s).</dd>
</dl>
<dl> 
<dt><b>-r</b></dt> 
<dd>Recursively scan files/folders for dataset files.</dd>
</dl><dl> 
<dt><b>-fr</b></dt> 
<dd>Recursively scan folders for dataset files, forcing recursion in folders recognized as valid formats.</dd>
</dl><dl> 
<dt><b>-u</b></dt> 
<dd>Report failures if file type is unidentified.</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Specify format of dataset file if unknown by the application. Uses short data format name (e.g. <i>GTiff</i>).</dd>
</dl><dl> 
<dt><b>&lt;datasetname&gt;</b></dt> 
<dd>Raster file to operate on. With <b>identify</b> may be repeated for multiple files.</dd>
</dl><dl> 
<dt><b>&lt;newdatasetname&gt;</b></dt> 
<dd>For copy and rename modes, you provide a <i>source</i> filename and a <i>target</i> filename, just like copy and move commands in an operating system.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Using identify mode</h3>
<p>Report the data format of the dataset file by using the <i>identify</i> mode and specifying a data file name:</p> 
<pre>$ gdalmanage identify NE1_50M_SR_W.tif
NE1_50M_SR_W.tif: GTiff
</pre>
<p>Recursive mode will scan subfolders and report the data format:</p> 
<pre>$ gdalmanage identify -r 50m_raster/
NE1_50M_SR_W/ne1_50m.jpg: JPEG
NE1_50M_SR_W/ne1_50m.png: PNG
NE1_50M_SR_W/ne1_50m_20pct.tif: GTiff
NE1_50M_SR_W/ne1_50m_band1.tif: GTiff
NE1_50M_SR_W/ne1_50m_print.png: PNG
NE1_50M_SR_W/NE1_50M_SR_W.aux: HFA
NE1_50M_SR_W/NE1_50M_SR_W.tif: GTiff
NE1_50M_SR_W/ne1_50m_sub.tif: GTiff
NE1_50M_SR_W/ne1_50m_sub2.tif: GTiff
</pre>
<h3>Using copy mode</h3>
<p>Copy the dataset:</p> 
<pre>$ gdalmanage copy NE1_50M_SR_W.tif ne1_copy.tif
</pre>
<h3>Using rename mode</h3>
<p>Rename dataset:</p> 
<pre>$ gdalmanage rename NE1_50M_SR_W.tif ne1_rename.tif
</pre>
<h3>Using delete mode</h3>
<p>Delete the dataset:</p> 
<pre>gdalmanage delete NE1_50M_SR_W.tif
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
