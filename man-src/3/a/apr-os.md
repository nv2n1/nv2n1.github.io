---
title: "APR::OS(3)"
name: "apr-os"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-os/"
description: "APR::OS – Perl API for Platform-specific APR API"
---

<p>APR::OS – Perl API for Platform-specific APR API</p> <h2>Synopsis</h2>
<pre><code>  use APR::OS ();
  
  # get current thread id
  my $tid = APR::OS::current_thread_id();</code></pre><h2>Description</h2>
<p>&quot;APR::OS&quot; provides the Perl interface to platform-specific APR API.</p>
<p>You should be extremely careful when relying on any of the API provided by this module, since they are no portable. So if you use those you application will be non-portable as well.</p> <h2>API</h2>
<p>&quot;APR::OS&quot; provides the following methods:</p> <h3>&quot;current_thread_id&quot;</h3>
<p>Get the current thread ID</p>

<pre>  $tid = APR::OS::current_thread_id();
</pre>
<dl> 
<dt>ret: $tid ( integer )</dt> 
<dd>under threaded MPMs returns the current thread ID, otherwise 0.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>

<pre>    use Apache2::MPM ();
    use APR::OS ();
    if (Apache2::MPM-&gt;is_threaded) {
        my $tid_obj = APR::OS::current_thread_id();
        print &quot;TID: $tid&quot;;
    }
    else {
        print &quot;PID: $$&quot;;
    }
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
