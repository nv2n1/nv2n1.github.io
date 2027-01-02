---
title: "SQL::Translator::Producer::DiaUml(3)"
name: "sql-translator-producer-diauml"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-diauml/"
description: "SQL::Translator::Producer::DiaUml – Produces dia UML diagrams from schema."
---

<p>SQL::Translator::Producer::DiaUml – <br/> Produces dia UML diagrams from schema.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator     = SQL::Translator-&gt;new(
      from           =&gt; 'MySQL',
      filename       =&gt; 'foo_schema.sql',
      to             =&gt; 'DiaUml',
  );
  print $translator-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>Currently you will get one class (with the a table stereotype) generated per table in the schema. The fields are added as attributes of the classes and their datatypes set. It doesn't currently set any of the relationships. It doesn't do any layout, all the classes are in one big stack. However it is still useful as you can use the layout tools in Dia to automatically arrange them horizontally or vertically.</p> <h3>Producer Args</h3> <h2>AUTHOR</h2>
<p>Mark Addison &lt;grommit@users.sourceforge.net&gt;.</p> <h2>TODO</h2>
<p>* Add the foreign keys from the schema as UML relations.</p>
<p>* Layout the classes.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator.</p>
