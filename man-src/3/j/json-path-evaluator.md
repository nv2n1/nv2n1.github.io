---
title: "JSON::Path::Evaluator(3)"
name: "json-path-evaluator"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-path-evaluator/"
description: "JSON::Path::Evaluator – A module that recursively evaluates JSONPath expressions with native support for Javascript-style filters"
---

<p>JSON::Path::Evaluator – A module that recursively evaluates JSONPath expressions with native support for Javascript-style filters</p> <h2>VERSION</h2>
<p>version 1.0.6</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::MaybeXS qw/decode_json/; # Or whatever JSON thing you like. I won't judge.
    use JSON::Path::Evaluator qw/evaluate_jsonpath/;
    my $obj = decode_json(q(
        { "store": {
            "book": [
              { "category": "reference",
                "author": "Nigel Rees",
                "title": "Sayings of the Century",
                "price": 8.95
              },
              { "category": "fiction",
                "author": "Evelyn Waugh",
                "title": "Sword of Honour",
                "price": 12.99
              },
              { "category": "fiction",
                "author": "Herman Melville",
                "title": "Moby Dick",
                "isbn": "0-553-21311-3",
                "price": 8.99
              },
              { "category": "fiction",
                "author": "J. R. R. Tolkien",
                "title": "The Lord of the Rings",
                "isbn": "0-395-19395-8",
                "price": 22.99
              }
            ],
            "bicycle": {
              "color": "red",
              "price": 19.95
            }
          }
        }
    ));
    my @fiction = evaluate_jsonpath( $obj, q{$..book[?(@.category == "fiction")]});
    # @fiction = (
    #     {   category =&gt; "fiction",
    #         author   =&gt; "Evelyn Waugh",
    #         title    =&gt; "Sword of Honour",
    #         price    =&gt; 12.99
    #     },
    #     {   category =&gt; "fiction",
    #         author   =&gt; "Herman Melville",
    #         title    =&gt; "Moby Dick",
    #         isbn     =&gt; "0-553-21311-3",
    #         price    =&gt; 8.99
    #     },
    #     {   category =&gt; "fiction",
    #         author   =&gt; "J. R. R. Tolkien",
    #         title    =&gt; "The Lord of the Rings",
    #         isbn     =&gt; "0-395-19395-8",
    #         price    =&gt; 22.99
    #     }
    # );</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Constructor for the object-oriented interface to this module. Arguments may be specified in a hash or a hashref.</p>
<p>Args:</p>
<dl> 
<dt>root</dt> 
<dd>Required. JSONPath expressions will be evaluated with respect to this. Must be a hashref or an arrayref.</dd> 
<dt>expression</dt> 
<dd>JSONPath expression to evaluate</dd> 
<dt>want_ref</dt> 
<dd>Set this to true if you want a reference to the thing the JSONPath expression matches, rather than the value of said thing. Useful if you want to use this to modify hashrefs / arrayrefs in place.</dd> 
<dt>script_engine</dt> 
<dd>Defaults to &quot;PseudoJS&quot;, which is my clever name for a subset of Javascript-<b>like</b> operators for Boolean expressions. See &quot;Filtering with PseudoJS&quot;. You may also specify &quot;perl&quot; here, in which case the filter will be treated as Perl code. See &quot;Filtering with Perl&quot;.</dd>
</dl> <h3>evaluate_jsonpath</h3>
<p>Evaluate a JSONPath expression on the given object. CLASS METHOD.</p>
<p>Args:</p>
<dl> 
<dt>$json_object</dt> 
<dd>JSON object for which the expression will be evaluated. If this is a scalar, it will be treated as a JSON string and parsed into the appropriate Perl data structure first.</dd> 
<dt>$expression</dt> 
<dd>JSONPath expression to evaluate on the object.</dd> 
<dt>%args</dt> 
<dd>Misc. arguments to this method. Currently the only supported argument is 'want_ref' - set this to true in order to return a reference to the matched portion of the object, rather than the value of that matched portion.</dd>
</dl> <h3>evaluate</h3>
<p>Evaluate a JSONPath expression on the object passed to the constructor. OBJECT METHOD.</p>
<p>Args:</p>
<dl> 
<dt>$expression</dt> 
<dd>JSONPath expression to evaluate on the object.</dd> 
<dt>%args</dt> 
<dd>Misc. arguments to this method. <p>Supported keys:</p> </dd>
</dl> <dl> 
<dt>want_ref</dt> 
<dd>Set this to true in order to return a reference to the matched portion of the object, rather than the value of the matched portion.</dd> 
<dt>want_path</dt> 
<dd>Set this to true in order to return the canonical path(s) to the elements matching the expression.</dd>
</dl>  <h2>JSONPath</h2>
<p>This code implements the JSONPath specification at JSONPath specification &lt;http://goessner.net/articles/JsonPath/&gt;.</p>
<p>JSONPath is a tool, similar to XPath for XML, that allows one to construct queries to pick out parts of a JSON structure.</p> <h3>JSONPath Expressions</h3>
<p>From the spec: &quot;JSONPath expressions always refer to a JSON structure in the same way as XPath expression are used in combination with an XML document. Since a JSON structure is usually anonymous and doesn't necessarily have a &quot;root member object&quot; JSONPath assumes the abstract name $ assigned to the outer level object.&quot;</p>
<p>Note that in JSONPath square brackets operate on the object or array addressed by the previous path fragment. Indices always start by 0.</p> <h3>Operators</h3>
<dl> 
<dt>$</dt> 
<dd>the root object/element</dd> 
<dt>@</dt> 
<dd>the current object/element</dd> 
<dt>. or []</dt> 
<dd>child operator</dd> 
<dt>..</dt> 
<dd>recursive descent. JSONPath borrows this syntax from E4X.</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>wildcard. All objects/elements regardless their names.</dd>
</dl>
<dl> 
<dt>[]</dt> 
<dd>subscript operator. XPath uses it to iterate over element collections and for predicates. In Javascript and JSON it is the native array operator.</dd> 
<dt>[,]</dt> 
<dd>Union operator in XPath results in a combination of node sets. JSONPath allows alternate names or array indices as a set.</dd> 
<dt>[start:end:step]</dt> 
<dd>array slice operator borrowed from ES4.</dd> 
<dt>?()</dt> 
<dd>applies a filter (script) expression. See Filtering.</dd> 
<dt>()</dt> 
<dd>script expression, using the underlying script engine. Handled the same as &quot;?()&quot;.</dd>
</dl> <h3>Filtering</h3>
<p>Filters are the most powerful feature of JSONPath. They allow the caller to retrieve data conditionally, similar to Perl's &quot;grep&quot; operator.</p>
<p>Filters are specified using the '?(' token, terminated by ')'. Anything in between these two tokens is treated as a filter expression. Filter expressions must return a boolean value.</p>
<p><i>Filtering with PseudoJS</i></p>
<p>By default, this module uses a limited subset of Javascript expressions to evaluate filters. Using this script engine, specify the filter in the form &quot;&lt;LHS&gt; &lt;operator&gt; &lt;RHS&gt;&quot;, or &quot;&lt;LHS&gt;&quot;. This latter case will be evaluated as &quot;&lt;LHS&gt; is true&quot;.</p>
<p>&lt;LHS&gt; must be a valid JSONPath expression. &lt;RHS&gt; must be a scalar value; comparison of two JSONPath expressions is not supported at this time.</p>
<p>Example:</p>
<p>Using the JSON in SYNOPSIS above and the JSONPath expression &quot;$..book[?(@.category == &quot;fiction&quot;)]&quot;, the filter expression &quot;@.category == &quot;fiction&quot;&quot; will match all values having a value of &quot;fiction&quot; for the key &quot;category&quot;.</p>
<p>Regular expressions are supported using the &quot;=~&quot; operator, for example: &quot;$..book[?(@.category =~ /Fiction/i)]&quot;. This is an extension of the Goessner specification &lt;http://goessner.net/articles/JsonPath/&gt; introduced by Jayway JsonPath &lt;https://github.com/json-path/JsonPath&gt;. Other Jayway operators are not currently supported.</p> <h3>Filtering with Perl</h3>
<p>When the script engine is set to &quot;perl&quot;, filter Using the JSON in SYNOPSIS above and the JSONPath expression &quot;$..book[?(@.category == &quot;fiction&quot;)]&quot;,</p>
<p>This is understandably dangerous. Although steps have been taken (Perl expressions are evaluated using Safe and a limited set of permitted opcodes) to reduce the risk, callers should be aware of the risk when using filters.</p>
<p>When filtering in Perl, there are some differences between the JSONPath spec and this implementation.</p>
<ul> <li>JSONPath uses the token '$' to refer to the root node. As this is not valid Perl, this should be replaced with '$root' in a filter expression.</li> <li>JSONPath uses the token '@' to refer to the current node. This is also not valid Perl. Use '$_' instead.</li>
</ul> <h2>AUTHOR</h2>
<p>Aurelia Peters &lt;popefelix@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Aurelia Peters.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
