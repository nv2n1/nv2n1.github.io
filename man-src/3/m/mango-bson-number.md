---
title: "Mango::BSON::Number(3)"
name: "mango-bson-number"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-number/"
description: "Mango::BSON::Number – Numerical types"
---

<p>Mango::BSON::Number – Numerical types</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON;
  use Mango::BSON::Number;
  my $number = Mango::BSON::Number-&gt;new(666, Mango::BSON::INT64);
  say $number;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::Number is a container for numerical values with a strict type.</p> <h2>METHODS</h2>
<p>Mango::BSON::Number inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>new</h3>
<pre>  my $number = Mango::BSON::Number-&gt;new(3.14, Mango::BSON::DOUBLE);
</pre>
<p>Construct a new Mango::BSON::Number object. Croak if the value is incompatible with the given type. The 3 supported types are &quot;DOUBLE&quot;, &quot;INT32&quot; and &quot;INT64&quot;.</p> <h3>TO_JSON</h3>
<pre>  my $num = $obj-&gt;TO_JSON;
</pre>
<p>Return the numerical value.</p> <h3>to_string</h3>
<pre>  my $str = $num-&gt;to_string;
</pre>
<p>Return the value as a string.</p> <h3>isa_number</h3>
<pre>  my $flags = Mango::BSON::Number::isa_number(25);
</pre>
<p>Determine if the given variable is a number by looking at the internal flags of the perl scalar object.</p>
<p>Return &quot;undef&quot; if the value is not a number, or a non-null value otherwise. This value contains flags which can be used for finer analysis of the scalar.</p> <h3>guess_type</h3>
<pre>  my $mongo_type = Mango::BSON::Number::guess_type(25);
</pre>
<p>Chose which BSON type to use to encode the given numeric value. Possible types are: &quot;Mango::BSON::DOUBLE&quot;, &quot;Mango::BSON::INT32&quot; or &quot;Mango::BSON::INT64&quot;.</p>
<p>Return &quot;undef&quot; if the given value is not a number.</p> <h2>OPERATORS</h2>
<p>Mango::BSON::Time overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$num;
</pre> <h3>stringify</h3>
<pre>  my $str = &quot;$num&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
