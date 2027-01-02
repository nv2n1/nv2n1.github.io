---
title: "BSON::Regex(3)"
name: "bson-regex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-regex/"
description: "BSON::Regex – BSON type wrapper for regular expressions"
---

<p>BSON::Regex – BSON type wrapper for regular expressions</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    $regex = bson_regex( $pattern );
    $regex = bson_regex( $pattern, $flags );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a PCRE regular expression and optional flags.</p> <h2>ATTRIBUTES</h2> <h3>pattern</h3>
<p>A <b>string</b> containing a PCRE regular expression pattern (not a &quot;qr&quot; object and without slashes). Default is the empty string.</p> <h3>flags</h3>
<p>A string with regular expression flags. Flags will be sorted and duplicates will be removed during object construction. Supported flags include &quot;imxlsu&quot;. Invalid flags will cause an exception. Default is the empty string.</p> <h2>METHODS</h2> <h3>try_compile</h3>
<pre>    my $qr = $regexp-&gt;try_compile;
</pre>
<p>Tries to compile the &quot;pattern&quot; and &quot;flags&quot; into a reference to a regular expression. If the pattern or flags can't be compiled, a exception will be thrown.</p>
<p><b>SECURITY NOTE</b>: Executing a regular expression can evaluate arbitrary code if the re 'eval' pragma is in force. You are strongly advised to read re and never to use untrusted input with &quot;try_compile&quot;.</p> <h3>TO_JSON</h3>
<p>If the &quot;BSON_EXTJSON&quot; option is true, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$regularExpression&quot; : { pattern: &quot;&lt;pattern&gt;&quot;, &quot;options&quot; : &quot;&lt;flags&gt;&quot;} }
</pre>
<p>If the &quot;BSON_EXTJSON&quot; option is false, an error is thrown, as this value can't otherwise be represented in JSON.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
