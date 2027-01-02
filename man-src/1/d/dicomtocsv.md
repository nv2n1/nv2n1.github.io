---
title: "dicomtocsv(1)"
name: "dicomtocsv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicomtocsv/"
description: "dicomtocsv – vtk-dicom CLI"
---

<p>dicomtocsv – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicomtocsv [options] &lt;directory&gt;</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-k</b> tag=value</dt> 
<dd>Provide a tag or key to be queried and matched.</dd> 
<dt><b>-q</b> &lt;query.txt&gt;</dt> 
<dd>Provide a file to describe the find query.</dd> 
<dt><b>-u</b> &lt;uids.txt&gt;</dt> 
<dd>Provide a file that contains a list of UIDs.</dd> 
<dt><b>-o</b> &lt;data.csv&gt;</dt> 
<dd>Provide a file for the query results.</dd> 
<dt><b>-maxdepth</b> n</dt> 
<dd>Set the maximum directory depth for search.</dd> 
<dt><b>--default</b></dt> 
<dd>Add to default query instead of replacing it.</dd> 
<dt><b>--first-nonzero</b></dt> 
<dd>Search series for first nonzero value of each key.</dd> 
<dt><b>--all-unique</b></dt> 
<dd>Report all unique values within each series.</dd> 
<dt><b>--min-value</b></dt> 
<dd>Report the minimum value within each series.</dd> 
<dt><b>--max-value</b></dt> 
<dd>Report the maximum value within each series.</dd> 
<dt><b>--directory-only</b></dt> 
<dd>Do not scan files if DICOMDIR is present.</dd>
</dl>
<p><b>--ignore-dicomdir</b> Ignore the DICOMDIR file even if it is present.</p>
<dl> 
<dt><b>--charset</b> &lt;cs&gt;</dt> 
<dd>Charset to use if SpecificCharacterSet is missing.</dd> 
<dt><b>--images-only</b></dt> 
<dd>Only list files that have PixelData or equivalent.</dd> 
<dt><b>--noheader</b></dt> 
<dd>Do not print the csv header.</dd> 
<dt><b>--study</b></dt> 
<dd>Print one row for each study.</dd> 
<dt><b>--series</b></dt> 
<dd>Print one row for each series (default).</dd> 
<dt><b>--image</b></dt> 
<dd>Print one row for each image.</dd> 
<dt><b>--silent</b></dt> 
<dd>Do not report any progress information.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the software version.</dd>
</dl>
<p>Dump selected metadata from a DICOM directory to a csv file.</p>
<p>For each attribute to be extracted, the tag can be given with &quot;-k&quot; (the &quot;-k&quot; option can be repeated as many times as needed). Tags can given in hexadecimal GGGG,EEEE format, or in text format as specified in the DICOM dictionary key. Alternately, the tags can be listed in a query file given with the &quot;-q&quot; option (one tag per line). Attributes nested within sequences can be specified by giving a tag path e.g. &quot;-k Tag1/Tag2/Tag3&quot;. Either a forward slash or a backslash can be used to separate the components of the path. Private tags should be preceded by the private dictionary name in square brackets.</p>
<p>If the same tag is given more than once with &quot;-k&quot; (or if the tag is listed multiple times in the query file, or appears in both the query file and as a &quot;-k&quot; option), then its first appearance will set the column number that it appears in. Also, with regards to the search, the value specified in the final appearance of the tag as an option will be the value used for the search.</p>
<p>If no attributes are specified with either &quot;-k&quot; or &quot;-q&quot;, then a default set of query attributes will be used.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
