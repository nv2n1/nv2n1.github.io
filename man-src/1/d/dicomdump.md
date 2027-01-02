---
title: "dicomdump(1)"
name: "dicomdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicomdump/"
description: "dicomdump – vtk-dicom CLI"
---

<p>dicomdump – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicomdump file1.dcm [file2.dcm ...]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-k</b> tag</dt> 
<dd>Provide a tag or key to be printed.</dd> 
<dt><b>-q</b> &lt;query.txt&gt;</dt> 
<dd>Provide a file that lists which elements to print.</dd> 
<dt><b>--charset</b> &lt;cs&gt;</dt> 
<dd>Charset to use if SpecificCharacterSet is missing.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the software version.</dd>
</dl>
<p>Dump the metadata from a set of DICOM files as text.</p>
<p>By default, all the attributes are dumped. However, If only a few attributes are to be dumped, then their tags can be given with &quot;-k&quot; (the &quot;-k&quot; option can be repeated as many times as needed). Tags can be given in hexadecimal GGGG,EEEE format, or in text format as specified in the DICOM dictionary key. Alternatively, the tags can be listed in a query file given with the &quot;-q&quot; option (one tag per line). Attributes nested within sequences can be specified by giving a tag path e.g. &quot;-k Tag1/Tag2/Tag3&quot;. Either a forward slash or a backslash can be used to separate the components of the path.</p>
<p>For text attribute values, any unprintable bytes will be replaced with the four characters &quot;\nnn&quot;, where &quot;nnn&quot; is the three digit octal code for the byte. Unprintable bytes are control characters or bytes that cannot be decoded with the SpecificCharacterSet of the DICOM file. A backslash itself will be replaced by its byte value &quot;\134&quot; if the VR is ST, LT or UT (that is, any VR where backslash isn't used as a separator for multi-valued attributes).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
