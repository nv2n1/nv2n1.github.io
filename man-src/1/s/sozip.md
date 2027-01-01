---
title: "sozip(1)"
name: "sozip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sozip/"
description: "sozip – Generate a seek-optimized (SOZip) file."
---

<p>sozip – Generate a seek-optimized (SOZip) file.</p>
<p>Added in version 3.7.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sozip [--help] [--help-general]
      [--quiet|--verbose]
      [[-g|--grow] | [--overwrite]]
      [-r|--recurse-paths]
      [-j|--junk-paths]
      [-l|--list]
      [--optimize-from=&lt;input.zip&gt;]
      [--validate]
      [--enable-sozip={auto|yes|no}]
      [--sozip-chunk-size=&lt;value&gt;]
      [--sozip-min-file-size=&lt;value&gt;]
      [--content-type=&lt;value&gt;]
      &lt;zip_filename&gt; [&lt;filename&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sozip</b> utility can be used to:</p> <ul> <li>create a <i>SOZip (Seek-Optimized ZIP)</i> file</li> <li>append files to an existing ZIP/SOZip file</li> <li>list the contents of a ZIP/SOZip file</li> <li>validate a SOZip file</li> <li>convert an existing Zip file in a SOZip optimized one</li>
</ul><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vsi sozip</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode. No progress message is emitted on the standard output.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose mode.</dd>
</dl><dl> 
<dt><b>-g</b></dt> 

</dl><dl> 
<dt><b>--grow</b></dt> 
<dd>Grow an existing zip file with the content of the specified filename(s). This is the default mode of the utility. This switch is here for compatibility with Info-ZIP <b>zip</b> utility</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite the target zip file if it already exists.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 

</dl><dl> 
<dt><b>--list</b></dt> 
<dd>List the files contained in the zip file in an output similar to Info-ZIP <b>unzip</b> utility, but with the addition of a column indicating whether each file is seek-optimized.</dd>
</dl><dl> 
<dt><b>--validate</b></dt> 
<dd>Validates a SOZip file. Baseline ZIP validation is done in a light way, limited to being able to browse through ZIP records with the InfoZIP-based ZIP reader used by GDAL. But validation of the SOZip-specific aspects is done more thoroughly.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 

</dl><dl> 
<dt><b>--recurse-paths</b></dt> 
<dd>Travels the directory structure of the specified directory/directories recursively.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 

</dl><dl> 
<dt><b>--junk-paths</b></dt> 
<dd>Store just the name of a saved file (junk the path), and do not store directory names. By default, sozip will store the full path (relative to the current directory).</dd>
</dl><dl> 
<dt><b>--optimize-from=&lt;input.zip&gt;</b></dt> 
<dd>Re-process {input.zip} to generate a SOZip-optimized .zip. Options <i>--enable-sozip</i>, <i>--sozip-chunk-size</i> and <i>--sozip-min-file-size</i> may be used in that mode.</dd>
</dl><dl> 
<dt><b>--enable-sozip={auto|yes|no}</b></dt> 
<dd>In <b>auto</b> mode, a file is seek-optimized only if its size is above the value of <i>--sozip-min-file-size</i>. In <b>yes</b> mode, all input files will be seek-optimized. In <b>no</b> mode, no input files will be seek-optimized.</dd>
</dl><dl> 
<dt><b>--sozip-chunk-size=&lt;value&gt;</b></dt> 
<dd>Chunk size for a seek-optimized file. Defaults to 32768 bytes. The value is specified in bytes, or K and M suffix can be respectively used to specify a value in kilo-bytes or mega-bytes.</dd>
</dl><dl> 
<dt><b>--sozip-min-file-size=&lt;value&gt;</b></dt> 
<dd>Minimum file size to decide if a file should be seek-optimized, in --enable-sozip=auto mode. Defaults to 1 MB byte. The value is specified in bytes, or K, M or G suffix can be respectively used to specify a value in kilo-bytes, mega-bytes or giga-bytes.</dd>
</dl><dl> 
<dt><b>--content-type=&lt;value&gt;</b></dt> 
<dd>Store the Content-Type for the file being added as a key-value pair in the extra field extension 'KV' (0x564b) dedicated to storing key-value pair metadata</dd>
</dl><dl> 
<dt><b>&lt;zip_filename&gt;</b></dt> 
<dd>Filename of the zip file to create/append to/list.</dd>
</dl><dl> 
<dt><b>&lt;filename&gt;</b></dt> 
<dd>Filename of the file to add.</dd>
</dl><h2>MULTITHREADING</h2>
<p>The <i>GDAL_NUM_THREADS</i> configuration option can be set to <b>ALL_CPUS</b> or a integer value to specify the number of threads to use for SOZip-compressed files. Defaults to <b>ALL_CPUS</b>.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>Functionality of this utility can be done from C with <i>CPLAddFileInZip()</i> or <i>VSICopyFile()</i>.</p> <h2>EXAMPLES</h2>
<p>Create a, potentially seek-optimized, ZIP file with the content of my.gpkg:</p> 
<pre>sozip my.gpkg.zip my.gpkg
</pre>
<p>Create a, potentially seek-optimized, ZIP file from the content of a source directory:</p> 
<pre>sozip -r my.gpkg.zip source_dir/
</pre>
<p>Create a, potentially seek-optimized, ZIP file from an existing ZIP file.</p> 
<pre>sozip --convert-from=in.zip out.zip
</pre>
<p>List the contents of a ZIP file and display which files are seek-optimized:</p> 
<pre>sozip -l my.gpkg.zip
</pre>
<p>Validates a SOZip file:</p> 
<pre>sozip --validate my.gpkg.zip
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
