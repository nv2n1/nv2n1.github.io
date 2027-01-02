---
title: "Autodia::Handler::Torque(3)"
name: "autodia-handler-torque"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-torque/"
description: "Autodia::Handler::Torque.pm – AutoDia handler for Torque xml database schema"
---

<p>Autodia::Handler::Torque.pm – AutoDia handler for Torque xml database schema</p> <h2>INTRODUCTION</h2>
<p>This provides Autodia with the ability to read Torque Database Schema files, allowing you to convert them via the Diagram Export methods to images (using GraphViz and VCG) or html/xml using custom templates or to Dia.</p> <h2>SYNOPSIS</h2>
<pre><code>use Autodia::Handler::Torque;
my $handler = Autodia::Handler::dia-&gt;New(\%Config);</code></pre><p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p><h2>Description</h2>
<p>The Torque handler will parse the xml file using XML::Simple and populating the diagram object with class, superclass, and relationships representing tables and relationships.</p>
<p>The Torque handler is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language.</p>
<p>An example Torque database schema is shown here - its actually a rather nice format apart from the Java studlyCaps..</p>
<p>&lt;?xml version=&quot;1.0&quot; encoding=&quot;ISO-8859-1&quot; standalone=&quot;no&quot; ?&gt;</p>
<p>&lt;!DOCTYPE database SYSTEM &quot;http://db.apache.org/torque/dtd/database_3_0_1.dtd&quot;&gt;</p>
<p>&lt;database name=&quot;INTERPLANETARY&quot;&gt;</p>

<pre>  &lt;table name=&quot;CIVILIZATION&quot;&gt;
    &lt;column name=&quot;CIV_ID&quot; required=&quot;true&quot; autoIncrement=&quot;true&quot; primaryKey=&quot;true&quot; type=&quot;INTEGER&quot;/&gt;
    &lt;column name=&quot;NAME&quot; required=&quot;true&quot; type=&quot;LONGVARCHAR&quot;/&gt;
  &lt;/table&gt;
  &lt;table name=&quot;CIV_PEOPLE&quot;&gt;
    &lt;column name=&quot;CIV_ID&quot; required=&quot;true&quot; primaryKey=&quot;true&quot; type=&quot;INTEGER&quot;/&gt;
    &lt;column name=&quot;PEOPLE_ID&quot; required=&quot;true&quot; primaryKey=&quot;true&quot; type=&quot;INTEGER&quot;/&gt;
    &lt;foreign-key foreignTable=&quot;CIVILIZATION&quot;&gt;
        &lt;reference local=&quot;CIV_ID&quot; foreign=&quot;CIV_ID&quot;/&gt;
    &lt;/foreign-key&gt;
    &lt;foreign-key foreignTable=&quot;PEOPLE&quot;&gt;
        &lt;reference local=&quot;PEOPLE_ID&quot; foreign=&quot;PEOPLE_ID&quot;/&gt;
    &lt;/foreign-key&gt;
  &lt;/table&gt;
  &lt;table name=&quot;PEOPLE&quot;&gt;
    &lt;column name=&quot;PEOPLE_ID&quot; required=&quot;true&quot; autoIncrement=&quot;true&quot; primaryKey=&quot;true&quot; type=&quot;INTEGER&quot;/&gt;
    &lt;column name=&quot;NAME&quot; required=&quot;true&quot; size=&quot;255&quot; type=&quot;VARCHAR&quot;/&gt;
    &lt;column name=&quot;SPECIES&quot; type=&quot;INTEGER&quot; default=&quot;-2&quot;/&gt;
    &lt;column name=&quot;PLANET&quot; type=&quot;INTEGER&quot; default=&quot;-1&quot;/&gt;
  &lt;/table&gt;
&lt;/database&gt;
</pre> <h2>METHODS</h2> <h3>CONSTRUCTION METHOD</h3>
<p>use Autodia::Handler::Torque;</p>
<p>my $handler = Autodia::Handler::Torque-&gt;New(\%Config); This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h3>ACCESS METHODS</h3>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p> <h2>SEE ALSO</h2>
<p>Autodia</p>
<p>Torque</p>
<p>Autodia::Handler</p>
