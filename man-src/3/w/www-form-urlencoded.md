---
title: "WWW::Form::UrlEncoded(3)"
name: "www-form-urlencoded"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-form-urlencoded/"
description: "WWW::Form::UrlEncoded – parser and builder for application/x-www-form-urlencoded"
---

<p>WWW::Form::UrlEncoded – parser and builder for application/x-www-form-urlencoded</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Form::UrlEncoded qw/parse_urlencoded build_urlencoded/;
    
    my $query_string = "foo=bar&amp;baz=param";
    my @params = parse_urlencoded($query_string);
    # ('foo','bar','baz','param')
    
    my $query_string = build_urlencoded('foo','bar','baz','param');
    # "foo=bar&amp;baz=param";</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Form::UrlEncoded provides application/x-www-form-urlencoded parser and builder. This module aims to have compatibility with other CPAN modules like HTTP::Body's urlencoded parser.</p>
<p>This module try to use WWW::Form::UrlEncoded::XS by default and fail to it, use WWW::Form::UrlEncoded::PP instead</p> <h3>Parser rules</h3>
<p>WWW::Form::UrlEncoded parsed string in this rule.</p>
<dl> 
<dt>1. Split application/x-www-form-urlencoded payload by &quot;&amp;&quot; (U+0026) or &quot;;&quot; (U+003B)</dt> 
 
<dt>2. Ready empty array to store &quot;name&quot; and &quot;value&quot;</dt> 
 
<dt>3. For each divided string, apply next steps.</dt> 

</dl> <dl> 
<dt>1. If first character of string is ' ' (U+0020 SPACE), remove it.</dt> 
 
<dt>2. If string has &quot;=&quot;, let <b>name</b> be substring from start to first &quot;=&quot;, but excluding first &quot;=&quot;, and remains to be <b>value</b>. If there is no strings after first &quot;=&quot;, <b>value</b> to be empty string &quot;&quot;. If first &quot;=&quot; is first character of the string, let <b>key</b> be empty string &quot;&quot;. If string does not have any &quot;=&quot;, all of the string to be <b>key</b> and <b>value</b> to be empty string &quot;&quot;.</dt> 
 
<dt>3. replace all &quot;+&quot; (U+002B) with ' ' (U+0020 SPACE).</dt> 
 
<dt>4. unescape <b>name</b> and <b>value</b>. push them to the array.</dt> 

</dl> 
<dl> 
<dt>4. return the array.</dt> 

</dl> <h3>Test data</h3>
<pre>  'a=b&amp;c=d'     =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;]
  'a=b;c=d'     =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;]
  'a=1&amp;b=2;c=3' =&gt; [&quot;a&quot;,&quot;1&quot;,&quot;b&quot;,&quot;2&quot;,&quot;c&quot;,&quot;3&quot;]
  'a==b&amp;c==d'   =&gt; [&quot;a&quot;,&quot;=b&quot;,&quot;c&quot;,&quot;=d&quot;]
  'a=b&amp; c=d'    =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;]
  'a=b; c=d'    =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;]
  'a=b; c =d'   =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c &quot;,&quot;d&quot;]
  'a=b;c= d '   =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot; d &quot;]
  'a=b&amp;+c=d'    =&gt; [&quot;a&quot;,&quot;b&quot;,&quot; c&quot;,&quot;d&quot;]
  'a=b&amp;+c+=d'   =&gt; [&quot;a&quot;,&quot;b&quot;,&quot; c &quot;,&quot;d&quot;]
  'a=b&amp;c=+d+'   =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot; d &quot;]
  'a=b&amp;%20c=d'  =&gt; [&quot;a&quot;,&quot;b&quot;,&quot; c&quot;,&quot;d&quot;]
  'a=b&amp;%20c%20=d' =&gt; [&quot;a&quot;,&quot;b&quot;,&quot; c &quot;,&quot;d&quot;]
  'a=b&amp;c=%20d%20' =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot; d &quot;]
  'a&amp;c=d'       =&gt; [&quot;a&quot;,&quot;&quot;,&quot;c&quot;,&quot;d&quot;]
  'a=b&amp;=d'      =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;&quot;,&quot;d&quot;]
  'a=b&amp;='       =&gt; [&quot;a&quot;,&quot;b&quot;,&quot;&quot;,&quot;&quot;]
  '&amp;'           =&gt; [&quot;&quot;,&quot;&quot;,&quot;&quot;,&quot;&quot;]
  '='           =&gt; [&quot;&quot;,&quot;&quot;]
  ''            =&gt; []
</pre> <h2>FUNCTION</h2>
<dl> 
<dt>@param = parse_urlencoded($str:String)</dt> 
<dd>parse $str and return Array that contains key-value pairs.</dd> 
<dt>$param:ArrayRef = parse_urlencoded_arrayref($str:String)</dt> 
<dd>parse $str and return ArrayRef that contains key-value pairs.</dd> 
<dt>$string = build_urlencoded(@param)</dt> 
 
<dt>$string = build_urlencoded(@param, $delim)</dt> 
 
<dt>$string = build_urlencoded(\@param)</dt> 
 
<dt>$string = build_urlencoded(\@param, $delim)</dt> 
 
<dt>$string = build_urlencoded(\%param)</dt> 
 
<dt>$string = build_urlencoded(\%param, $delim)</dt> 
<dd>build urlencoded string from <b>param</b>. build_urlencoded accepts arrayref and hashref values.  <pre>  build_urlencoded( foo =&gt; 1, foo =&gt; 2);
  build_urlencoded( foo =&gt; [1,2] );
  build_urlencoded( [ foo =&gt; 1, foo =&gt; 2 ] );
  build_urlencoded( [foo =&gt; [1,2]] );
  build_urlencoded( {foo =&gt; [1,2]} );
    </pre> <p>If $delim parameter is passed, this function use it instead of using &quot;&amp;&quot;.</p> </dd> 
<dt>$string = build_urlencoded_utf8(...)</dt> 
<dd>This function is almost same as &quot;build_urlencoded&quot;. build_urlencoded_utf8 call &quot;utf8::encode&quot; for all parameters.</dd>
</dl> <h2>ENVIRONMENT VALUE</h2>
<dl> 
<dt>•</dt> 
<dd>WWW_FORM_URLENCODED_PP <p>If true, WWW::Form::UrlEncoded force to load WWW::Form::UrlEncoded::PP.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>CPAN already has some application/x-www-form-urlencoded parser modules like these.</p>
<dl> 
<dt>URL::Encode</dt> 
 
<dt>URL::Encode::XS</dt> 
 
<dt>Text::QueryString</dt> 

</dl>
<p>They does not fully compatible with WWW::Form::UrlEncoded. Handling of empty key-value and supporting separator characters are different.</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
