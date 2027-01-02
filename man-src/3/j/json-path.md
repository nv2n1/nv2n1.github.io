---
title: "JSON::Path(3)"
name: "json-path"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-path/"
description: "JSON::Path – search nested hashref/arrayref structures using JSONPath"
---

<p>JSON::Path – search nested hashref/arrayref structures using JSONPath</p> <h2>VERSION</h2>
<p>version 1.0.6</p> <h2>SYNOPSIS</h2>
<pre><code> my $data = {
  "store" =&gt; {
    "book" =&gt; [
      { "category" =&gt;  "reference",
        "author"   =&gt;  "Nigel Rees",
        "title"    =&gt;  "Sayings of the Century",
        "price"    =&gt;  8.95,
      },
      { "category" =&gt;  "fiction",
        "author"   =&gt;  "Evelyn Waugh",
        "title"    =&gt;  "Sword of Honour",
        "price"    =&gt;  12.99,
      },
      { "category" =&gt;  "fiction",
        "author"   =&gt;  "Herman Melville",
        "title"    =&gt;  "Moby Dick",
        "isbn"     =&gt;  "0-553-21311-3",
        "price"    =&gt;  8.99,
      },
      { "category" =&gt;  "fiction",
        "author"   =&gt;  "J. R. R. Tolkien",
        "title"    =&gt;  "The Lord of the Rings",
        "isbn"     =&gt;  "0-395-19395-8",
        "price"    =&gt;  22.99,
      },
    ],
    "bicycle" =&gt; [
      { "color" =&gt; "red",
        "price" =&gt; 19.95,
      },
    ],
  },
 };
 use JSON::Path 'jpath_map';
 # All books in the store
 my $jpath   = JSON::Path-&gt;new('$.store.book[*]');
 my @books   = $jpath-&gt;values($data);
 # The author of the last (by order) book
 my $jpath   = JSON::Path-&gt;new('$..book[-1:].author');
 my $tolkien = $jpath-&gt;value($data);
 # Convert all authors to uppercase
 jpath_map { uc $_ } $data, '$.store.book[*].author';</code></pre><h2>DESCRIPTION</h2>
<p>This module implements JSONPath, an XPath-like language for searching JSON-like structures.</p>
<p>JSONPath is described at &lt;http://goessner.net/articles/JsonPath/&gt;.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;JSON::Path-&gt;new($string)&quot;</dt> 
<dd>Given a JSONPath expression $string, returns a &quot;JSON::Path&quot; object.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>values($object)</dt> 
<dd>Evaluates the JSONPath expression against an object. The object $object can be either a nested Perl hashref/arrayref structure, or a JSON string capable of being decoded by JSON::MaybeXS::decode_json. <p>Returns a list of structures from within $object which match against the JSONPath expression. In scalar context, returns the number of matches.</p> </dd> 
<dt>value($object)</dt> 
<dd>Like &quot;values&quot;, but returns just the first value. This method is an lvalue sub, which means you can assign to it:  <pre>  my $person = { name =&gt; &quot;Robert&quot; };
  my $path = JSON::Path-&gt;new('$.name');
  $path-&gt;value($person) = &quot;Bob&quot;;
    </pre> <p>TAKE NOTE! This will create keys in $object. E.G.:</p>  <pre>    my $obj = { foo =&gt; 'bar' };
    my $path = JSON::Path-&gt;new('$.baz');
    $path-&gt;value($obj) = 'bak'; # $obj-&gt;{baz} is created and set to 'bak';
    </pre> </dd> 
<dt>paths($object)</dt> 
<dd>As per &quot;values&quot; but instead of returning structures which match the expression, returns canonical JSONPaths that point towards those structures.</dd> 
<dt>get($object)</dt> 
<dd>In list context, identical to &quot;values&quot;, but in scalar context returns the first result.</dd> 
<dt>&quot;set($object, $value, $limit)&quot;</dt> 
<dd>Alters $object, setting the paths to $value. If set, then $limit limits the number of changes made. <p>TAKE NOTE! This will create keys in $object. E.G.:</p>  <pre>    my $obj = { foo =&gt; 'bar' };
    my $path = JSON::Path-&gt;new('$.baz');
    $path-&gt;set($obj, 'bak'); # $obj-&gt;{baz} is created and set to 'bak'
    </pre> <p>Returns the number of changes made.</p> </dd> 
<dt>&quot;map($object, $coderef)&quot;</dt> 
<dd>Conceptually similar to Perl's &quot;map&quot; keyword. Executes the coderef (in scalar context!) for each match of the path within the object, and sets a new value from the coderef's return value. Within the coderef, $_ may be used to access the old value, and $. may be used to access the curent canonical JSONPath.</dd> 
<dt>&quot;to_string&quot;</dt> 
<dd>Returns the original JSONPath expression as a string. <p>This method is usually not needed, as the JSON::Path should automatically stringify itself as appropriate. i.e. the following works:</p>  <pre> my $jpath = JSON::Path-&gt;new('$.store.book[*].author');
 print &quot;I'm looking for: &quot; . $jpath . &quot;\n&quot;;
    </pre> </dd>
</dl> <h3>Functions</h3>
<p>The following functions are available for export, but are not exported by default:</p>
<dl> 
<dt>&quot;jpath($object, $path_string)&quot;</dt> 
<dd>Shortcut for &quot;JSON::Path-&gt;new($path_string)-&gt;values($object)&quot;.</dd> 
<dt>&quot;jpath1($object, $path_string)&quot;</dt> 
<dd>Shortcut for &quot;JSON::Path-&gt;new($path_string)-&gt;value($object)&quot;. Like &quot;value&quot;, it can be used as an lvalue.</dd> 
<dt>&quot;jpath_map { CODE } $object, $path_string&quot;</dt> 
<dd>Shortcut for &quot;JSON::Path-&gt;new($path_string)-&gt;map($object, $code)&quot;.</dd>
</dl> <h2>NAME</h2>
<p>JSON::Path - search nested hashref/arrayref structures using JSONPath</p> <h2>PERL SPECIFICS</h2>
<p>JSONPath is intended as a cross-programming-language method of searching nested object structures. There are however, some things you need to think about when using JSONPath in Perl...</p> <h3>JSONPath Embedded Perl Expressions</h3>
<p>JSONPath expressions may contain subexpressions that are evaluated using the native host language. e.g.</p>

<pre> $..book[?($_-&gt;{author} =~ /tolkien/i)]
</pre>
<p>The stuff between &quot;?(&quot; and &quot;)&quot; is a Perl expression that must return a boolean, used to filter results. As arbitrary Perl may be used, this is clearly quite dangerous unless used in a controlled environment. Thus, it's disabled by default. To enable, set:</p>

<pre> $JSON::Path::Safe = 0;
</pre>
<p>There are some differences between the JSONPath spec and this implementation.</p>
<ul> <li>JSONPath uses a variable '$' to refer to the root node. This is not a legal variable name in Perl, so '$root' is used instead.</li> <li>JSONPath uses a variable '@' to refer to the current node. This is not a legal variable name in Perl, so '$_' is used instead.</li>
</ul> <h3>Blessed Objects</h3>
<p>Blessed objects are generally treated as atomic values; JSON::Path will not follow paths inside them. The exception to this rule are blessed objects where:</p>

<pre>  Scalar::Util::blessed($object)
  &amp;&amp; $object-&gt;can('typeof')
  &amp;&amp; $object-&gt;typeof =~ /^(ARRAY|HASH)$/
</pre>
<p>which are treated as an unblessed arrayref or hashref appropriately.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Specification: &lt;http://goessner.net/articles/JsonPath/&gt;.</p>
<p>Implementations in PHP, Javascript and C#: &lt;http://code.google.com/p/jsonpath/&gt;.</p>
<p>Jayway JsonPath: &lt;https://github.com/json-path/JsonPath&gt;</p>
<p>Related modules: JSON, JSON::JOM, JSON::T, JSON::GRDDL, JSON::Hyper, JSON::Schema.</p>
<p>Similar functionality: Data::Path, Data::DPath, Data::SPath, Hash::Path, Path::Resolver::Resolver::Hash, Data::Nested, Data::Hierarchy... yes, the idea's not especially new. What's different is that JSON::Path uses a vaguely standardised syntax with implementations in at least three other programming languages.</p> <h2>AUTHOR</h2>
<p>Aurelia Peters &lt;https://github.com/popefelix&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Toby Inkster https://github.com/tobyink</p>
<p>Szymon Nieznański https://github.com/s-nez</p>
<p>Heiko Jansen https://github.com/heikojansen</p>
<p>Mitsuhiro Nakamura https://github.com/mnacamura</p>
<p>David Escribano García https://github.com/DavidEGx</p>
<p>Thomas Helsel https://github.com/thelsel</p>
<p>Patrick Cronin https://github.com/PatrickCronin</p>
<p>James Bowery https://github.com/jabowery</p>
<p>Slaven Rezić https://github.com/eserte</p>
<p>Max Laager https://github.com/mlaagerc2c</p>
<p>Elvin Aslanov https://github.com/rwp0</p>
<p>James Raspass https://github.com/JRaspass</p>
<p>Bernhard Schmalhofer https://github.com/bschmalhofer</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2007 Stefan Goessner.</p>
<p>Copyright 2010-2013 Toby Inkster.</p>
<p>Copyright 2021-2024 Aurelia Peters</p>
<p>This module is tri-licensed. It is available under the X11 (a.k.a. MIT) licence; you can also redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>a.k.a. &quot;The MIT Licence&quot;</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHOR</h2>
<p>Aurelia Peters &lt;popefelix@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Aurelia Peters.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
