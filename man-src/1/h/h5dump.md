---

title: "h5dump(1)"
name: "h5dump"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5dump/"
description: "h5dump – Displays HDF5 file contents."
---

<p>h5dump – Displays HDF5 file contents.</p> <h2>SYNOPSIS</h2>
<pre><code>h5dump [OPTIONS] file</code></pre><h2>DESCRIPTION</h2>
<p>h5dump enables the user to examine the contents of an HDF5 file and dump those contents, in human readable form, to an ASCII file.</p>
<p>h5dump dumps HDF5 file content to standard output. It can display the contents of the entire HDF5 file or selected objects, which can be groups, datasets, a subset of a dataset, links, attributes, or datatypes.</p>
<p>The --header option displays object header information only.</p>
<p>Names are the absolute names of the objects. h5dump displays objects in the order same as the command order. If a name does not start with a slash, h5dump begins searching for the specified object starting at the root group.</p>
<p>If an object is hard linked with multiple names, h5dump displays the content of the object in the first occurrence. Only the link information is displayed in later occurrences.</p>
<p>h5dump assigns a name for any unnamed datatype in the form of #oid1:oid2, where oid1 and oid2 are the object identifiers assigned by the library. The unnamed types are displayed within the root group.</p>
<p>Datatypes are displayed with standard type names. For example, if a dataset is created with H5T_NATIVE_INT type and the standard type name for integer on that machine is H5T_STD_I32BE, h5dump displays H5T_STD_I32BE as the type of the dataset.</p>
<p>h5dump can also dump a subset of a dataset. This feature operates in much the same way as hyperslabs in HDF5; the parameters specified on the commnd line are passed to the function H5Sselect_hyperslab and the resulting selection is displayed.</p>
<p>The h5dump output is described in detail in the DDL for HDF5, the Data Description Language document.</p>
<p>Note: It is not permissable to specify multiple attributes, datasets, datatypes, groups, or soft links with one flag. For example, one may not issue the command</p>
<p>WRONG: h5dump -a /attr1 /attr2 foo.h5</p><p>to display both /attr1 and /attr2. One must issue the following command:</p><p>CORRECT: h5dump -a /attr1 -a /attr2 foo.h5</p>
<p>It's possible to select the file driver with which to open the HDF5 file by using the --filedriver (-f) command-line option. Acceptable values for the --filedriver option are: &quot;sec2&quot;, &quot;family&quot;, &quot;split&quot;, &quot;multi&quot;, and &quot;stream&quot;. If the file driver flag isn't specified, then the file will be opened with each driver in turn and in the order specified above until one driver succeeds in opening the file.</p> <h2>XML OUTPUT</h2>
<p>With the --xml option, h5dump generates XML output. This output contains a complete description of the file, marked up in XML. The XML conforms to the HDF5 Document Type Definition (DTD) available at http://hdf.ncsa.uiuc.edu/DTDs/HDF5-File.dtd.</p>
<p>The XML output is suitable for use with other tools, including the HDF5 Java Tools.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>or <b>--help</b> Print a usage message and exit.</dd> 
<dt><b>-B</b></dt> 
<dd>or <b>--bootblock</b> Print the content of the boot block. (This option is not yet implemented.)</dd> 
<dt><b>-H</b></dt> 
<dd>or <b>--header</b> Print the header only; no data is displayed.</dd> 
<dt><b>-A</b></dt> 
<dd>Print the header and value of attributes; data of datasets is not displayed.</dd> 
<dt><b>-i</b></dt> 
<dd>or <b>--object-ids</b> Print the object ids.</dd> 
<dt><b>-r</b></dt> 
<dd>or <b>--string</b> Print 1-bytes integer datasets as ASCII.</dd> 
<dt><b>-V</b></dt> 
<dd>or <b>--version</b> Print version number and exit.</dd> 
<dt><b>-a P</b></dt> 
<dd>or <b>--attribute=P</b> Print the specified attribute.</dd> 
<dt><b>-d P</b></dt> 
<dd>or <b>--dataset=P</b> Print the specified dataset.</dd> 
<dt><b>-f D</b></dt> 
<dd>or <b>--filedriver=D</b> Specify which driver to open the file with.</dd> 
<dt><b>-g P</b></dt> 
<dd>or <b>--group=P</b> Print the specified group and all members.</dd> 
<dt><b>-l P</b></dt> 
<dd>or <b>--soft-link=P</b> Print the value(s) of the specified soft link.</dd> 
<dt><b>-o F</b></dt> 
<dd>or <b>--output=F</b> Output raw data into file F.</dd> 
<dt><b>-t T</b></dt> 
<dd>or <b>--datatype=T</b> Print the specified named datatype.</dd> 
<dt><b>-w N</b></dt> 
<dd>or <b>--width=N</b> Set the number of columns of output.</dd> 
<dt><b>-x</b></dt> 
<dd>or <b>--xml</b> Output XML using XML schema (default) instead of DDL.</dd> 
<dt><b>-u</b></dt> 
<dd>or <b>--use-dtd</b> Output XML using XML DTD instead of DDL.</dd> 
<dt><b>-D U</b></dt> 
<dd>or <b>--xml-dtd=U</b> In XML output, refer to the DTD or schema at U instead of the default schema/DTD.</dd> 
<dt><b>-X S</b></dt> 
<dd>or <b>--xml-dns=S</b> In XML output, (XML Schema) use qualified names in the XML: &quot;:&quot;: no namespace, default: &quot;hdf5:&quot;</dd> 
<dt><b>-s L</b></dt> 
<dd>or <b>--start=L</b> Offset of start of subsetting selection. Default: the beginning of the dataset.</dd> 
<dt><b>-S L</b></dt> 
<dd>or <b>--stride=L</b> Hyperslab stride. Default: 1 in all dimensions.</dd> 
<dt><b>-c L</b></dt> 
<dd>or <b>--count=L</b> Number of blocks to include in the selection.</dd> 
<dt><b>-k L</b></dt> 
<dd>or <b>--block=L</b> Size of block in hyperslab. Default: 1 in all dimensions.</dd> 
<dt><b>--</b></dt> 
<dd>Indicate that all following arguments are non-options. E.g., to dump a file called `-f', use h5dump -- -f.</dd> 
<dt><b>file</b></dt> 
<dd>The file to be examined.</dd>
</dl>
<p>The option parameters listed above are defined as follows:</p>
<dl> 
<dt><b>D</b></dt> 
<dd>which file driver to use in opening the file. Acceptable values are &quot;sec2&quot;, &quot;family&quot;, &quot;split&quot;, &quot;multi&quot;, and &quot;stream&quot;. Without the file driver flag the file will be opened with each driver in turn and in the order specified above until one driver succeeds in opening the file.</dd> 
<dt><b>P</b></dt> 
<dd>The full path from the root group to the object</dd> 
<dt><b>T</b></dt> 
<dd>The name of the datatype</dd> 
<dt><b>F</b></dt> 
<dd>A filename</dd> 
<dt><b>N</b></dt> 
<dd>An integer greater than 1</dd> 
<dt><b>L</b></dt> 
<dd>A list of integers, the number of which is equal to the number of dimensions in the dataspace being queried</dd> 
<dt><b>U</b></dt> 
<dd>A URI (as defined in [IETF RFC 2396], updated by [IETF RFC 2732]) that refers to the DTD to be used to validate the XML</dd>
</dl>
<p>Subsetting paramaters can also be expressed in a convenient compact form, as follows:</p>
<p>--dataset=&quot;/foo/mydataset[START;STRIDE;COUNT;BLOCK]&quot;</p>
<p>All of the semicolons (;) are required, even when a parameter value is not specified. When not specified, default parameter values are used.</p>
 <h2>EXAPLES</h2>
<dl> 
<dt>1.</dt> 
<dd>Dumping the group /GroupFoo/GroupBar in the file quux.h5:</dd>
</dl>
<p><br/> h5dump -g /GroupFoo/GroupBar quux.h5</p>
<dl> 
<dt>2.</dt> 
<dd>Dumping the dataset Fnord in the group /GroupFoo/GroupBar in the file quux.h5:</dd>
</dl>
<p><br/> h5dump -d /GroupFoo/GroupBar/Fnord quux.h5</p>
<dl> 
<dt>3.</dt> 
<dd>Dumping the attribute metadata of the dataset Fnord which is in group /GroupFoo/GroupBar in the file quux.h5:</dd>
</dl>
<p><br/> h5dump -a /GroupFoo/GroupBar/Fnord/metadata quux.h5</p>
<dl> 
<dt>4.</dt> 
<dd>Dumping the attribute metadata which is an attribute of the root group in the file quux.h5:</dd>
</dl>
<p><br/> h5dump -a /metadata quux.h5</p>
<dl> 
<dt>5.</dt> 
<dd>Producing an XML listing of the file bobo.h5:</dd>
</dl>
<p><br/> h5dump --xml bobo.h5 &gt; bobo.h5.xml</p>
<dl> 
<dt>6.</dt> 
<dd>Dumping a subset of the dataset /GroupFoo/databar/ in the file quux.h5</dd>
</dl>
<p>h5dump -d /GroupFoo/databar --start=&quot;1,1&quot; --stride=&quot;2,3&quot; --count=&quot;3,19&quot; --block=&quot;1,1&quot; quux.h5</p>
<dl> 
<dt>7.</dt> 
<dd>The same example using the short form to specify the subsetting parameters:</dd>
</dl>
<p>h5dump -d &quot;/GroupFoo/databar[1,1;2,3;3,19;1,1]&quot; quux.h5</p> <h2>CURRENT STATUS</h2>
<p>The current version of h5dump displays the following information:</p>
<p>* Group</p><p>o group attribute (see Attribute)</p>
<p>o group member</p><p>* Dataset</p><p>o dataset attribute (see Attribute)</p>
<p>o dataset type (see Datatype)</p>
<p>o dataset space (see Dataspace)</p>
<p>o dataset data</p><p>* Attribute</p><p>o attribute type (see Datatype)</p>
<p>o attribute space (see Dataspace)</p>
<p>o attribute data</p><p>* Datatype</p><p>o integer type</p><p>- H5T_STD_I8BE, H5T_STD_I8LE, H5T_STD_I16BE, ...</p><p>o floating point type</p><p>- H5T_IEEE_F32BE, H5T_IEEE_F32LE, H5T_IEEE_F64BE, ...</p><p>o string type</p>
<p>o compound type</p><p>- named, unnamed and transient compound type - integer, floating or string type member</p><p>o opaque types</p>
<p>o reference type</p><p>- object references</p>
<p>- data regions</p><p>o enum type</p>
<p>o variable-length datatypes</p><p>- atomic types only</p>
<p>- scalar or single dimensional array of variable-length types supported</p>
<p>* Dataspace</p><p>o scalar and simple space</p><p>* Soft link</p>
<p>* Hard link</p>
<p>* Loop detection</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-h5ls/">h5ls</a></i>(1), <i><a href="/docs/linux/man/1-h5diff/">h5diff</a></i>(1), <i><a href="/docs/linux/man/1-h5repart/">h5repart</a></i>(1), <i><a href="/docs/linux/man/1-h5import/">h5import</a></i>(1), <i><a href="/docs/linux/man/1-gif2h5/">gif2h5</a></i>(1), <i><a href="/docs/linux/man/1-h52gif/">h52gif</a></i>(1), <i>h5perf</i>(1)</p>

<p>* HDF5 Data Description Language syntax at file:///usr/share/doc/libhdf5-doc/html/ddl.html</p>
<p>* HDF5 XML Schema at http://hdf.ncsa.uiuc.edu/DTDs/HDF5-File.xsd</p>
<p>* HDF5 XML information at http://hdf.ncsa.uiuc.edu/HDF5/XML/</p>
