---
title: "SQL::Translator::Parser(3)"
name: "sql-translator-parser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser/"
description: "SQL::Translator::Parser – describes how to write a parser"
---

<p>SQL::Translator::Parser – describes how to write a parser</p> <h2>DESCRIPTION</h2>
<p>Parser modules that get invoked by SQL::Translator need to implement a single function: <b>parse</b>. This function will be called by the SQL::Translator instance as $class::parse($tr, $data_as_string), where $tr is a SQL::Translator instance. Other than that, the classes are free to define any helper functions, or use any design pattern internally that make the most sense.</p>
<p>When the parser has determined what exists, it will communicate the structure to the producer through the SQL::Translator::Schema object. This object can be retrieved from the translator (the first argument pass to <b>parse</b>) by calling the <b>schema</b> method:</p>

<pre>  my $schema = $tr-&gt;schema;
</pre>
<p>The Schema object has methods for adding tables, fields, indices, etc. For more information, consult the docs for SQL::Translator::Schema and its related modules. For examples of how this works, examine the source code for existing SQL::Translator::Parser::* modules.</p> <h2>AUTHORS</h2>
<p>Ken Youens-Clark, &lt;kclark@cpan.org&lt;gt&gt;, darren chamberlain &lt;darren@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), SQL::Translator, SQL::Translator::Schema.</p>
