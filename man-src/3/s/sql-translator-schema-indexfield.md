---
title: "SQL::Translator::Schema::IndexField(3)"
name: "sql-translator-schema-indexfield"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-indexfield/"
description: "SQL::Translator::Schema::IndexField – SQL::Translator index field object"
---

<p>SQL::Translator::Schema::IndexField – SQL::Translator index field object</p> <h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::IndexField&quot; is the index field object.</p>
<p>Different databases allow for different options on index fields. Those are supported through here</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $schema = SQL::Translator::Schema::IndexField-&gt;new;
</pre> <h3>name</h3>
<p>The name of the index. The object stringifies to this. In addition, you can simply pass a string to the constructor to only set this attribute.</p> <h3>extra</h3>
<p>All options for the field are stored under the extra hash. The constructor will collect them for you if passed in straight. In addition, an accessor is provided for all supported options</p>
<p>Currently supported options:</p>
<dl> 
<dt>prefix_length</dt> 
<dd>Supported by MySQL. Indicates that only N characters of the column are indexed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Veesh Goldman &lt;veesh@cpan.org&gt;.</p>
