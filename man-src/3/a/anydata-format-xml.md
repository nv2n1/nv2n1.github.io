---
title: "AnyData::Format::XML(3)"
name: "anydata-format-xml"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-xml/"
description: "AnyData::Format::XML – This module allows you to create, search, modify and/or convert XML data and files by treating them as databases without having to actually create separate database files."
---

<pre> AnyData::Format::XML - tiedhash and DBI access to XML
</pre> <h2>SYNOPSIS</h2>
<pre><code> # access XML data via a multidimensional tied hash
 # see AnyData.pod for full details
 #
 use AnyData;
 my $table = adTie( 'XML', $file, $mode, $flags );
 OR
 # convert data to and from XML
 # see AnyData.pod for full details
 #
 use AnyData;
 adConvert( 'XML', $file1, $any_other_format, $file2, $flags );
 adConvert( $any_other_format, $file1, 'XML', $file2, $flags );
 OR
 # access the data via DBI and SQL
 # see DBD::AnyData.pod for full details
 #
 use DBI;
 my $dbh = DBI-&gt;connect( 'dbi:AnyData' );
 $dbh-&gt;func('mytable','XML',$file,$flags,'ad_catalog');</code></pre><p>See below for a description of the optional flags that apply to all of these examples.</p><h2>DESCRIPTION</h2>
<p>This module allows you to create, search, modify and/or convert XML data and files by treating them as databases without having to actually create separate database files. The data can be accessed via a multidimensional tiedhash using AnyData.pm or via DBI and SQL commands using DBD::AnyData.pm. See those modules for complete details of usage.</p>
<p>The module is built on top of Michel Rodriguez's excellent XML::Twig which means that the AnyData interfaces can now include information from DTDs, be smarter about inferring data structure, reduce memory consumption on huge files, and provide access to many powerful features of XML::Twig and XML::Parser on which it is based.</p>
<p>Importing options allow you to import/access/modify XML of almost any length or complexity. This includes the ability to access different subtrees as separate or joined databases.</p>
<p>Exporting and converting options allow you to take data from almost any source (a perl array, any DBI database, etc.) and output it as an XML file. You can control the formatting of the resulting XML either by supplying a DTD listing things like nesting of tags and which columns should be output as attributes and/or you can use XML::Twig pretty_print settings to generate half a dozen different levels of compactness or whitespace in how the XML looks.</p>
<p>The documentation below outlines the special flags that can be used in either of the interfaces to fine-tune how the XML is treated.</p>
<p>The flags listed below define the relationship between tags and attributes in the XML document and columns in the resulting database. In many cases, you can simply accept the defaults and the database will be built automatically. However, you can also fine tune the generation of the database by specifying which tags and attributes you are interested in and their relationship with database columns.</p> <h2>USAGE</h2> <h3>Prerequisites</h3>
<p>To use the tied hash interface, you will need</p>

<pre> AnyData
 XML::Twig
 XML::Parser
</pre>
<p>To use the DBI/SQL interface, you will need those, and also</p>

<pre> DBI
 DBD::AnyData
</pre> <h3>Required flags ( none )</h3>
<p>If no flags are specified, then the module determines the database structure from examining the file or data itself, making use of the DTD if there is one, otherwise scanning the first child of the XML tree for structural information.</p> <h3>Optional flags</h3>
<pre> If the default behavior is not sufficient, you may either specify a
 &quot;record_tag&quot; which will be used to define column names, or you can define an
 entire tag-to-column mapping.
</pre>
<p>For simple XML, no flags are necessary:</p>

<pre> &lt;table&gt;
    &lt;row row_id=&quot;1&quot;&gt;&lt;name&gt;Joe&lt;/name&gt;&lt;location&gt;Seattle&lt;/location&gt;&lt;/row&gt;
    &lt;row row_id=&quot;2&quot;&gt;&lt;name&gt;Sue&lt;/name&gt;&lt;location&gt;Portland&lt;/location&gt;&lt;/row&gt;
 &lt;/table&gt;
</pre>
<p>The record_tag will default to the first child, namely &quot;row&quot;. The column names will be generated from the attributes of the record tag and all of the tags included under the record tag, so the column names in this example will be &quot;row_id&quot;,&quot;name&quot;,&quot;location&quot;.</p>
<p>If the record_tag is not the first child, you will need to specify it. For example:</p>

<pre> &lt;db&gt;
   &lt;table table_id=&quot;1&quot;&gt;
     &lt;row row_id=&quot;1&quot;&gt;&lt;name&gt;Joe&lt;/name&gt;&lt;location&gt;Seattle&lt;/location&gt;&lt;/row&gt;
     &lt;row row_id=&quot;2&quot;&gt;&lt;name&gt;Sue&lt;/name&gt;&lt;location&gt;Portland&lt;/location&gt;&lt;/row&gt;
   &lt;/table&gt;
   &lt;table table_id=&quot;2&quot;&gt;
     &lt;row row_id=&quot;1&quot;&gt;&lt;name&gt;Bob&lt;/name&gt;&lt;location&gt;Boise&lt;/location&gt;&lt;/row&gt;
     &lt;row row_id=&quot;2&quot;&gt;&lt;name&gt;Bev&lt;/name&gt;&lt;location&gt;Billings&lt;/location&gt;&lt;/row&gt;
   &lt;/table&gt;
 &lt;/db&gt;
</pre>
<p>In this case you will need to specify &quot;row&quot; as the record_tag since it is not the first child of the tree. The column names will be generated from the attributes of row's parent (if the parent is not the root), from row's attributes and sub tags, i.e. &quot;table_id&quot;,&quot;row_id&quot;,&quot;name&quot;,&quot;location&quot;.</p>
<p>In some cases you will need to specify an entire tag-to-column mapping. For example, if you want to use a different name for the database column than is used in the XML (especially if the XML tag is not a valid SQL column name). You'd also need to specify a mapping if there are two tags with the same name in different places in the XML tree.</p>
<p>The column mapping is a reference to an array of column definitions. A column definition is either a simple name of a tag, or a hash reference with the key containing the full path of the XML tag and the value containing the desired column name alias.</p>
<p>For example:</p>

<pre>  col_map =&gt; [ 'part_id', 'part_name', 'availability' ];
</pre>
<p>That will find the first three tags with those names and create the database using the same names for the tags.</p>
<p>Or:</p>

<pre>  col_map =&gt; [
               { '/parts/shop/id'        =&gt; 'shop_id'},
               { '/parts/shop/part/id'   =&gt; 'part_id'},
               { '/parts/shop/part/name' =&gt; 'part_name'},
             ];
</pre>
<p>That would find the three tags referenced on the left and create a database with the three column names referenced on the right.</p>
<p>When exporting XML, you can specify a DTD to control the output. For example, if you import a table from CSV or from an Array, you can output as XML and specify which of the columns become tags and which become attributes and also specify the nesting of the tags in your DTD.</p>
<p>The XML format parser is built on top of Michel Rodriguez's excellent XML::Twig which is itself based on XML::Parser. Parameters to either of those modules may be passed in the flags for <b>adTie()</b> and the other commands including the &quot;prettyPrint&quot; flag to specify how the output XML is displayed and things like ProtocolEncoding. ProtocolEncoding defaults to 'ISO-8859-1', all other flags keep the defaults of XML::Twig and XML::Parser. See the documentation of those modules for details;</p>

<pre> CAUTION: Unlike other formats, the XML format does not save changes to
 the file as they are entered, but only saves the changes when you explicitly
 request them to be saved with the adExport() command.
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
