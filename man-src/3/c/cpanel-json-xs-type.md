---
title: "Cpanel::JSON::XS::Type(3)"
name: "cpanel-json-xs-type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanel-json-xs-type/"
description: "Cpanel::JSON::XS::Type – Type support for JSON encode"
---

<p>Cpanel::JSON::XS::Type – Type support for JSON encode</p> <h2>SYNOPSIS</h2>
<pre><code> use Cpanel::JSON::XS;
 use Cpanel::JSON::XS::Type;
 encode_json([10, "10", 10.25], [JSON_TYPE_INT, JSON_TYPE_INT, JSON_TYPE_STRING]);
 # '[10,10,"10.25"]'
 encode_json([10, "10", 10.25], json_type_arrayof(JSON_TYPE_INT));
 # '[10,10,10]'
 encode_json(1, JSON_TYPE_BOOL);
 # 'true'
 my $perl_struct = { key1 =&gt; 1, key2 =&gt; "2", key3 =&gt; 1 };
 my $type_spec = { key1 =&gt; JSON_TYPE_STRING, key2 =&gt; JSON_TYPE_INT, key3 =&gt; JSON_TYPE_BOOL };
 my $json_string = encode_json($perl_struct, $type_spec);
 # '{"key1":"1","key2":2,"key3":true}'
 my $perl_struct = { key1 =&gt; "value1", key2 =&gt; "value2", key3 =&gt; 0, key4 =&gt; 1, key5 =&gt; "string", key6 =&gt; "string2" };
 my $type_spec = json_type_hashof(JSON_TYPE_STRING);
 my $json_string = encode_json($perl_struct, $type_spec);
 # '{"key1":"value1","key2":"value2","key3":"0","key4":"1","key5":"string","key6":"string2"}'
 my $perl_struct = { key1 =&gt; { key2 =&gt; [ 10, "10", 10.6 ] }, key3 =&gt; "10.5" };
 my $type_spec = { key1 =&gt; json_type_anyof(JSON_TYPE_FLOAT, json_type_hashof(json_type_arrayof(JSON_TYPE_INT))), key3 =&gt; JSON_TYPE_FLOAT };
 my $json_string = encode_json($perl_struct, $type_spec);
 # '{"key1":{"key2":[10,10,10]},"key3":10.5}'
 my $value = decode_json('false', 1, my $type);
 # $value is 0 and $type is JSON_TYPE_BOOL
 my $value = decode_json('0', 1, my $type);
 # $value is 0 and $type is JSON_TYPE_INT
 my $value = decode_json('"0"', 1, my $type);
 # $value is 0 and $type is JSON_TYPE_STRING
 my $json_string = '{"key1":{"key2":[10,"10",10.6]},"key3":"10.5"}';
 my $perl_struct = decode_json($json_string, 0, my $type_spec);
 # $perl_struct is { key1 =&gt; { key2 =&gt; [ 10, 10, 10.6 ] }, key3 =&gt; 10.5 }
 # $type_spec is { key1 =&gt; { key2 =&gt; [ JSON_TYPE_INT, JSON_TYPE_STRING, JSON_TYPE_FLOAT ] }, key3 =&gt; JSON_TYPE_STRING }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides stable JSON type support for the Cpanel::JSON::XS encoder which doesn't depend on any internal perl scalar flags or characteristics. Also it provides real JSON types for Cpanel::JSON::XS decoder.</p>
<p>In most cases perl structures passed to encode_json come from other functions or from other modules and caller of Cpanel::JSON::XS module does not have control of internals or they are subject of change. So it is not easy to support enforcing types as described in the simple scalars section.</p>
<p>For services based on JSON contents it is sometimes needed to correctly process and enforce JSON types.</p>
<p>The function decode_json takes optional third scalar parameter and fills it with specification of json types.</p>
<p>The function encode_json takes a perl structure as its input and optionally also a json type specification in the second parameter.</p>
<p>If the specification is not provided (or is undef) internal perl scalar flags are used for the resulting JSON type. The internal flags can be changed by perl itself, but also by external modules. Which means that types in resulting JSON string aren't stable. Specially it does not work reliable for dual vars and scalars which were used in both numeric and string operations. See simple scalars.</p>
<p>To enforce that specification is always provided use &quot;require_types&quot;. In this case when &quot;encode&quot; is called without second argument (or is undef) then it croaks. It applies recursively for all sub-structures.</p> <h3>JSON type specification for scalars:</h3>
<dl> 
<dt>JSON_TYPE_BOOL</dt> 
<dd>It enforces JSON boolean in resulting JSON, i.e. either &quot;true&quot; or &quot;false&quot;. For determining whether the scalar passed to the encoder is true, standard perl boolean logic is used.</dd> 
<dt>JSON_TYPE_INT</dt> 
<dd>It enforces JSON number without fraction part in the resulting JSON. Equivalent of perl function int is used for conversion.</dd> 
<dt>JSON_TYPE_FLOAT</dt> 
<dd>It enforces JSON number with fraction part in the resulting JSON. Equivalent of perl operation +0 is used for conversion.</dd> 
<dt>JSON_TYPE_STRING</dt> 
<dd>It enforces JSON string type in the resulting JSON.</dd> 
<dt>JSON_TYPE_NULL</dt> 
<dd>It represents JSON &quot;null&quot; value. Makes sense only when passing perl's &quot;undef&quot; value.</dd>
</dl>
<p>For each type, there also exists a type with the suffix &quot;_OR_NULL&quot; which encodes perl's &quot;undef&quot; into JSON &quot;null&quot;. Without type with suffix &quot;_OR_NULL&quot; perl's &quot;undef&quot; is converted to specific type according to above rules.</p> <h3>JSON type specification for arrays:</h3>
<dl> 
<dt>[...]</dt> 
<dd>The array must contain the same number of elements as in the perl array passed for encoding. Each element of the array describes the JSON type which is enforced for the corresponding element of the perl array.</dd> 
<dt>json_type_arrayof</dt> 
<dd>This function takes a JSON type specification as its argument which is enforced for every element of the passed perl array.</dd>
</dl> <h3>JSON type specification for hashes:</h3>
<dl> 
<dt>{...}</dt> 
<dd>Each hash value for corresponding key describes the JSON type specification for values of passed perl hash structure. Keys in hash which are not present in passed perl hash structure are simple ignored and not used.</dd> 
<dt>json_type_hashof</dt> 
<dd>This function takes a JSON type specification as its argument which is enforced for every value of passed perl hash structure.</dd>
</dl> <h3>JSON type specification for alternatives:</h3>
<dl> 
<dt>json_type_anyof</dt> 
<dd>This function takes a list of JSON type alternative specifications (maximally one scalar, one array, and one hash) as its input and the JSON encoder chooses one that matches.</dd> 
<dt>json_type_null_or_anyof</dt> 
<dd>Like &quot;json_type_anyof&quot;, but scalar can be only perl's &quot;undef&quot;.</dd>
</dl> <h3>Recursive specifications</h3>
<dl> 
<dt>json_type_weaken</dt> 
<dd>This function can be used as an argument for &quot;json_type_arrayof&quot;, &quot;json_type_hashof&quot; or &quot;json_type_anyof&quot; functions to create weak references suitable for complicated recursive structures. It depends on the weaken function from Scalar::Util module. See following example:  <pre>  my $struct = {
      type =&gt; JSON_TYPE_STRING,
      array =&gt; json_type_arrayof(JSON_TYPE_INT),
  };
  $struct-&gt;{recursive} = json_type_anyof(
      json_type_weaken($struct),
      json_type_arrayof(JSON_TYPE_STRING),
  );
    </pre> <p>If you want to encode all perl scalars to JSON string types despite how complicated is input perl structure you can define JSON type specification for alternatives recursively. It could be defined as:</p>  <pre>  my $type = json_type_anyof();
  $type-&gt;[0] = JSON_TYPE_STRING_OR_NULL;
  $type-&gt;[1] = json_type_arrayof(json_type_weaken($type));
  $type-&gt;[2] = json_type_hashof(json_type_weaken($type));
  print encode_json([ 10, &quot;10&quot;, { key =&gt; 10 } ], $type);
  # [&quot;10&quot;,&quot;10&quot;,{&quot;key&quot;:&quot;10&quot;}]
    </pre> <p>An alternative solution for encoding all scalars to JSON strings is to use &quot;type_all_string&quot; method of Cpanel::JSON::XS itself:</p>  <pre>  my $json = Cpanel::JSON::XS-&gt;new-&gt;type_all_string;
  print $json-&gt;encode([ 10, &quot;10&quot;, { key =&gt; 10 } ]);
  # [&quot;10&quot;,&quot;10&quot;,{&quot;key&quot;:&quot;10&quot;}]
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Pali &lt;pali@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2017, GoodData Corporation. All rights reserved.</p>
<p>This module is available under the same licences as perl, the Artistic license and the GPL.</p>
