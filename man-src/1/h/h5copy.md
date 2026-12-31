---

title: "h5copy(1)"
name: "h5copy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5copy/"
description: "h5copy: – Copies HDF5 objects from a file to a new file"
---

<p>h5copy: – Copies HDF5 objects from a file to a new file</p> <h2>DESCRIPTION</h2>
<p>usage: h5copy [OPTIONS] [OBJECTS...]</p>
<dl> 
 
<dd>OBJECTS</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--input</b></dt> 
<dd>input file name</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>output file name</dd> 
<dt><b>-s</b>, <b>--source</b></dt> 
<dd>source object name</dd> 
<dt><b>-d</b>, <b>--destination</b></dt> 
<dd>destination object name</dd>
<dd>OPTIONS</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a usage message and exit</dd> 
<dt><b>-p</b>, <b>--parents</b></dt> 
<dd>No error if existing, make parent groups as needed</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print information about OBJECTS and OPTIONS</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version number and exit</dd> 
<dt><b>-f</b>, <b>--flag</b></dt> 
<dd>Flag type</dd>
<dd>Flag type is one of the following strings:</dd></dl>
<dl> 
<dt>shallow</dt> 
<dd>Copy only immediate members for groups</dd> 
<dt>soft</dt> 
<dd>Expand soft links into new objects</dd> 
<dt>ext</dt> 
<dd>Expand external links into new objects</dd> 
<dt>ref</dt> 
<dd>Copy references and any referenced objects, i.e., objects that the references point to.</dd>
<dd>Referenced objects are copied in addition to the objects</dd> 
 
<dd>specified on the command line and reference datasets are populated with correct reference values. Copies of referenced datasets outside the copy range specified on the command line will normally have a different name from the original.</dd> 
 
<dd>(Default:Without this option, reference value(s) in any</dd> 
 
<dd>reference datasets are set to NULL and referenced objects are not copied unless they are otherwise within the copy range specified on the command line.)</dd></dl>
<dl> 
<dt>noattr</dt> 
<dd>Copy object without copying attributes</dd> 
<dt>allflags</dt> 
<dd>Switches all flags from the default to the non-default setting</dd>
<dd>These flag types correspond to the following API symbols</dd> 
 
<dd>H5O_COPY_SHALLOW_HIERARCHY_FLAG H5O_COPY_EXPAND_SOFT_LINK_FLAG H5O_COPY_EXPAND_EXT_LINK_FLAG H5O_COPY_EXPAND_REFERENCE_FLAG H5O_COPY_WITHOUT_ATTR_FLAG H5O_COPY_ALL</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>h5copy:</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>h5copy:</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info h5copy:</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
