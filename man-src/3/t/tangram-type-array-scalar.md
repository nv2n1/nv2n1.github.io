---
title: "Tangram::Type::Array::Scalar(3)"
name: "tangram-type-array-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-array-scalar/"
description: "Tangram::Type::Array::Scalar – map Perl array of strings or numbers"
---

<p>Tangram::Type::Array::Scalar – map Perl array of strings or numbers</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram::Core;
   use Tangram::Type::Array::Scalar; # always
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
      flat_array =&gt;
      {
         interests =&gt;
         {
            table =&gt; 'NP_int',
            sql =&gt; 'VARCHAR(50)',
         },
         lucky_numbers =&gt; 'int', # use defaults
      }</code></pre><h2>DESCRIPTION</h2>
<p>Maps references to a Perl array. The persistent fields are grouped in a hash under the &quot;array&quot; key in the field hash.</p>
<p>The array may contain only 'simple' scalars like integers, strings or real numbers. It may not contain references. For arrays of objects, see Tangram::Type::Array::FromMany and Tangram::Type::Array::FromOne.</p>
<p>Tangram uses a table to save the state of the collection. The table has three columns, which contain</p>
<ul> <li>the id of the container object</li> <li>the position of the element in the array</li> <li>the value of the element</li>
</ul>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>type</li> <li>table</li> <li>sql</li>
</ul>
<p>Optional field &quot;type&quot; specifies the type of the elements. If the type is &quot;string&quot;Tangram quotes the values as they are passed to the database. Not specifying a &quot;type&quot; is exactly equivalent to specifying &quot;string&quot;.</p>
<p>Optional field &quot;table&quot; sets the name of the table that contains the elements. This defaults to 'C_F', where C is the class of the containing object and F is the field name.</p>
<p>Optional field &quot;sql&quot; specifies the type that <b>deploy()</b> (see Tangram::Deploy) should use for the column containing the elements. If this field is not present, the SQL type is derived from the &quot;type&quot; field: if &quot;type&quot; is &quot;string&quot; (or is absent) VARCHAR(255) is used; otherwise, the &quot;type&quot; field is interpreted as a SQL type.</p>
<p>If the descriptor is a string, it is interpreted as the value of the &quot;type&quot; field and all the other fields take the default value.</p>
