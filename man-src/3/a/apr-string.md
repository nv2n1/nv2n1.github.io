---
title: "APR::String(3)"
name: "apr-string"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-string/"
description: "APR::String – Perl API for manipulating APR UUIDs"
---

<p>APR::String – Perl API for manipulating APR UUIDs</p> <h2>Synopsis</h2>
<pre><code>  use APR::String ();
  
  # 42_000 =&gt; " 41K",
  my $size_str = APR::String::format_size($size);</code></pre><h2>Description</h2>
<p>&quot;APR::String&quot; provides strings manipulation API.</p> <h2>API</h2>
<p>&quot;APR::String&quot; provides the following functions and/or methods:</p> <h3>&quot;format_size&quot;</h3>
<pre>  my $size_str = APR::String::format_size($size);
</pre>
<dl> 
<dt>arg1: $size ( integer )</dt> 
 
<dt>ret: $size_str</dt> 
<dd>returns a formatted size string representation of a number. The size given in the string will be in units of bytes, kilobytes, or megabytes, depending on the size. The length of that string is always 4 chars long. For example:  <pre>    0               =&gt; &quot;  0 &quot;,
    42              =&gt; &quot; 42 &quot;,
    42_000          =&gt; &quot; 41K&quot;,
    42_000_000      =&gt; &quot; 40M&quot;,
    </pre> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
