---
title: "SQL::Translator::Producer::YAML(3)"
name: "sql-translator-producer-yaml"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-yaml/"
description: "SQL::Translator::Producer::YAML – A YAML producer for SQL::Translator"
---

<p>SQL::Translator::Producer::YAML – A YAML producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator = SQL::Translator-&gt;new(producer =&gt; 'YAML');</code></pre><h2>DESCRIPTION</h2>
<p>This module uses YAML to serialize a schema to a string so that it can be saved to disk. Serializing a schema and then calling producers on the stored can realize significant performance gains when parsing takes a long time.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, YAML, http://www.yaml.org/.</p> <h2>AUTHORS</h2>
<p>darren chamberlain &lt;darren@cpan.org&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
