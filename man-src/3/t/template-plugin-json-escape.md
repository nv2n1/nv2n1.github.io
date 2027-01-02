---
title: "Template::Plugin::JSON::Escape(3)"
name: "template-plugin-json-escape"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-json-escape/"
description: "Template::Plugin::JSON::Escape – Adds a .json vmethod and a json filter."
---

<p>Template::Plugin::JSON::Escape – Adds a .json vmethod and a json filter.</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE JSON.Escape( pretty =&gt; 1 ) %];
    &lt;script type="text/javascript"&gt;
        var foo = [% foo.json %];
        var bar = [% json_string | json %]
    &lt;/script&gt;
    or read in JSON
    [% USE JSON.Escape %]
    [% data = JSON.Escape.json_decode(json) %]
    [% data.thing %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to embed JSON strings in HTML. In the output, special characters such as &quot;&lt;&quot; and &quot;&amp;&quot; are escaped as &quot;\uxxxx&quot; to prevent XSS attacks.</p>
<p>It also provides decoding function to keep compatibility with Template::Plugin::JSON.</p> <h2>FEATURES</h2> <h3>USE JSON.Escape</h3>
<p>Any options on the USE line are passed through to the JSON object, much like &quot;to_json&quot; in JSON.</p> <h3>json vmethod</h3>
<p>A &quot;.json&quot; vmethod converts scalars, arrays and hashes into corresponding JSON strings.</p>

<pre>    [% json_stuct = { foo =&gt; 42, bar =&gt; [ 1, 2, 3 ] } %]
    
    &lt;script&gt;
        var json = [% json_struct.json %];
    &lt;/script&gt;
    
    &lt;span onclick=&quot;doSomething([% json_struct.json %]);&quot;&gt;
</pre> <h3>json filter</h3>
<p>A &quot;json&quot; filter escapes &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot;, &quot;+&quot;, &quot;U+2028&quot; and &quot;U+2029&quot; as &quot;\uxxxx&quot;. In the attribute, you may just use an &quot;html&quot; filter.</p>

<pre>    [% json_string = '{ &quot;foo&quot;: 42, &quot;bar&quot;: [ 1, 2, 3 ] }' %]
    
    &lt;script&gt;
        var json = [% json_string | json %];
    &lt;/script&gt;
    
    &lt;span onclick=&quot;doSomething([% json_string | html %]);&quot;&gt;
</pre> <h3>json_decode method</h3>
<p>A &quot;json_decode&quot; method allow you to convert from a JSON string into a corresponding data structure.</p>

<pre>    [% SET json_struct = JSON.Escape.json_decode(json_string) %]
    [% json_struct.foo | html %]
</pre> <h2>SEE ALSO</h2>
<p>Template::Plugin::JSON, JSON, Template::Plugin</p> <h2>VERSION CONTROL</h2>
<p>&lt;https://github.com/nanto/perl-Template-Plugin-JSON-Escape&gt;</p> <h2>AUTHOR</h2>
<p>nanto_vi (TOYAMA Nao) &lt;nanto@moon.email.ne.jp&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2011 nanto_vi (TOYAMA Nao).</p>
<p>Copyright (c) 2006, 2008 Infinity Interactive, Yuval Kogman.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
