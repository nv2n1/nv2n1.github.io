---
title: "dicomfind(1)"
name: "dicomfind"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicomfind/"
description: "dicomfind – vtk-dicom CLI"
---

<p>dicomfind – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicomfind [options] &lt;directory&gt; ...</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-L</b></dt> 
<dd>Follow symbolic links (default).</dd> 
<dt><b>-P</b></dt> 
<dd>Do not follow symbolic links.</dd> 
<dt><b>-k</b> tag=value</dt> 
<dd>Provide an attribute to be queried and matched.</dd> 
<dt><b>-q</b> &lt;query.txt&gt;</dt> 
<dd>Provide a file to describe the find query.</dd> 
<dt><b>-u</b> &lt;uids.txt&gt;</dt> 
<dd>Provide a file that contains a list of UIDs.</dd> 
<dt><b>-maxdepth</b> n</dt> 
<dd>Set the maximum directory depth.</dd> 
<dt><b>-name</b> pattern</dt> 
<dd>Set a pattern to match (with &quot;*&quot; or &quot;?&quot;).</dd> 
<dt><b>-image</b></dt> 
<dd>Restrict the search to files with PixelData.</dd> 
<dt><b>-series</b></dt> 
<dd>Find all files in series if even one file matches.</dd> 
<dt><b>-print</b></dt> 
<dd>Print the filenames of all matched files (default).</dd> 
<dt><b>-print0</b></dt> 
<dd>Print the filenames with terminating null, for xargs.</dd> 
<dt><b>-exec</b> ... +</dt> 
<dd>Execute the given command for every series matched.</dd> 
<dt><b>-exec</b> ... \;</dt> 
<dd>Execute the given command for every file matched.</dd> 
<dt><b>-execdir</b> ... +</dt> 
<dd>Go to directory and execute command on every series.</dd> 
<dt><b>-execdir</b> ... \;</dt> 
<dd>Go to directory and execute command on every file.</dd> 
<dt><b>--directory-only</b></dt> 
<dd>Do not scan files themselves if DICOMDIR is present.</dd>
</dl>
<p><b>--ignore-dicomdir</b> Ignore the DICOMDIR file even if it is present.</p>
<dl> 
<dt><b>--charset</b> &lt;cs&gt;</dt> 
<dd>Charset to use if SpecificCharacterSet is missing.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the software version.</dd>
</dl>
<p>This command is like the UNIX &quot;find&quot; command, but for DICOM files.</p>
<p>When searching for files with a specific attribute (with &quot;-k&quot;), the tag can be in its hexadecimal form GGGG,EEEE or with its keyword form Modality=MR. Alternatively, the tags can be listed in a query file with the &quot;-q&quot; option (one tag per line). Attributes nested within sequences can be specified by giving a tag path &quot;-k Tag1/Tag2/Tag3&quot;. Either a forward slash or a backslash can be used to separate the components of the path. Private tags hould be preceded by the private dictionary name in square brackets.</p>
<p>The &quot;-exec&quot; and &quot;-execdir&quot; arguments cause dicomfind to run the specified program on the found files. For example, to dump each file one would use &quot;-exec dicomdump {} \;&quot; where each instance of {} will be replaced by a found file, and &quot;;&quot; indicates the end of the args to dicomdump. Alternately, if &quot;+&quot; is used to end the args, then the program will be run on each DICOM series and {} will be replaced by all files in the series. The &quot;-execdir&quot; argument is similar, except that it runs the program from within the directory of the file (or files), and {} is replaced by just the filenames instead of with the full paths.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
