---
title: "Tangram::Type::Hash::Scalar(3)"
name: "tangram-type-hash-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-hash-scalar/"
description: "Tangram::Type::Hash::Scalar – map Perl hash of scalar keys and values"
---

<p>Tangram::Type::Hash::Scalar – map Perl hash of scalar keys and values</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram::Core;
   use Tangram::Type::Hash::Scalar; # always
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
      flat_hash =&gt;
      {
         opinions =&gt;
         {
            table =&gt; 'NP_ops',
            key_sql =&gt; 'VARCHAR(10)',
            type =&gt; 'int',
            sql =&gt; 'NUMERIC(1)',
         },
         lucky_numbers =&gt; 'int', # use defaults
      }</code></pre><h2>DESCRIPTION</h2>
<p>Maps references to a Perl hash. The persistent fields are grouped in a hash under the &quot;flat_hash&quot; key in the field hash.</p>
<p>The hash may contain as keys and values only 'simple' scalars like integers, strings or real numbers. It may not contain references. For hashs of objects, see Tangram::Type::Hash::FromMany and Tangram::Type::Hash::FromOne.</p>
<p>Tangram uses a table to save the state of the collection. The table has three columns, which contain</p>
<ul> <li>the id of the container object</li> <li>the key of the element in the hash</li> <li>the value of the element</li>
</ul>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>key_type</li> <li>key_sql</li> <li>type</li> <li>sql</li> <li>table</li>
</ul>
<p>The optional fields &quot;key_type&quot; and &quot;type&quot; specify the key and value types of the hash. If the type is &quot;string&quot; Tangram quotes the values as they are passed to the database. Not specifying a &quot;type&quot; is exactly equivalent to specifying &quot;string&quot;.</p>
<p>Optional field &quot;table&quot; sets the name of the table that contains the elements. This defaults to 'C_F', where C is the class of the containing object and F is the field name.</p>
<p>The optional fields &quot;key_sql&quot; and &quot;sql&quot; specify the type that <b>deploy()</b> (see Tangram::Deploy) should use for the column containing the key and value of the hash. If this field is not present, the SQL type is derived from the &quot;type&quot; field: if &quot;type&quot; is &quot;string&quot; (or is absent) VARCHAR(255) is used; otherwise, the &quot;type&quot; field is interpreted as a SQL type.</p>
<p>If the descriptor is a string, it is interpreted as the value of the &quot;type&quot; field and all the other fields take the default value.</p> <h2>AUTHOR</h2>
<p>This mapping was contributed by Gabor Herr &lt;herr@iti.informatik.tu-darmstadt.de&gt;</p>
