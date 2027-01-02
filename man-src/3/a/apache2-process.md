---
title: "Apache2::Process(3)"
name: "apache2-process"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-process/"
description: "Apache2::Process – Perl API for Apache process record"
---

<p>Apache2::Process – Perl API for Apache process record</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Process ();
  use Apache2::ServerRec ();
  my $proc = $s-&gt;process;
  
  # global pool cleared on exit
  my $global_pool = $proc-&gt;pool;
  
  # configuration pool cleared on restart
  my $pconf = $proc-&gt;pconf;
  
  # short program name (e.g. httpd)
  my $proc_name = $proc-&gt;short_name;</code></pre><h2>Description</h2>
<p>&quot;Apache2::Process&quot; provides the API for the Apache process object, which you can retrieve with &quot;$s-&gt;process&quot;:</p>

<pre>  use Apache2::ServerRec ();
  $proc = $s-&gt;process;
</pre> <h2>API</h2>
<p>&quot;Apache2::Process&quot; provides the following functions and/or methods:</p> <h3>&quot;pconf&quot;</h3>
<p>Get configuration pool object.</p>

<pre>  $p = $proc-&gt;pconf();
</pre>
<dl> 
<dt>obj: $proc ( &quot;Apache2::Process object&quot; )</dt> 
 
<dt>ret: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This pool object gets cleared on server restart.</p> <h3>&quot;pool&quot;</h3>
<p>Get the global pool object.</p>

<pre>  $p = $proc-&gt;pool();
</pre>
<dl> 
<dt>obj: $proc ( &quot;Apache2::Process object&quot; )</dt> 
 
<dt>ret: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This pool object gets cleared only on (normal) server exit</p> <h3>&quot;short_name&quot;</h3>
<p>The name of the program used to execute the program</p>

<pre>  $short_name = $proc-&gt;short_name();
</pre>
<dl> 
<dt>obj: $proc ( &quot;Apache2::Process object&quot; )</dt> 
 
<dt>ret: $short_name (string)</dt> 
<dd>e.g. &quot;httpd&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
