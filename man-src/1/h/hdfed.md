---
title: "hdfed(1)"
name: "hdfed"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdfed/"
description: "hdfed – edit the contents of an HDF File"
---

<p>hdfed – edit the contents of an HDF File</p> <h2>SYNOPSIS</h2>
<pre><code>hdfed [-nobackup] [-batch] hdf_file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdfed</b> allows experienced HDF users to manipulate the elements of an HDF file. These manipulations include</p>
<ul> <li>Selecting groups and showing information about them.</li> <li>Dumping group information to output files.</li> <li>Writing group data to output files.</li> <li>Deleting groups from HDF files.</li> <li>Inserting groups in HDF files.</li> <li>Replacing elements of HDF files.</li> <li>Editing the labels and descriptions of any element in an HDF file.</li>
</ul>
<p><b>hdfed</b> is designed primarily for users who need to know about HDF files at the level of individual data elements. It is not designed to provide a comprehensive high-level view of the contents of an HDF file - other tools and utilities should be used for that purpose. To use <b>hdfed</b> one should be familiar with the components of an HDF file covered in the HDF Specifications manual.</p>
<p>The <b>hdfed</b> utility is loosely modeled on <a href="/docs/linux/man/1-ed/">ed</a>(1), the UNIX line editor. When <b>hdfed</b> is invoked, it prompts the user for commands, as does ed. Also, basic command syntax and description information is available to the user through <b>hdfed</b>. The most common <b>hdfed</b> commands are used to control the position in the HDF file and the format of the information provided.</p>
<p>The initial view of the file under <b>hdfed</b> consists of a set of tag/reference number pairs. Although <b>hdfed</b> allows modification of tags and reference numbers within strict constraints, it will not allow the user to arbitrarily modify binary data in the file.</p>
<p>The following terms and concepts must be understood in order to use <b>hdfed</b> correctly and will be used in the following discussion about <b>hdfed</b>.</p>
<ul> <li>The data object or object refers to an HDF data object and the data descriptor of that object. (i.e., tags, reference numbers, offsets, or lengths.)</li> <li>The data or data element refers to the record that the data descriptor points to. For a precise definition of the data that is associated with a given tag consult the HDF Specifications and Developer's Guide v3.2 from the HDF WWW home page at http://hdf.ncsa.uiuc.edu/.</li> <li>The group refers to a predefined collection of data objects that correspond to a particular application. For example, a raster image group refers to the collection of objects that are used to store all of the information in a raster image set.</li>
</ul>
<p>Once an HDF file has been opened by <b>hdfed</b>, the following operations can be performed on the data file, among others:</p>
<ul> <li>Select an HDF object to examine more closely.</li> <li>Move forward or backward within the HDF file.</li> <li>Get information about an object. (tag, reference number, size, label)</li> <li>Display a raster image using the ICR protocol.</li> <li>Display the contents of any object.</li> <li>Delete an object.</li> <li>Annotate an object with a label or description.</li> <li>Write an object to a second HDF file.</li> <li>Write data elements in binary form to a non-HDF file.</li> <li>Close the file and exit, or open a new file.</li>
</ul>
<p><b>hdfed</b> commands are documented in the Users Guide section on Command-line Utilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nobackup</b></dt> 
<dd>Make no backup file. If this option is omitted, a backup file is automatically created.</dd> 
<dt><b>-batch</b></dt> 
<dd>Input to <b>hdfed</b> is a stream of <b>hdfed</b> commands, rather than interactively. The <b>-batch</b> flag is useful when a group of commonly-used commands are included in a UNIX shell script. The following is an example of such a script, using the C-shell, that lists information about the groups in a specified HDF file. <pre>        #!/bin/csh -f
        set file=$1
        shift
        hdfed -batch $file -nobackup &lt;&lt; EOF
        info -all group $*
        close
        quit
        EOF
        echo &quot;&quot;</pre> </dd> 
<dt><b>-help</b></dt> 
<dd>Output usage information, as well as a quick list of the <b>hdfed</b>j commands.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5), <b><a href="/docs/linux/man/1-ed/">ed</a></b>(1), The HDF Users Guide: <i>/usr/share/doc/libhdf4g/html-userguide/Utils2.html#33</i>.</p>
