---
title: "Bio::MAGE::XML::Reader(3)"
name: "bio-mage-xml-reader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-xml-reader/"
description: "Bio::MAGE::XML::Reader – a module for exporting MAGE-ML"
---

<p>Bio::MAGE::XML::Reader – a module for exporting MAGE-ML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::XML::Reader;
  my $reader = Bio::MAGE::XML::Reader-&gt;new(handler=&gt;$handler,
                                         sax1=&gt;$sax1,
                                         verbose=&gt;$verbose,
                                         log_file=&gt;\*STDERR,
                                        );
  # set the sax1 attribute
  $reader-&gt;sax1($bool);
  # get the current value
  $value = $reader-&gt;sax1();
  # set the content/document handler - this method is provided for completeness
  # the value should be set in the call to the constructor to be effective
  $reader-&gt;handler($HANDLER);
  # get the current handler
  $handler = $reader-&gt;handler();
  # set the attribute
  $reader-&gt;verbose($integer);
  # get the current value
  $value = $reader-&gt;verbose();
  # set the attribute
  $reader-&gt;log_file($filename);
  # get the current value
  $value = $reader-&gt;log_file();
  # whether to read data cubes externally (default == FALSE)
  $writer-&gt;external_data($bool);
  my $fh = \*STDOUT;
  my $mage = $reader-&gt;read($file_name);</code></pre><h2>DESCRIPTION</h2>
<p>Methods for transforming information from a MAGE-OM objects into MAGE-ML.</p> <h3>ATTRIBUTE METHODS</h3>
<p>These methods have a polymorphic setter/getter method that sets an attribute which affects the parsing of MAGE-ML. If given a value, the method will save the value to the attribute, if invoked with no argument it will return the current value of the attribute.</p>
<p>These attributes can all be set in the call to the constructor using the named parameter style.</p>
<dl> 
<dt>sax1</dt> 
<dd>This attribute determines whether a SAX1 parser and DocumentHandler or a SAX2XMLReader and a ContentHandler will be used for parsing. The default is to use a SAX2 parser.</dd> 
<dt>handler</dt> 
<dd>If an application needs a custom handler it can set this attribute in the call to the constructor. It is advised that the object use inherit either from Bio::MAGE::XML::Handler::ContentHandler (if using SAX2) or Bio::MAGE::DocumentHandler if using SAX1. In particular, whatever class is used, it needs to implement the following methods:</dd>
</dl> <ul> <li>verbose <p>called with the integer parameter that specifies the desired level of output</p> </li> <li>log_file <p>called with the file handle to which output should be sent</p> </li> <li>init <p>called during the constructor for any needed work</p> </li>
</ul>  <h3>parser</h3>
<pre> Title   : parser
 Usage   : $obj-&gt;parser($newval)
 Function: 
 Example : 
 Returns : value of parser (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
<dl> 
<dt>verbose</dt> 
<dd>This attribute determines the desired level of output during the parse. The default is no output. A positive value increases the amount of information.</dd> 
<dt>log_file</dt> 
<dd>This attribute specifies a file handle to which parse output will be directed. It is only needed if verbose is positive.</dd> 
<dt>external_data($bool)</dt> 
<dd>If defined, this will cause all BioAssayData objects to read themselves out using the DataExternal format. <p><b>Default Value:</b> false</p> </dd> 
<dt>resolve_identifiers</dt> 
<dd>This attribute specifies whether the reader should attempt to track unhandled identifiers in the document, and then resolve them when parsing is over. This can be a huge performance hit if you know that all identifiers wil not resolve. <p><b>Default Value:</b> false</p> </dd>
</dl> <h3>INSTANCE METHODS</h3>
<dl> 
<dt>$self-&gt;read($file_name)</dt> 
<dd>This method will open the MAGE-ML file specified by $file_name and if the &quot;handler&quot; attribute is not set, it will create either a SAX2 parser or a SAX1 parser (depending on the value of the C &lt;sax1&gt; attribute) and parse the file. <p>&quot;read()&quot; can read from STDIN by specifying '-' as the filename. This enables you to handle compressed XML files:</p>  <pre>  gzip -dc file.xml.gz | read.pl [options]
    </pre> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 172:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 190:</dt> 
<dd>'=item' outside of any '=over'</dd>
</dl>
