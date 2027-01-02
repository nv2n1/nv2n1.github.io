---
title: "dicompull(1)"
name: "dicompull"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicompull/"
description: "dicompull – vtk-dicom CLI"
---

<p>dicompull – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicompull [options] &lt;directory&gt; ...</dd>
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
<dt><b>-o</b> &lt;directory&gt;</dt> 
<dd>Directory to place the files into.</dd> 
<dt><b>-maxdepth</b> n</dt> 
<dd>Set the maximum directory depth.</dd> 
<dt><b>-name</b> pattern</dt> 
<dd>Set file names to match (with &quot;*&quot; or &quot;?&quot;).</dd> 
<dt><b>-image</b></dt> 
<dd>Restrict the search to files with PixelData.</dd> 
<dt><b>-series</b></dt> 
<dd>Find all files in series if even one file matches.</dd> 
<dt><b>--directory-only</b></dt> 
<dd>Do not scan files for search if DICOMDIR is present.</dd>
</dl>
<p><b>--ignore-dicomdir</b> Ignore the DICOMDIR file even if it is present.</p>
<dl> 
<dt><b>--charset</b> &lt;cs&gt;</dt> 
<dd>Charset to use if SpecificCharacterSet is missing.</dd> 
<dt><b>--silent</b></dt> 
<dd>Do not report any progress information.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the software version.</dd>
</dl>
<p>Find dicom files in one directory and copy them to a new directory.</p>
<p>The output directory given with &quot;-o&quot; can use DICOM attributes, by naming those attributes within curly braces. For example, consider &quot;{PatientID}/{StudyDescription}/{SeriesDescription}-{SeriesNumber}&quot; or something similar to produce a hierarchical directory structure.</p>
<p>The files to be copied are specified with search keys, which take the form &quot;-k key=value&quot; where keys can either use the standard names given in the DICOM dictionary, e.g. Modality or SeriesDescription, or can be in the form GGGG,EEEE with hexadecimal group and element values. The tags can also be listed in a query file with the &quot;-q&quot; option (one tag per line). Private tags should be preceded by the private dictionary name in square brackets.</p>
<p>The values used for &quot;-k key=value&quot; can use the wildcards * and ?, and can also use date ranges of the form &quot;19990103-19990105&quot;.</p>
<p>The &quot;-u&quot; option can be used to provide a list of UIDs. Provide a file where the first line of the file is the key (e.g. SeriesInstanceUID) and the rest of the file is the UIDs to match, one UID per line.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
