---
title: "Apache2::FilterRec(3)"
name: "apache2-filterrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-filterrec/"
description: "Apache2::FilterRec – Perl API for manipulating the Apache filter record"
---

<p>Apache2::FilterRec – Perl API for manipulating the Apache filter record</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Filter ();
  use Apache2::FilterRec ();
  
  my $frec = $filter-&gt;frec;
  print "filter name is:", $frec-&gt;name;</code></pre><h2>Description</h2>
<p>&quot;Apache2::FilterRec&quot; provides an access to the filter record structure.</p>
<p>The &quot;Apache2::FilterRec&quot; object is retrieved by calling frec():</p>

<pre>  $frec = $filter-&gt;frec;
</pre> <h2>API</h2>
<p>&quot;Apache2::FilterRec&quot; provides the following functions and/or methods:</p> <h3>&quot;name&quot;</h3>
<p>The registered name for this filter</p>

<pre>  $name = $frec-&gt;name();
</pre>
<dl> 
<dt>obj: $frec ( &quot;Apache2::FilterRec object&quot; )</dt> 
 
<dt>ret: $name (string)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>mod_perl filters have four names:</p>

<pre>  modperl_request_output
  modperl_request_input
  modperl_connection_output
  modperl_connection_input
</pre>
<p>You can see the names of the non-mod_perl filters as well. By calling &quot;$filter-&gt;next-&gt;frec-&gt;name&quot; you can get the name of the next filter in the chain.</p>
<p>Example:</p>
<p>Let's print the name of the current and the filter that follows it:</p>

<pre>  use Apache2::Filter ();
  use Apache2::FilterRec ();
  for my $frec ($filter-&gt;frec, $filter-&gt;next-&gt;frec) {
      print &quot;Name: &quot;, $frec-&gt;name;
  }
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
