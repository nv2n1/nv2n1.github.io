---
title: "Tangram::Expr(3)"
name: "tangram-expr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-expr/"
description: "Tangram::Expr – represent expressions on database server side"
---

<p>Tangram::Expr – represent expressions on database server side</p> <h2>SYNOPSIS</h2>
<pre><code>   my ($r1, $r2) = $storage-&gt;remote(qw( ... ));
   $r1-&gt;{field} operator $value
   $r1-&gt;{field} operator $r2-&gt;{field2}
   $r1-&gt;{collection}-&gt;includes( $obj )
   $r1-&gt;{collection}-&gt;exists( $obj, $filter )
   $r1-&gt;{collection}-&gt;includes_or( $obj1, $obj2, ... )</code></pre><h2>DESCRIPTION</h2>
<p>Tangram::Expr objects represent expressions that will be evaluated on the database server side.</p>
<p>Expression objects fall into one of the following categories: numeric, string, reference or collection.</p>
<p>Many of the methods in Expr are needed only by people extending Tangram. See also Tangram::Relational, and the source the Tangram::mysql and Tangram::Sybase for examples on how these functions are intercepted to allow RDBMS-specific expressions.</p> <h2>NUMERIC EXPRESSIONS</h2>
<p>Numeric expression objects can be compared using the operators ==, !=, &lt;, &gt;, &lt;= and &gt;=. The other operand must be either another numeric expression object, or a normal Perl numeric value. The result of the comparison is a Filter.</p> <h2>STRING EXPRESSIONS</h2>
<p>String expression objects can be compared using the operators eq, ne, lt, gt, le, and ge. The other operand must be either a string expression object or any Perl scalar value. Tangram will automatically quote the operand as required by the SQL syntax. The result of the comparison is a Tangram::Expr::Filter.</p>
<p>String expression objects also support the method like($str), where $str is a string that may contain SQL wildcards. The result is a Tangram::Expr::Filter that translates to a SQL &quot;LIKE $str&quot; predicate.</p> <h2>REFERENCE EXPRESSIONS</h2>
<p>Reference expression objects can be compared for equality using operators == and !=. The other operand must be another reference expression, a persistent object or <b>undef()</b>. The result of the comparison is a Filter.</p> <h2>COLLECTION EXPRESSIONS</h2>
<p>Collection expression objects represents a collection inside an object. It supports the <b>includes()</b> and <b>exists()</b> methods, which returns a Tangram::Expr::Filter stating that the collection must contain the operand. <b>exists()</b> uses a subselect.</p>
<p>It also supports the <b>includes_or()</b> methods, which accepts a list and is performs a logical OR - using the IN (x,y,z) SQL construct.</p>
<p>The operand may be a Tangram::Remote, a persistent object, or an object ID.</p>
<p>operator &lt; is provided as a synonym for <b>includes()</b>.</p>
<p>The <b>includes()</b> method can be used for all collection types (Set, Array, Hash, and the Intr* versions).</p> <h2>PREDICATES</h2>
<p>Predicate objects represent logical expressions, or conditions. Predicates support logical operators &amp;, | and !. Note that a <i>single</i> ampersand or vertical bar must be used (this is a Perl limitation). The result is another predicate.</p> <h2>CLASS METHODS</h2> <h3>new($type, $expr, @remotes)</h3>
<p>Returns a new instance.</p>
<p>$type is a Type object corresponding to this expression (see Tangram::Type).</p>
<p>$expr is a SQL expression. It will eventually become part of a WHERE-CLAUSE.</p>
<p>@remotes contains the Remote objects (see Tangram::Remote) that participate in the expression. Tangram uses this list to insert the corresponding tables in the FROM clause and conditions in the WHERE-CLAUSE.</p> <h2>INSTANCE METHODS</h2> <h3><b>expr()</b></h3>
<p>Returns the SQL equivalent for this expression.</p> <h3><b>type()</b></h3>
<p>Returns the Type (see Tangram::Type) corresponding to this expression.</p> <h3><b>objects()</b></h3>
<p>Returns the list of the objects that participate in this expression.</p> <h3><b>storage()</b></h3>
<p>Returns the Storage associated with this expression.</p> <h2>EXAMPLES</h2>
<p>$person is called 'Homer'</p>

<pre>      $person-&gt;{name} eq 'Homer'
</pre>
<p>$person's name ends with 'mer'</p>

<pre>      $person-&gt;{name}-&gt;like('%mer');
</pre>
<p>$person is older than 35</p>

<pre>      $person-&gt;{age} &gt; 35
</pre>
<p>$person is married to $homer</p>

<pre>      $person-&gt;{partner} == $homer
</pre>
<p>$person is not $homer</p>

<pre>      $person != $homer
</pre>
<p>$person is not $homer and is older than 65</p>

<pre>      $person != $homer &amp; $person-&gt;{age} &gt; 65
</pre>
<p>$person is $bart's parent</p>

<pre>      $person-&gt;{children}-&gt;includes( $bart )
      $person-&gt;{children} &lt; $bart
</pre>
<p>$person is not $bart's parent</p>

<pre>      !$person-&gt;{children}-&gt;includes( $bart )
      !($person-&gt;{children} &lt; $bart)
</pre>
<p>$person is one of the local list of people, @person</p>

<pre>      $person-&gt;in(@person)
</pre> <h2>SEE ALSO</h2>
<p>Tangram::Remote, Tangram::Expr, Tangram::Storage</p>
