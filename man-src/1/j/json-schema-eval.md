---
title: "json-schema-eval(1)"
name: "json-schema-eval"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json-schema-eval/"
description: "json-schema-eval – A command-line interface to JSON::Schema::Modern::evaluate()"
---

<p>json-schema-eval – A command-line interface to JSON::Schema::Modern::evaluate()</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  json-schema-eval --help
  json-schema-eval \
    [ --specification-version|version &lt;version&gt; ] \
    [ --output-format &lt;format&gt; ] \
    [ --short-circuit ] \
    [ --max-traversal-depth &lt;depth&gt; ] \
    [ --validate-formats ] \
    [ --validate-content-schemas ] \
    [ --collect-annotations ] \
    [ --strict ] \
    [ --dump-identifiers ] \
    [ --with-defaults ] \
    [ --validate-schema [ &lt;filename&gt; ] [ ... ] ] \
    [ --add-schema [ &lt;filename&gt; ] [ ... ] ] \
    [ --data [ &lt;filename&gt; ] [ ... ] ] \
    [ --schema [ &lt;filename&gt; ] ]</code></pre><h2>DESCRIPTION</h2>
<p>A command-line interface to &quot;evaluate&quot; in JSON::Schema::Modern.</p>
<p><i>data.json</i> contains:</p>

<pre>  {&quot;hello&quot;: 42.1}
</pre>
<p><i>schema.json</i> contains:</p>

<pre>  {&quot;properties&quot;: {&quot;hello&quot;: {&quot;type&quot;: [&quot;string&quot;, &quot;integer&quot;]}}}
</pre>
<p>Run:</p>

<pre>  json-schema-eval --data data.json --schema schema.json
</pre>
<p>produces output:</p>

<pre>  {
    &quot;errors&quot; : [
      {
        &quot;error&quot; : &quot;got number, not one of string, integer&quot;,
        &quot;instanceLocation&quot; : &quot;/hello&quot;,
        &quot;keywordLocation&quot; : &quot;/properties/hello/type&quot;
      },
      {
        &quot;error&quot; : &quot;not all properties are valid&quot;,
        &quot;instanceLocation&quot; : &quot;&quot;,
        &quot;keywordLocation&quot; : &quot;/properties&quot;
      }
    ],
    &quot;valid&quot; : false
  }
</pre>
<p>Or run:</p>

<pre>  json-schema-eval --validate-schema schema.json
</pre>
<p>produces output:</p>

<pre>  {
    &quot;valid&quot;: true
  }
</pre>
<p>The exit value ($?) is 0 when the result is valid, 1 when it is invalid, and some other non-zero value if an exception occurred.</p> <h2>OPTIONS</h2>
<p>All boolean and string options used as constructors to JSON::Schema::Modern are available.</p>
<p>Additionally, &quot;--data&quot; is used to provide the filename containing a JSON- or YAML-encoded data instance, and &quot;--schema&quot; provides the filename containing a JSON- or YAML-encoded schema. You can use the &quot;--data&quot; option more than once to validate multiple data instances against the same schema.</p>
<p>If either or both of these are not provided, STDIN is used as input.</p>
<p>Both JSON- and YAML-encoded data and schemas are supported, using heuristics based on the content of the first line of the data.</p>
<p>Alternatively, you can use &quot;--validate-schema&quot; and either provide a filename containing a JSON-encoded schema, or omit the argument to read a schema from STDIN. The schema will be evaluated against its meta-schema for the corresponding specification version. You can use this option more than once to validate multiple schemas in the same runtime instance.</p>
<p>Additional schemas, that you wish to use via the $ref keyword, can be added with &quot;--add-schema &lt;filename&gt;&quot;. The actual filename is insignificant: Make sure you use an $id keyword within that schema that matches the value you use in the $ref. This option can be used more than once.</p> <h2>AVAILABILITY</h2>
<p>This executable is available on modern Debian versions (via &quot;apt-get&quot;) as the &quot;libjson-schema-modern-perl&quot; package.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
