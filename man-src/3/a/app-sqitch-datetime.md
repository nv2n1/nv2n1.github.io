---
title: "App::Sqitch::DateTime(3)"
name: "app-sqitch-datetime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-datetime/"
description: "App::Sqitch::DateTime – Sqitch DateTime object"
---

<p>App::Sqitch::DateTime - Sqitch DateTime object</p> <h2>Synopsis</h2>
<pre><code>  my $dt = App::Sqitch::DateTime-&gt;new(%params);
  say $dt-&gt;as_string( format =&gt; 'iso' );</code></pre><h2>Description</h2>
<p>This subclass of DateTime provides additional interfaces to support named formats. These can be used for status or log &quot;--date-format&quot; options. App::Sqitch::DateTime provides a list of supported formats, validates that a format string, and uses the formats to convert itself into the appropriate string.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;as_string_formats&quot;</i><i></i></p>

<pre>  my @formats = App::Sqitch::DateTime-&gt;as_string_formats;
</pre>
<p>Returns a list of formats supported by the &quot;format&quot; parameter to &quot;as_string&quot;. The list currently includes:</p>
<dl> 
<dt>&quot;iso&quot;</dt> 
 
<dt>&quot;iso8601&quot;</dt> 
<dd>ISO-8601 format.</dd> 
<dt>&quot;rfc&quot;</dt> 
 
<dt>&quot;rfc2822&quot;</dt> 
<dd>RFC-2822 format.</dd> 
<dt>&quot;full&quot;</dt> 
 
<dt>&quot;long&quot;</dt> 
 
<dt>&quot;medium&quot;</dt> 
 
<dt>&quot;short&quot;</dt> 
<dd>Localized format of the specified length.</dd> 
<dt>&quot;raw&quot;</dt> 
<dd>Show timestamps in raw format, which is strict ISO-8601 in the UTC time zone.</dd> 
<dt>&quot;strftime:$string&quot;</dt> 
<dd>Show timestamps using an arbitrary &quot;strftime&quot; pattern. See &quot;strftime Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd> 
<dt>&quot;cldr:$string&quot;</dt> 
<dd>Show timestamps using an arbitrary &quot;cldr&quot; pattern. See &quot;CLDR Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd>
</dl>
<p><i>&quot;validate_as_string_format&quot;</i><i></i></p>

<pre>  App::Sqitch::DateTime-&gt;validate_as_string_format($format);
</pre>
<p>Validates that a format is supported by &quot;as_string&quot;. Throws an exception if it's not, and returns if it is.</p> <h3>Instance Methods</h3>
<p><i>&quot;as_string&quot;</i><i></i></p>

<pre>  $dt-&gt;as_string;
  $dt-&gt;as_string( format =&gt; $format );
</pre>
<p>Returns a string representation using the provided format. The format must be one of those listed by &quot;as_string_formats&quot; or an exception will be thrown. If no format is passed, the string will be formatted with the &quot;raw&quot; format.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-status</dt> 
<dd>Documentation for the &quot;status&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch-log</dt> 
<dd>Documentation for the &quot;log&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
