---
title: "Tangram::Type::Scalar(3)"
name: "tangram-type-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-scalar/"
description: "Tangram::Type::Scalar – map scalar fields"
---

<p>Tangram::Type::Scalar – map scalar fields</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
         string =&gt; [ qw( name firstName gender ) ],
         int =&gt; [ qw( age ) ],
         real =&gt; [ qw( height weight ) ],
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
         string =&gt;
         {
            name    =&gt; { sql =&gt; 'VARCHAR(100)' },
            1stname =&gt; {
               col =&gt; 'firstName',
               sql =&gt; 'VARCHAR(100) NULL' },
            gender    =&gt; undef()
         },</code></pre><h2>DESCRIPTION</h2>
<p>Classes Tangram::Type::String, ::Int and ::Real and ::Ref are responsible for mapping the various subtypes of scalars. The first three mappings are documented here since they differ very little. See Tangram::Type::Ref::FromMany for information on mapping references.</p>
<p>Tangram::Type::String uses DBI's <b>quote()</b> method to quote strings if that method is available, thus making it possible to store binary objects or multiline text in databases that support it (thanks to Marian Kelc &lt;marian.kelc@ruhr-uni-bochum.de&gt; for suggesting this improvement).</p>
<p>The three predefined typetags &quot;string&quot;, &quot;int&quot; and &quot;real&quot; are for the corresponding Perl scalar subtypes.</p>
<p>Each scalar field is stored in a single column of the table associated to the class.</p>
<p>The persistent fields may be specified either as a hash or as an array of field names.</p>
<p>In the hash form, each entry consists in a field name and an associated option hash. The option hash may contain the following fields:</p>
<ul> <li>col</li> <li>sql</li> <li>automatic</li>
</ul>
<p>&quot;col&quot; sets the name of the column used to store the field's value. This field is optional, it defaults to the persistent field name. Override if the field name is not an acceptable SQL column name.</p>
<p>&quot;sql&quot; sets the SQL type of the column. Used by <b>Schema::deploy()</b> when initializing a database. Defaults to 'VARCHAR(255) NULL' for strings, 'INT NULL' for ints and 'REAL NULL' for reals.</p>
<p>&quot;automatic&quot;, if set to true, tells Tangram not to save the field to storage. This is useful for auto-increment or timestamp columns.</p>
<p>The persistent fields may also be specified as an array of strings, in which case the defaults are used.</p>
