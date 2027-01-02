---
title: "SQL::Translator::Parser::XML::SQLFairy(3)"
name: "sql-translator-parser-xml-sqlfairy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-xml-sqlfairy/"
description: "SQL::Translator::Parser::XML::SQLFairy – parser for SQL::Translator's XML."
---

<p>SQL::Translator::Parser::XML::SQLFairy – parser for SQL::Translator's XML.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator = SQL::Translator-&gt;new( show_warnings  =&gt; 1 );
  my $out = $obj-&gt;translate(
      from     =&gt; 'XML-SQLFairy',
      to       =&gt; 'MySQL',
      filename =&gt; 'schema.xml',
  ) or die $translator-&gt;error;
  print $out;</code></pre><h2>DESCRIPTION</h2>
<p>This parser handles the flavor of XML used natively by the SQLFairy project (SQL::Translator). The XML must be in the XML namespace &quot;http://sqlfairy.sourceforge.net/sqlfairy.xml&quot;. See SQL::Translator::Producer::XML::SQLFairy for details of this format.</p>
<p>You do not need to specify every attribute of the Schema objects as any missing from the XML will be set to their default values. e.g. A field could be written using only;</p>

<pre> &lt;sqlf:field name=&quot;email&quot; data_type=&quot;varchar&quot; size=&quot;255&quot; /&gt;
</pre>
<p>Instead of the full;</p>

<pre> &lt;sqlf:field name=&quot;email&quot; data_type=&quot;varchar&quot; size=&quot;255&quot; is_nullable=&quot;1&quot;
   is_auto_increment=&quot;0&quot; is_primary_key=&quot;0&quot; is_foreign_key=&quot;0&quot; order=&quot;4&quot;&gt;
   &lt;sqlf:comments&gt;&lt;/sqlf:comments&gt;
 &lt;/sqlf:field&gt;
</pre>
<p>If you do not explicitly set the order of items using order attributes on the tags then the order the tags appear in the XML will be used.</p> <h3>default_value</h3>
<p>Leave the attribute out all together to use the default in SQL::Translator::Schema::Field. Use empty quotes or 'EMPTY_STRING' for a zero length string. 'NULL' for an explicit null (currently sets default_value to undef in the field object).</p>

<pre>  &lt;sqlf:field default_value=&quot;&quot; /&gt;                &lt;!-- Empty string --&gt;
  &lt;sqlf:field default_value=&quot;EMPTY_STRING&quot; /&gt;    &lt;!-- Empty string --&gt;
  &lt;sqlf:field default_value=&quot;NULL&quot; /&gt;            &lt;!-- NULL --&gt;
</pre> <h3>ARGS</h3>
<p>Doesn't take any extra parser args at the moment.</p> <h2>LEGACY FORMAT</h2>
<p>The previous version of the SQLFairy XML allowed the attributes of the schema objects to be written as either xml attributes or as data elements, in any combination. While this allows for lots of flexibility in writing the XML the result is a great many possible XML formats, not so good for DTD writing, XPathing etc! So we have moved to a fixed version described in SQL::Translator::Producer::XML::SQLFairy.</p>
<p>This version of the parser will still parse the old formats and emit warnings when it sees them being used but they should be considered <b>heavily</b> <b>depreciated</b>.</p>
<p>To convert your old format files simply pass them through the translator :)</p>

<pre> $ sqlt -f XML-SQLFairy -t XML-SQLFairy schema-old.xml &gt; schema-new.xml
</pre> <h2>BUGS</h2>
<p>Ignores the order attribute for Constraints, Views, Indices, Views, Triggers and Procedures, using the tag order instead. (This is the order output by the SQLFairy XML producer).</p> <h2>SEE ALSO</h2>
<p>perl, SQL::Translator, SQL::Translator::Producer::XML::SQLFairy, SQL::Translator::Schema.</p> <h2>TODO</h2>
<ul> <li>Support options attribute.</li> <li>Test foreign keys are parsed ok.</li> <li>Control over defaulting.</li>
</ul> <h2>AUTHOR</h2>
<p>Mark D. Addison &lt;mark.addison@itn.co.uk&gt;, Jonathan Yu &lt;frequency@cpan.org&gt;</p>
