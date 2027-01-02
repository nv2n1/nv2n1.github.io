---
title: "Tangram::Type::Dump::Perl(3)"
name: "tangram-type-dump-perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-dump-perl/"
description: "Tangram::Type::Dump::Perl – map any Perl object as scalar dump"
---

<p>Tangram::Type::Dump::Perl – map any Perl object as scalar dump</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram::Core;
   use Tangram::Type::Dump::Perl; # always
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
      perl_dump =&gt;
      {
         diary =&gt; # diary is a perl hash 
         {
            col =&gt; 'diarydata',
            sql =&gt; 'TEXT',
            indent =&gt; 0,
            terse =&gt; 1,
            purity =&gt; 0
         },
         lucky_numbers =&gt; 'int', # use defaults
      }</code></pre><h2>DESCRIPTION</h2>
<p>Maps arbitrary Perl data structures by serializing to a string representation. The persistent fields are grouped in a hash under the &quot;perl_dump&quot; key in the field hash.</p>
<p>Serialization is done by Data::Dumper, which traverses the Perl data structure and creates a string representation of it. The resulting string will be mapped to the DBMS as a scalar value. During restore, the scalar value will be eval'd to reconstruct the original data structure.</p>
<p>As of Tangram 2.07.1, persistent references are safely handled via the Tangram::Type::Dump utility class.</p>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>col</li> <li>sql</li> <li>indent</li> <li>terse</li> <li>purity</li>
</ul>
<p>The optional fields &quot;col&quot; and &quot;sql&quot; specify the column name and the column type for the scalar value in the database. If not present, &quot;col&quot; defaults to the field name and &quot;sql&quot; defaults to VARCHAR(255). Values will be always quoted as they are passed to the database.</p>
<p>The remaining optional fields control the serialization process. They will be passed down to Data::Dumper as values to the corresponding Data::Dumper options. The default settings are: no indentation (&quot;indent=0&quot;), compact format (&quot;terse=1&quot;), and quick dump (&quot;purity=0&quot;).</p> <h2>AUTHOR</h2>
<p>This mapping was contributed by Gabor Herr &lt;herr@iti.informatik.tu-darmstadt.de&gt;</p>
