---
title: "SQL::Translator::Producer::XML::SQLFairy(3)"
name: "sql-translator-producer-xml-sqlfairy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-xml-sqlfairy/"
description: "SQL::Translator::Producer::XML::SQLFairy – SQLFairy's default XML format"
---

<p>SQL::Translator::Producer::XML::SQLFairy – SQLFairy's default XML format</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t              = SQL::Translator-&gt;new(
      from           =&gt; 'MySQL',
      to             =&gt; 'XML-SQLFairy',
      filename       =&gt; 'schema.sql',
      show_warnings  =&gt; 1,
  );
  print $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>Creates XML output of a schema, in the flavor of XML used natively by the SQLFairy project (SQL::Translator). This format is detailed here.</p>
<p>The XML lives in the &quot;http://sqlfairy.sourceforge.net/sqlfairy.xml&quot; namespace. With a root element of &lt;schema&gt;.</p>
<p>Objects in the schema are mapped to tags of the same name as the objects class (all lowercase).</p>
<p>The attributes of the objects (e.g. $field-&gt;name) are mapped to attributes of the tag, except for sql, comments and action, which get mapped to child data elements.</p>
<p>List valued attributes (such as the list of fields in an index) get mapped to comma separated lists of values in the attribute.</p>
<p>Child objects, such as a tables fields, get mapped to child tags wrapped in a set of container tags using the plural of their contained classes name.</p>
<p>An objects' extra attribute (a hash of arbitrary data) is mapped to a tag called extra, with the hash of data as attributes, sorted into alphabetical order.</p>
<p>e.g.</p>

<pre>    &lt;schema name=&quot;&quot; database=&quot;&quot;
      xmlns=&quot;http://sqlfairy.sourceforge.net/sqlfairy.xml&quot;&gt;
      &lt;tables&gt;
        &lt;table name=&quot;Story&quot; order=&quot;1&quot;&gt;
          &lt;fields&gt;
            &lt;field name=&quot;id&quot; data_type=&quot;BIGINT&quot; size=&quot;20&quot;
              is_nullable=&quot;0&quot; is_auto_increment=&quot;1&quot; is_primary_key=&quot;1&quot;
              is_foreign_key=&quot;0&quot; order=&quot;3&quot;&gt;
              &lt;extra ZEROFILL=&quot;1&quot; /&gt;
              &lt;comments&gt;&lt;/comments&gt;
            &lt;/field&gt;
            &lt;field name=&quot;created&quot; data_type=&quot;datetime&quot; size=&quot;0&quot;
              is_nullable=&quot;1&quot; is_auto_increment=&quot;0&quot; is_primary_key=&quot;0&quot;
              is_foreign_key=&quot;0&quot; order=&quot;1&quot;&gt;
              &lt;extra /&gt;
              &lt;comments&gt;&lt;/comments&gt;
            &lt;/field&gt;
            ...
          &lt;/fields&gt;
          &lt;indices&gt;
            &lt;index name=&quot;foobar&quot; type=&quot;NORMAL&quot; fields=&quot;foo,bar&quot; options=&quot;&quot; /&gt;
          &lt;/indices&gt;
        &lt;/table&gt;
      &lt;/tables&gt;
      &lt;views&gt;
        &lt;view name=&quot;email_list&quot; fields=&quot;email&quot; order=&quot;1&quot;&gt;
          &lt;sql&gt;SELECT email FROM Basic WHERE email IS NOT NULL&lt;/sql&gt;
        &lt;/view&gt;
      &lt;/views&gt;
    &lt;/schema&gt;
</pre>
<p>To see a complete example of the XML translate one of your schema :)</p>

<pre>  $ sqlt -f MySQL -t XML-SQLFairy schema.sql
</pre> <h2>ARGS</h2>
<dl> 
<dt>add_prefix</dt> 
<dd>Set to true to use the default namespace prefix of 'sqlf', instead of using the default namespace for &quot;http://sqlfairy.sourceforge.net/sqlfairy.xml namespace&quot; <p>e.g.</p>  <pre> &lt;!-- add_prefix=0 --&gt;
 &lt;field name=&quot;foo&quot; /&gt;
 &lt;!-- add_prefix=1 --&gt;
 &lt;sqlf:field name=&quot;foo&quot; /&gt;
    </pre> </dd> 
<dt>prefix</dt> 
<dd>Set to the namespace prefix you want to use for the &quot;http://sqlfairy.sourceforge.net/sqlfairy.xml namespace&quot; <p>e.g.</p>  <pre> &lt;!-- prefix='foo' --&gt;
 &lt;foo:field name=&quot;foo&quot; /&gt;
    </pre> </dd> 
<dt>newlines</dt> 
<dd>If true (the default) inserts newlines around the XML, otherwise the schema is written on one line.</dd> 
<dt>indent</dt> 
<dd>When using newlines the number of whitespace characters to use as the indent. Default is 2, set to 0 to turn off indenting.</dd>
</dl> <h2>LEGACY FORMAT</h2>
<p>The previous version of the SQLFairy XML allowed the attributes of the schema objects to be written as either xml attributes or as data elements, in any combination. The old producer could produce attribute only or data element only versions. While this allowed for lots of flexibility in writing the XML the result is a great many possible XML formats, not so good for DTD writing, XPathing etc! So we have moved to a fixed version described above.</p>
<p>This version of the producer will now only produce the new style XML. To convert your old format files simply pass them through the translator :)</p>

<pre> $ sqlt -f XML-SQLFairy -t XML-SQLFairy schema-old.xml &gt; schema-new.xml
</pre> <h2>AUTHORS</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;, Darren Chamberlain &lt;darren@cpan.org&gt;, Mark Addison &lt;mark.addison@itn.co.uk&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), SQL::Translator, SQL::Translator::Parser::XML::SQLFairy, SQL::Translator::Schema, XML::Writer.</p>
