---
title: "JSON::Validator::Joi(3)"
name: "json-validator-joi"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-joi/"
description: "JSON::Validator::Joi – Joi validation sugar for JSON::Validator"
---

<p>JSON::Validator::Joi – Joi validation sugar for JSON::Validator</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator::Joi "joi";
  my @errors = joi-&gt;object-&gt;props(
    age   =&gt; joi-&gt;integer-&gt;min(0)-&gt;max(200),
    email =&gt; joi-&gt;regex(".@.")-&gt;required,
    name  =&gt; joi-&gt;string-&gt;min(1),
  )-&gt;validate({
    name  =&gt; "Jan Henning",
    age   =&gt; 34,
    email =&gt; "jhthorsen@cpan.org",
  });
  die "@errors" if @errors;</code></pre><h3>EXPORTED FUNCTIONS</h3><h3>joi</h3><pre><code>  $joi = joi(%attrs);</code></pre><p>Same as:</p><pre><code>  JSON::Validator::Joi-&gt;new(%attrs);</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::Joi is an elegant DSL schema-builder. The main purpose is to build a JSON Schema &lt;https://json-schema.org/&gt; for JSON::Validator, but it can also validate data directly with sane defaults.</p> <h2>ATTRIBUTES</h2> <h3>enum</h3>
<pre>  my $joi       = $joi-&gt;enum([&quot;foo&quot;, &quot;bar&quot;]);
  my $array_ref = $joi-&gt;enum;
</pre>
<p>Defines a list of enum values for &quot;integer&quot;, &quot;number&quot; and &quot;string&quot;.</p> <h3>format</h3>
<pre>  my $joi = $joi-&gt;format(&quot;email&quot;);
  my $str = $joi-&gt;format;
</pre>
<p>Used to set the format of the &quot;string&quot;. See also &quot;iso_date&quot;, &quot;email&quot; and &quot;uri&quot;.</p> <h3>max</h3>
<pre>  my $joi = $joi-&gt;max(10);
  my $int = $joi-&gt;max;
</pre>
<ul> <li>array <p>Defines the max number of items in the array.</p> </li> <li>integer, number <p>Defined the max value.</p> </li> <li>object <p>Defines the max number of items in the object.</p> </li> <li>string <p>Defines how long the string can be.</p> </li>
</ul> <h3>min</h3>
<pre>  my $joi = $joi-&gt;min(10);
  my $int = $joi-&gt;min;
</pre>
<ul> <li>array <p>Defines the minimum number of items in the array.</p> </li> <li>integer, number <p>Defined the minimum value.</p> </li> <li>object <p>Defines the minimum number of items in the object.</p> </li> <li>string <p>Defines how short the string can be.</p> </li>
</ul> <h3>multiple_of</h3>
<pre>  my $joi = $joi-&gt;multiple_of(3);
  my $int = $joi-&gt;multiple_of;
</pre>
<p>Used by &quot;integer&quot; and &quot;number&quot; to define what the number must be a multiple of.</p> <h3>regex</h3>
<pre>  my $joi = $joi-&gt;regex(&quot;^\w+$&quot;);
  my $str = $joi-&gt;regex;
</pre>
<p>Defines a pattern that &quot;string&quot; will be validated against.</p> <h3>type</h3>
<pre>  my $joi = $joi-&gt;type(&quot;string&quot;);
  my $joi = $joi-&gt;type([qw(null integer)]);
  my $any = $joi-&gt;type;
</pre>
<p>Sets the required type. This attribute is set by the convenience methods &quot;array&quot;, &quot;integer&quot;, &quot;object&quot; and &quot;string&quot;, but can be set manually if you need to check against a list of type.</p> <h3>validator</h3>
<pre>  my $joi = $joi-&gt;validator(JSON::Validator::Schema::Draft7-&gt;new);
  my $jv  = $joi-&gt;validator;
</pre>
<p>Defaults to a JSON::Validator object. This object is used by &quot;validate&quot;.</p>
<p>Note: This might change to JSON::Validator::Schema::Draft7 or a later schema in the future.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Alias for &quot;compile&quot;.</p> <h3>alphanum</h3>
<pre>  my $joi = $joi-&gt;alphanum;
</pre>
<p>Sets &quot;regex&quot; to &quot;^\w*$&quot;.</p> <h3>array</h3>
<pre>  my $joi = $joi-&gt;array;
</pre>
<p>Sets &quot;type&quot; to &quot;array&quot;.</p> <h3>boolean</h3>
<pre>  my $joi = $joi-&gt;boolean;
</pre>
<p>Sets &quot;type&quot; to &quot;boolean&quot;.</p> <h3>compile</h3>
<pre>  my $hash_ref = $joi-&gt;compile;
</pre>
<p>Will convert this object into a JSON-Schema data structure that &quot;schema&quot; in JSON::Validator understands.</p> <h3>date_time</h3>
<pre>  my $joi = $joi-&gt;date_time;
</pre>
<p>Sets &quot;format&quot; to date-time.</p> <h3>email</h3>
<pre>  my $joi = $joi-&gt;email;
</pre>
<p>Sets &quot;format&quot; to email.</p> <h3>extend</h3>
<pre>  my $new_joi = $joi-&gt;extend($other_joi_object);
</pre>
<p>Will extend $joi with the definitions in $other_joi_object and return a new object.</p> <h3>iso_date</h3>
<p>Alias for &quot;date_time&quot;.</p> <h3>integer</h3>
<pre>  my $joi = $joi-&gt;integer;
</pre>
<p>Sets &quot;type&quot; to &quot;integer&quot;.</p> <h3>items</h3>
<pre>  my $joi = $joi-&gt;items($joi);
  my $joi = $joi-&gt;items([$joi, ...]);
</pre>
<p>Defines a list of items for the &quot;array&quot; type.</p> <h3>length</h3>
<pre>  my $joi = $joi-&gt;length(10);
</pre>
<p>Sets both &quot;min&quot; and &quot;max&quot; to the number provided.</p> <h3>lowercase</h3>
<pre>  my $joi = $joi-&gt;lowercase;
</pre>
<p>Will set &quot;regex&quot; to only match lower case strings.</p> <h3>negative</h3>
<pre>  my $joi = $joi-&gt;negative;
</pre>
<p>Sets &quot;max&quot; to 0.</p> <h3>number</h3>
<pre>  my $joi = $joi-&gt;number;
</pre>
<p>Sets &quot;type&quot; to &quot;number&quot;.</p> <h3>object</h3>
<pre>  my $joi = $joi-&gt;object;
</pre>
<p>Sets &quot;type&quot; to &quot;object&quot;.</p> <h3>pattern</h3>
<p>Alias for &quot;regex&quot;.</p> <h3>positive</h3>
<pre>  my $joi = $joi-&gt;positive;
</pre>
<p>Sets &quot;min&quot; to 0.</p> <h3>props</h3>
<pre>  my $joi = $joi-&gt;props(name =&gt; JSON::Validator::Joi-&gt;new-&gt;string, ...);
</pre>
<p>Used to define properties for an &quot;object&quot; type. Each key is the name of the parameter and the values must be a JSON::Validator::Joi object.</p> <h3>required</h3>
<pre>  my $joi = $joi-&gt;required;
</pre>
<p>Marks the current property as required.</p> <h3>strict</h3>
<pre>  my $joi = $joi-&gt;strict;
</pre>
<p>Sets &quot;array&quot; and &quot;object&quot; to not allow any more items/keys than what is defined.</p> <h3>string</h3>
<pre>  my $joi = $joi-&gt;string;
</pre>
<p>Sets &quot;type&quot; to &quot;string&quot;.</p> <h3>token</h3>
<pre>  my $joi = $joi-&gt;token;
</pre>
<p>Sets &quot;regex&quot; to &quot;^[a-zA-Z0-9_]+$&quot;.</p> <h3>validate</h3>
<pre>  my @errors = $joi-&gt;validate($data);
</pre>
<p>Used to validate $data using &quot;validate&quot; in JSON::Validator. Returns a list of JSON::Validator::Error objects on invalid input.</p> <h3>unique</h3>
<pre>  my $joi = $joi-&gt;unique;
</pre>
<p>Used to force the &quot;array&quot; to only contain unique items.</p> <h3>uppercase</h3>
<pre>  my $joi = $joi-&gt;uppercase;
</pre>
<p>Will set &quot;regex&quot; to only match upper case strings.</p> <h3>uri</h3>
<pre>  my $joi = $joi-&gt;uri;
</pre>
<p>Sets &quot;format&quot; to uri.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator</p>
<p>&lt;https://github.com/hapijs/joi&gt;.</p>
