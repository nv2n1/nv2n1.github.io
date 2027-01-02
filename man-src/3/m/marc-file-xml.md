---
title: "MARC::File::XML(3)"
name: "marc-file-xml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-xml/"
description: "MARC::File::XML – Work with MARC data encoded as XML"
---

<p>MARC::File::XML – Work with MARC data encoded as XML</p> <h2>SYNOPSIS</h2>
<pre><code>    ## Loading with USE options
    use MARC::File::XML ( BinaryEncoding =&gt; 'utf8', RecordFormat =&gt; 'UNIMARC' );
    ## Setting the record format without USE options
    MARC::File::XML-&gt;default_record_format('USMARC');
    
    ## reading with MARC::Batch
    my $batch = MARC::Batch-&gt;new( 'XML', $filename );
    my $record = $batch-&gt;next();
    ## or reading with MARC::File::XML explicitly
    my $file = MARC::File::XML-&gt;in( $filename );
    my $record = $file-&gt;next();
    ## serialize a single MARC::Record object as XML
    print $record-&gt;as_xml();
    ## write a bunch of records to a file
    my $file = MARC::File::XML-&gt;out( 'myfile.xml' );
    $file-&gt;write( $record1 );
    $file-&gt;write( $record2 );
    $file-&gt;write( $record3 );
    $file-&gt;close();
    ## instead of writing to disk, get the xml directly 
    my $xml = join( "\n", 
        MARC::File::XML::header(),
        MARC::File::XML::record( $record1 ),
        MARC::File::XML::record( $record2 ),
        MARC::File::XML::footer()
    );</code></pre><h2>DESCRIPTION</h2>
<p>The MARC-XML distribution is an extension to the MARC-Record distribution for working with MARC21 data that is encoded as XML. The XML encoding used is the MARC21slim schema supplied by the Library of Congress. More information may be obtained here: http://www.loc.gov/standards/marcxml/</p>
<p>You must have MARC::Record installed to use MARC::File::XML. In fact once you install the MARC-XML distribution you will most likely not use it directly, but will have an additional file format available to you when you use MARC::Batch.</p>
<p>This version of MARC-XML supersedes an the versions ending with 0.25 which were used with the MARC.pm framework. MARC-XML now uses MARC::Record exclusively.</p>
<p>If you have any questions or would like to contribute to this module please sign on to the perl4lib list. More information about perl4lib is available at &lt;http://perl4lib.perl.org&gt;.</p> <h2>METHODS</h2>
<p>When you use MARC::File::XML your MARC::Record objects will have two new additional methods available to them:</p> <h3>MARC::File::XML-&gt;default_record_format([$format])</h3>
<p>Sets or returns the default record format used by MARC::File::XML. Valid formats are <b>MARC21</b>, <b>USMARC</b>, <b>UNIMARC</b> and <b>UNIMARCAUTH</b>.</p>

<pre>    MARC::File::XML-&gt;default_record_format('UNIMARC');
</pre> <h3><b>as_xml()</b></h3>
<p>Returns a MARC::Record object serialized in XML. You can pass an optional format parameter to tell MARC::File::XML what type of record (USMARC, UNIMARC, UNIMARCAUTH) you are serializing.</p>

<pre>    print $record-&gt;as_xml([$format]);
</pre> <h3>as_xml_record([$format])</h3>
<p>Returns a MARC::Record object serialized in XML without a collection wrapper. You can pass an optional format parameter to tell MARC::File::XML what type of record (USMARC, UNIMARC, UNIMARCAUTH) you are serializing.</p>

<pre>    print $record-&gt;as_xml_record('UNIMARC');
</pre> <h3>new_from_xml([$encoding, $format])</h3>
<p>If you have a chunk of XML and you want a record object for it you can use this method to generate a MARC::Record object. You can pass an optional encoding parameter to specify which encoding (UTF-8 or MARC-8) you would like the resulting record to be in. You can also pass a format parameter to specify the source record type, such as UNIMARC, UNIMARCAUTH, USMARC or MARC21.</p>

<pre>    my $record = MARC::Record-&gt;new_from_xml( $xml, $encoding, $format );
</pre>
<p>Note: only works for single record XML chunks.</p>
<p>If you want to write records as XML to a file you can use <b>out()</b> with <b>write()</b> to serialize more than one record as XML.</p> <h3><b>out()</b></h3>
<p>A constructor for creating a MARC::File::XML object that can write XML to a file. You must pass in the name of a file to write XML to. If the $encoding parameter or the DefaultEncoding (see above) is set to UTF-8 then the binmode of the output file will be set appropriately.</p>

<pre>    my $file = MARC::File::XML-&gt;out( $filename [, $encoding] );
</pre> <h3><b>write()</b></h3>
<p>Used in tandem with <b>out()</b> to write records to a file.</p>

<pre>    my $file = MARC::File::XML-&gt;out( $filename );
    $file-&gt;write( $record1 );
    $file-&gt;write( $record2 );
</pre> <h3><b>close()</b></h3>
<p>When writing records to disk the filehandle is automatically closed when you the MARC::File::XML object goes out of scope. If you want to close it explicitly use the <b>close()</b> method.</p>
<p>If you want to generate batches of records as XML, but don't want to write to disk you'll have to use <b>header()</b>, <b>record()</b> and <b>footer()</b> to generate the different portions.</p>

<pre>    $xml = join( &quot;\n&quot;,
        MARC::File::XML::header(),
        MARC::File::XML::record( $record1 ),
        MARC::File::XML::record( $record2 ),
        MARC::File::XML::record( $record3 ),
        MARC::File::XML::footer()
    );
</pre> <h3><b>header()</b></h3>
<p>Returns a string of XML to use as the header to your XML file.</p> <h3><b>footer()</b></h3>
<p>Returns a string of XML to use at the end of your XML file.</p> <h3><b>record()</b></h3>
<p>Returns a chunk of XML suitable for placement between the header and the footer.</p> <h3><b>decode()</b></h3>
<p>You probably don't ever want to call this method directly. If you do you should pass in a chunk of XML as the argument.</p>
<p>It is normally invoked by a call to <b>next()</b>, see MARC::Batch or MARC::File.</p> <h3>MARC::File::XML-&gt;set_parser($parser)</h3>
<p>Pass a XML::LibXML parser to MARC::File::XML for it to use. This is optional, meant for use by applications that maintain a shared parser object or which require that external entities be processed. Note that the latter is a potential security risk; see &lt;https://www.owasp.org/index.php/XML_External_Entity_(XXE)_Processing&gt;.</p> <h3><b>encode()</b></h3>
<p>You probably want to use the <b>as_xml()</b> method on your MARC::Record object instead of calling this directly. But if you want to you just need to pass in the MARC::Record object you wish to encode as XML, and you will be returned the XML as a scalar.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Support for callback filters in <b>decode()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://www.loc.gov/standards/marcxml/&gt;</dt> 
 
<dt>MARC::File::USMARC</dt> 
 
<dt>MARC::Batch</dt> 
 
<dt>MARC::Record</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>•</dt> 
<dd>Ed Summers &lt;ehs@pobox.com&gt;</dd>
</dl>
