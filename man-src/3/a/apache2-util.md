---
title: "Apache2::Util(3)"
name: "apache2-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-util/"
description: "Apache2::Util – Perl API for Misc Apache Utility functions"
---

<p>Apache2::Util – Perl API for Misc Apache Utility functions</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Util ();
  
  # OS escape path
  $escaped_path = Apache2::Util::escape_path($path, "a 'long' file.html");
  
  # format time as a string
  my $fmt = "%a, %D %H:%M:%S %Z";
  $fmtdate = Apache2::Util::ht_time($r-&gt;pool, $r-&gt;request_time, $fmt, 0);</code></pre><h2>Description</h2>
<p>Various Apache utilities that don't fit into any other group.</p> <h2>Functions API</h2>
<p>&quot;Apache2::Util&quot; provides the following functions and/or methods:</p> <h3>&quot;escape_path&quot;</h3>
<p>convert an OS path to a URL in an OS dependent way.</p>

<pre>  $escaped_path = Apache2::Util::escape_path($path, $p);
  $escaped_path = Apache2::Util::escape_path($path, $p, $partial);
</pre>
<dl> 
<dt>arg1: $path ( string )</dt> 
<dd>The path to convert</dd> 
<dt>arg2: $p ( &quot;APR::Pool&quot; )</dt> 
<dd>The pool to allocate from</dd> 
<dt>opt arg3: $partial ( boolean )</dt> 
<dd>if TRUE, assume that the path will be appended to something with a '/' in it (and thus does not prefix &quot;./&quot;) <p>if FALSE it prepends &quot;./&quot; unless $path contains &quot;:&quot; optionally followed by &quot;/&quot;.</p> <p>the default is TRUE</p> </dd> 
<dt>ret: $escaped_path ( string )</dt> 
<dd>The escaped path</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;ht_time&quot;</h3>
<p>Convert time from an integer value into a string in a specified format</p>

<pre>  $time_str = Apache2::Util::ht_time($p);
  $time_str = Apache2::Util::ht_time($p, $time);
  $time_str = Apache2::Util::ht_time($p, $time, $fmt);
  $time_str = Apache2::Util::ht_time($p, $time, $fmt, $gmt);
</pre>
<dl> 
<dt>arg1: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to allocate memory from</dd> 
<dt>opt arg2: $time ( number )</dt> 
<dd>The time to convert (e.g., time() or &quot;$r-&gt;request_time&quot;). <p>If the value is not passed the current time will be used.</p> </dd> 
<dt>opt arg3: $fmt ( string )</dt> 
<dd>The format to use for the conversion, using <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) tokens. <p>If the value is not passed the default format used is:</p>  <pre>  &quot;%a, %d %b %Y %H:%M:%S %Z&quot;
    </pre> </dd> 
<dt>opt arg4: $gmt ( boolean )</dt> 
<dd>The time will be not converted to GMT if FALSE is passed. <p>If the value is not passed TRUE (do convert) is used as a default.</p> </dd> 
<dt>ret: $time_str (string)</dt> 
<dd>The string that represents the specified time</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<p>Use current time, the default format and convert to GMT:</p>

<pre>  $fmtdate = Apache2::Util::ht_time($r-&gt;pool);
</pre>
<p>Use my time, the default format and convert to GMT:</p>

<pre>  my $time = time+100;
  $fmtdate = Apache2::Util::ht_time($r-&gt;pool, $time);
</pre>
<p>Use the time the request has started, custom format and don't convert to GMT:</p>

<pre>  my $fmt = &quot;%a, %D %H:%M:%S %Z&quot;;
  $fmtdate = Apache2::Util::ht_time($r-&gt;pool, $r-&gt;request_time, $fmt, 0);
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
