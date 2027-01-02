---
title: "Getopt::Yath::Option::Map(3)"
name: "getopt-yath-option-map"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-map/"
description: "Getopt::Yath::Option::Map – Base class for 'map' style options."
---

<p>Getopt::Yath::Option::Map – Base class for 'map' style options.</p> <h2>DESCRIPTION</h2>
<p>Expects all values to be &quot;key=value&quot; pairs and produces a hashref. &quot;--opt foo=bar&quot; will set &quot;$h{foo} = 'bar'&quot;. If a &quot;split_on&quot; parameter is provided then a single use can set multiple values. For example if &quot;split_on&quot; is set to &quot;,&quot; then &quot;--opt foo=bar,baz=bat&quot; is provided, then the result will have &quot;$h{foo} = 'bar'; $h{baz} = 'bat'&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>    option env_var =&gt; (
        field          =&gt; 'env_vars',
        short          =&gt; 'E',
        type           =&gt; 'Map',
        long_examples  =&gt; [' VAR=VAL'],
        short_examples =&gt; ['VAR=VAL', ' VAR=VAL'],
        description    =&gt; 'Set environment variables',
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: true</dt> 
 
<dt>allows_list: true</dt> 
<dd>Each use of &quot;--opt key=val&quot; adds to the hash. &quot;--no-opt&quot; empties it.</dd> 
<dt>normalize_value(@input)</dt> 
<dd>If the input looks like a JSON object (e.g., '{&quot;a&quot;:&quot;b&quot;}'), it is decoded and the key/value pairs are returned. Otherwise values are split on &quot;key_on&quot; (default &quot;=&quot;) to produce key/value pairs. If &quot;split_on&quot; is set, values are split on that delimiter first.</dd> 
<dt>get_initial_value</dt> 
<dd>Checks &quot;from_env_vars&quot;. For maps, the environment variable name is used as the key and the variable's value as the hash value. Returns an empty hashref if no environment values are found.</dd>
</dl> <h2>ADDITIONAL ATTRIBUTES</h2>
<dl> 
<dt>split_on =&gt; $delimiter</dt> 
<dd>A string or regex to split values on before extracting key/value pairs.</dd> 
<dt>key_on =&gt; $delimiter</dt> 
<dd>The delimiter between keys and values. Defaults to &quot;=&quot;.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
