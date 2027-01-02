---
title: "Apache2::Resource(3)"
name: "apache2-resource"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-resource/"
description: "Apache2::Resource – Limit resources used by httpd children"
---

<p>Apache2::Resource – Limit resources used by httpd children</p> <h2>Synopsis</h2>
<pre><code>  PerlModule Apache2::Resource
  # set child memory limit in megabytes
  # default is 64 Meg
  PerlSetEnv PERL_RLIMIT_DATA 32:48
  
  # linux does not honor RLIMIT_DATA
  # RLIMIT_AS (address space) will work to limit the size of a process
  PerlSetEnv PERL_RLIMIT_AS 32:48
  
  # set child cpu limit in seconds
  # default is 360 seconds
  PerlSetEnv PERL_RLIMIT_CPU 120
  
  PerlChildInitHandler Apache2::Resource</code></pre><h2>Description</h2>
<p>&quot;Apache2::Resource&quot; uses the &quot;BSD::Resource&quot; module, which uses the C function &quot;setrlimit&quot; to set limits on system resources such as memory and cpu usage.</p>
<p>Any &quot;RLIMIT&quot; operation available to limit on your system can be set by defining that operation as an environment variable with a &quot;PERL_&quot; prefix. See your system &quot;setrlimit&quot; manpage for available resources which can be limited.</p>
<p>The following limit values are in megabytes: &quot;DATA&quot;, &quot;RSS&quot;, &quot;STACK&quot;, &quot;FSIZE&quot;, &quot;CORE&quot;, &quot;MEMLOCK&quot;; all others are treated as their natural unit.</p>
<p>If the value of the variable is of the form &quot;S:H&quot;, &quot;S&quot; is treated as the soft limit, and &quot;H&quot; is the hard limit. If it is just a single number, it is used for both soft and hard limits.</p> <h2>Defaults</h2>
<p>To set reasonable defaults for all RLIMITs, add this to your httpd.conf:</p>

<pre>  PerlSetEnv PERL_RLIMIT_DEFAULTS On
  PerlModule Apache2::Resource
</pre> <h2>See Also</h2>
<p><b>BSD::Resource</b>(3), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Author</h2>
<p>Doug MacEachern</p>
