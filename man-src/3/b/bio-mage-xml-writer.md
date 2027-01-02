---
title: "Bio::MAGE::XML::Writer(3)"
name: "bio-mage-xml-writer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-xml-writer/"
description: "Bio::MAGE::XML::Writer – a module for exporting MAGE-ML"
---

<p>Bio::MAGE::XML::Writer – a module for exporting MAGE-ML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::XMLUtils;
  my $writer = Bio::MAGE::XML::Writer-&gt;new(@args);
  $writer-&gt;write($mage);
  #
  # attributes to modify where the output is written
  #
  # set the output filehandle
  my $fh = \*STDOUT;
  $writer-&gt;fh($fh);
  # whether to write data cubes externally (default == FALSE)
  $writer-&gt;external_data($bool);
  # which directory to write external data cubes (default == /tmp)
  $writer-&gt;external_data_dir($path);
  # whether the to interpret the C&lt;cube&gt; as data or a file
  # path (default == FALSE)
  $writer-&gt;cube_holds_path($bool);
  #
  # attributes to modify the output format
  #
  # which format is the external data file
  $writer-&gt;data_format($dataformat);
  # to change the level of indent for each new tag (defaul == 2)
  $writer-&gt;indent_increment($num);
  # to change the beginning indent level (defaul == 0)
  $writer-&gt;indent_level($num);
  # set to true to not format attributes (default == FALSE)
  $writer-&gt;attrs_on_one_line($bool);
  # how many extra spaces attributes should be indented past start
  # tag end (default == 1)
  $writer-&gt;attr_indent($num);
  # whether to write all sub-tags on the same line (default == undef)
  $writer-&gt;collapse_tag($bool);
  #
  # attributes to modify the the document
  #
  # to change the encoding (default == ISO-8859-1)
  $writer-&gt;encoding($format);
  # to set the public id (default == undef)
  $writer-&gt;public_id($id);
  # to change the system id (default == MAGE-ML.dtd)
  $writer-&gt;system_id($id);
  # check to see that objects set more than just identifier (default == TRUE)
  $writer-&gt;empty_identifiable_check();
  #
  # attributes to handle identifiers
  #
  # whether to create identifiers if not specified (default == FALSE)
  $writer-&gt;generate_new_identifiers();
  # code reference to be invoked for creating new identifiers
  $writer-&gt;generate_identifier();</code></pre><h2>DESCRIPTION</h2>
<p>Methods for transforming information from a MAGE-OM objects into MAGE-ML.</p> <h2>METHODS</h2>
<dl> 
<dt>write($MAGE_object);</dt> 
<dd>&quot;write()&quot; prints the objects contained in $MAGE_object as MAGE-ML to the file handle used by the writer.</dd>
</dl> <h2>ATTRIBUTE METHODS</h2>
<pre>  The following methods must all be invoked using an instance of Bio::MAGE::XML::Writer;
</pre>
<dl> 
<dt>indent_level($num)</dt> 
<dd>This attribute controls the current level of indentation while writing a document. It should not be manipulated by users, unless for some reason you wanted to set the starting indent level to something other than zero. <p><b>Default Value:</b> 0 (zero)</p> </dd> 
<dt>indent_increment($num)</dt> 
<dd>This attribute controls the the number of spaces that added to the indent for every new level of elements. <p><b>Default Value:</b> 2</p> </dd> 
<dt>attrs_on_one_line($bool)</dt> 
<dd>This attribute controls whether attribute values should be pretty-printed. If true, attributes will not pretty-printed, but will instead be written out all on one line. <p><b>Default Value:</b> false</p> </dd> 
<dt>attr_indent($bool)</dt> 
<dd>Controls how many spaces past the end start tag that attributes should be indented. This example shows an &quot;attr_inden&quot; of 1:  <pre>      &lt;Reporter identifier=&quot;Reporter:X Units Per Pixel&quot;
                name=&quot;X Units Per Pixel&quot;&gt;
    </pre> <p>The following illustrates and &quot;attr_indent&quot; of -2:</p>  <pre>      &lt;Person firstName=&quot;John&quot;
           identifier=&quot;Person:John Smith&quot;
           name=&quot;John Smith&quot;
           lastName=&quot;Smith&quot;&gt;
    </pre> <p><b>Default Value:</b> 1</p> </dd> 
<dt>collapse_tag($bool)</dt> 
<dd>This attribute is not very useful at the moment. In the future it may be used to specify tags that should have their contents all on a single line. <p>Currently it controls whether or not to write a newline after each elements start tag, with no method to decide to write or not to write based on the name of the tag.</p> <p><b>Default Value:</b> false</p> </dd> 
<dt>encoding($string)</dt> 
<dd>This is the value that value be written out as the encoding attribute for the XML Declaration of the output MAGE-ML document:  <pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;ISO-8859-1&quot; standalone=&quot;no&quot;?&gt;
    </pre> <p><b>Default Value:</b> ISO-8859-1</p> </dd> 
<dt>public)_id($string)</dt> 
<dd>If defined, this value will be written out as the value of the PUBLIC attribute of the DOCTYPE tag in the output MAGE-ML document. <p><b>Default Value:</b> undef</p> </dd> 
<dt>system_id($string)</dt> 
<dd>If defined, this value will be written out as the value of the SYSTEM attribute of the DOCTYPE tag in the output MAGE-ML document:  <pre>  &lt;!DOCTYPE MAGE-ML  SYSTEM &quot;MAGE-ML.dtd&quot;&gt;
    </pre> <p><b>Default Value:</b> MAGE-ML.dtd</p> </dd> 
<dt>generate_identifier($code_ref)</dt> 
<dd>This attribute stores a code reference that will be invoked to create a new identifier for any object that does not already have one defined. This will happen only if the &quot;generate_new_identifiers&quot; attribute is set to true. <p><b>Default Value:</b> \&amp;identifier_generation</p> </dd> 
<dt>generate_new_identifier($bool)</dt> 
<dd>If this attribute is set to true, the code reference store in the &quot;generate_identifier&quot; attribute will be invoked to create a new identifier for any object that does not already have one defined. <p><b>Default Value:</b> false</p> </dd> 
<dt>fh($file_handle)</dt> 
<dd>This is the file handle to which the MAGE-ML document will be written. <p><b>Default Value:</b> undef</p> </dd> 
<dt>external_data($bool)</dt> 
<dd>If defined, this will cause all BioAssayData objects to write themselves out using the DataExternal format. <p><b>Default Value:</b> false</p> </dd> 
<dt>data_format($format)</dt> 
<dd>$format is either 'tab delimited' or 'space delimited' <p><b>Default Value:</b> 'tab delimited'</p> </dd> 
<dt>external_data_dir($path)</dt> 
<dd>The &quot;fh&quot; attribute only controls where the main MAGE-ML document is written. If the &quot;external_data&quot; attribute is set, the writer will also create a separate external data file for each data cube. <p>The &quot;external_data_dir&quot; controls what director those files are written to.</p> <p><b>Default Value:</b> /tmp</p> </dd> 
<dt>cube_holds_path($path)</dt> 
<dd>Sometimes, you already have your data written to an external file, and you simply want to reuse the file without any extra overhead. The &quot;cube_holds_path&quot; attribute controls indicates that you are storing the path to the external file in the &quot;cube&quot; attribute of the &quot;BioDataCube&quot; objects. <p><b>Default Value:</b> false</p> </dd> 
<dt>empty_identifiable_check($bool)</dt> 
<dd>If true, all objects that define an &quot;identifier&quot; attribute and no other attributes will only be included as &lt;*_ref&gt; elements. <p><b>NOTE:</b> Currently no checking of association values is made, only attributes. So if you want to ensure that an Identifiable object is written, make sure that you set the &quot;name&quot; attribute as well as the &quot;identifier&quot; attribute.</p> <p><b>Default Value:</b> true</p> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 147:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 656:</dt> 
<dd>You forgot a '=back' before '=head1'</dd> 
<dt>Around line 660:</dt> 
<dd>=over without closing =back</dd>
</dl>
