---
title: "JSON::Pointer(3)"
name: "json-pointer"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-pointer/"
description: "JSON::Pointer – A Perl implementation of JSON Pointer (RFC6901)"
---

<p>JSON::Pointer – A Perl implementation of JSON Pointer (RFC6901)</p> <h2>VERSION</h2>
<p>This document describes JSON::Pointer version 0.07.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Pointer;
  my $obj = {
    foo =&gt; 1,
    bar =&gt; [ { qux =&gt; "hello" }, 3 ],
    baz =&gt; { boo =&gt; [ 1, 3, 5, 7 ] }
  };
  JSON::Pointer-&gt;get($obj, "/foo");       ### $obj-&gt;{foo}
  JSON::Pointer-&gt;get($obj, "/bar/0");     ### $obj-&gt;{bar}[0]
  JSON::Pointer-&gt;get($obj, "/bar/0/qux"); ### $obj-&gt;{bar}[0]{qux}
  JSON::Pointer-&gt;get($obj, "/bar/1");     ### $obj-&gt;{bar}[1]
  JSON::Pointer-&gt;get($obj, "/baz/boo/2"); ### $obj-&gt;{baz}{boo}[2]</code></pre><h2>DESCRIPTION</h2>
<p>This library is implemented JSON Pointer (&lt;http://tools.ietf.org/html/rfc6901&gt;) and some useful operator from JSON Patch (&lt;http://tools.ietf.org/html/rfc6902&gt;).</p>
<p>JSON Pointer is available to identify a specified value in JSON document, and it is simillar to XPath. Please read the both of specifications for details.</p> <h2>METHODS</h2> <h3>get($document :HashRef/ArrayRef/Scalar, $pointer :Str, $strict :Int) :Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$strict :Int</dt> 
<dd>Strict mode. When this value equals true value, this method may throw exception on error. When this value equals false value, this method return undef value on error.</dd>
</dl>
<p>Get specified value identified by <i></i><i>$pointer</i><i></i> from <i></i><i>$document</i><i></i>. For example,</p>

<pre>  use JSON::Pointer;
  print JSON::Pointer-&gt;get({ foo =&gt; 1, bar =&gt; { &quot;qux&quot; =&gt; &quot;hello&quot; } }, &quot;/bar/qux&quot;); ### hello
</pre> <h3>get_relative($document :HashRef/ArrayRef/Scalar, $current_pointer :Str, $relative_pointer :Str, $strict :Int) :Scalar</h3>
<p><b>This method is highly EXPERIMENTAL</b>. Because this method depends on &lt;http://tools.ietf.org/html/draft-luff-relative-json-pointer-00&gt; draft spec.</p>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$current_pointer : Str</dt> 
<dd>JSON Pointer string to identify specified current position in the document.</dd> 
<dt>$relative_pointer : Str</dt> 
<dd>JSON Relative Pointer string to identify specified value from current position in the document</dd> 
<dt>$strict :Int</dt> 
<dd>Strict mode. When this value equals true value, this method may throw exception on error. When this value equals false value, this method return undef value on error.</dd>
</dl> <h3>contains($document :HashRef/ArrayRef/Scalar, $pointer :Str) :Int</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to present by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd>
</dl>
<p>Return which the target location identified by <i></i><i>$pointer</i><i></i> exists or not in the <i></i><i>$document</i><i></i>.</p>

<pre>  use JSON::Pointer;
  my $document = { foo =&gt; 1 };
  if (JSON::Pointer-&gt;contains($document, &quot;/foo&quot;)) {
    print &quot;/foo exists&quot;;
  }
</pre> <h3>add($document :HashRef/ArrayRef/Scalar, $pointer :Str, $value :HashRef/ArrayRef/Scalar) :HashRef/ArrayRef/Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$value :HashRef/ArrayRef/Scalar</dt> 
<dd>The perl data structure that is able to be presented by JSON format.</dd>
</dl>
<p>Add specified <i></i><i>$value</i><i></i> on target location identified by <i></i><i>$pointer</i><i></i> in the <i></i><i>$document</i><i></i>. For example,</p>

<pre>  use JSON::Pointer;
  my $document = +{ foo =&gt; 1, };
  my $value = +{ qux =&gt; &quot;hello&quot; };
  my $patched_document = JSON::Pointer-&gt;add($document, &quot;/bar&quot;, $value);
  print $patched_document-&gt;{bar}{qux}; ### hello
</pre> <h3>remove($document, $pointer) :Array/Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd>
</dl>
<p>Remove target location identified by <i></i><i>$pointer</i><i></i> in the <i></i><i>$document</i><i></i>.</p>

<pre>  use JSON::Pointer;
  my $document = { foo =&gt; 1 };
  my $patched_document = JSON::Pointer-&gt;remove($document, &quot;/foo&quot;);
  unless (exists $patched_document-&gt;{foo}) {
    print &quot;removed /foo&quot;;
  }
</pre>
<p>This method is contextial return value. When the return value of <i>wantarray</i> equals true, return <i></i><i>$patched_document</i><i></i> and <i></i><i>$removed_value</i><i></i>, or not return <i></i><i>$patched_document</i><i></i> only.</p> <h3>replace($document :HashRef/ArrayRef/Scalar, $pointer :Str, $value :HashRef/ArrayRef/Scalar) :Array/HashRef/ArrayRef/Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$value :HashRef/ArrayRef/Scalar</dt> 
<dd>The perl data structure that is able to be presented by JSON format.</dd>
</dl>
<p>Replace the value of target location specified by <i></i><i>$pointer</i><i></i> to the <i></i><i>$value</i><i></i> in the <i></i><i>$document</i><i></i>.</p>

<pre>  use JSON::Pointer;
  my $document = { foo =&gt; 1 };
  my $patched_document = JSON::Pointer-&gt;replace($document, &quot;/foo&quot;, 2);
  print $patched_document-&gt;{foo}; ## 2
</pre>
<p>This method is contextial return value. When the return value of <i>wantarray</i> equals true, return <i></i><i>$patched_document</i><i></i> and <i></i><i>$replaced_value</i><i></i>, or not return <i></i><i>$patched_document</i><i></i> only.</p> <h3>set($document :HashRef/ArrayRef/Scalar, $pointer :Str, $value :HashRef/ArrayRef/Scalar) :Array/HashRef/ArrayRef/Scalar</h3>
<p>This method is alias of replace method.</p> <h3>copy($document :HashRef/ArrayRef/Scalar, $from_pointer :Str, $to_pointer :Str) :HashRef/ArrayRef/Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$from_pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$to_pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd>
</dl>
<p>Copy the value identified by <i></i><i>$from_pointer</i><i></i> to target location identified by <i></i><i>$to_pointer</i><i></i>. For example,</p>

<pre>  use JSON::Pointer;
  my $document = +{ foo =&gt; [ { qux =&gt; &quot;hello&quot; } ], bar =&gt; [ 1 ] };
  my $patched_document = JSON::Pointer-&gt;copy($document, &quot;/foo/0/qux&quot;, &quot;/bar/-&quot;);
  print $patched_document-&gt;{bar}[1]; ## hello
</pre>
<p>Note that &quot;-&quot; notation means next of last element in the array. In this example, &quot;-&quot; means 1.</p> <h3>move($document :HashRef/ArrayRef/Scalar, $from_pointer :Str, $to_pointer :Str) :HashRef/ArrayRef/Scalar</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$from_pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$to_pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd>
</dl>
<p>Move the value identified by <i></i><i>$from_pointer</i><i></i> to target location identified by <i></i><i>$to_pointer</i><i></i>. For example,</p>

<pre>  use JSON;
  use JSON::Pointer;
  my $document = +{ foo =&gt; [ { qux =&gt; &quot;hello&quot; } ], bar =&gt; [ 1 ] };
  my $patched_document = JSON::Pointer-&gt;move($document, &quot;/foo/0/qux&quot;, &quot;/bar/-&quot;);
  print encode_json($patched_document); ## {&quot;bar&quot;:[1,&quot;hello&quot;],&quot;foo&quot;:[{}]}
</pre> <h3>test($document :HashRef/ArrayRef/Scalar, $pointer :Str, $value :HashRef/ArrayRef/Scalar) :Int</h3>
<dl> 
<dt>$document :HashRef/ArrayRef/Scalar</dt> 
<dd>Target perl data structure that is able to be presented by JSON format.</dd> 
<dt>$pointer :Str</dt> 
<dd>JSON Pointer string to identify specified value in the document.</dd> 
<dt>$value :HashRef/ArrayRef/Scalar</dt> 
<dd>The perl data structure that is able to be presented by JSON format.</dd>
</dl>
<p>Return which the value identified by <i></i><i>$pointer</i><i></i> equals <i></i><i>$value</i><i></i> or not in the <i></i><i>$document</i><i></i>. This method distinguish type of each values.</p>

<pre>  use JSON::Pointer;
  my $document = { foo =&gt; 1 };
  print JSON::Pointer-&gt;test($document, &quot;/foo&quot;, 1); ### 1
  print JSON::Pointer-&gt;test($document, &quot;/foo&quot;, &quot;1&quot;); ### 0
</pre> <h3>traverse($document, $pointer, $opts) : JSON::Pointer::Context</h3>
<p>This method is used as internal implementation only.</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.1 or later.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>perl</dt> 
 
<dt>Mojo::JSON::Pointer</dt> 
<dd>Many codes in this module is inspired by the module.</dd> 
<dt>&lt;http://tools.ietf.org/html/rfc6901&gt;</dt> 
 
<dt>&lt;http://tools.ietf.org/html/rfc6902&gt;</dt> 
 
<dt>&lt;http://tools.ietf.org/html/draft-luff-relative-json-pointer-00&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Toru Yamaguchi &lt;zigorou at cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Toru Yamaguchi. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
