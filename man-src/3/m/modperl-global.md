---
title: "ModPerl::Global(3)"
name: "modperl-global"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-global/"
description: "ModPerl::Global – Perl API for manipulating special Perl lists"
---

<p>ModPerl::Global -- Perl API for manipulating special Perl lists</p> <h2>Synopsis</h2>
<pre><code>  use ModPerl::Global ();
  my $package = 'MyApache2::Package';
  
  # make the END blocks of this package special
  ModPerl::Global::special_list_register(END =&gt; $package);
  
  # Execute all encoutered END blocks from this package now
  ModPerl::Global::special_list_call(    END =&gt; $package);
  
  # delete the list of END blocks
  ModPerl::Global::special_list_clear(   END =&gt; $package);</code></pre><h2>Description</h2>
<p>&quot;ModPerl::Global&quot; provides an API to manipulate special perl lists. At the moment only the &quot;END&quot; blocks list is supported.</p>
<p>This API allows you to change the normal Perl behavior, and execute special lists when you need to.</p>
<p>For example &quot;ModPerl::RegistryCooker&quot; uses it to run &quot;END&quot; blocks in the scripts at the end of each request.</p>
<p>Before loading a module containing package $package, you need to register it, so the special blocks will be intercepted by mod_perl and not given to Perl. &quot;special_list_register&quot; does that. Later on when you want to execute the special blocks, &quot;special_list_call&quot; should be called. Unless you want to call the list more than once, clear the list with &quot;special_list_clear&quot;.</p> <h2>API</h2>
<p>&quot;ModPerl::Global&quot; provides the following methods:</p> <h3>&quot;special_list_call&quot;</h3>
<p>Call the special list</p>

<pre>  $ok = special_list_call($key =&gt; $package);
</pre>
<dl> 
<dt>arg1: $key ( string )</dt> 
<dd>The name of the special list. At the moment only 'END' is supported.</dd> 
<dt>arg2: $package ( string )</dt> 
<dd>what package to special list is for</dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>true value if $key is known, false otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;special_list_clear&quot;</h3>
<p>Clear the special list</p>

<pre>  $ok = special_list_clear($key =&gt; $package);
</pre>
<dl> 
<dt>arg1: $key ( string )</dt> 
<dd>The name of the special list. At the moment only 'END' is supported.</dd> 
<dt>arg2: $package ( string )</dt> 
<dd>what package to special list is for</dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>true value if $key is known, false otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;special_list_register&quot;</h3>
<p>Register the special list</p>

<pre>  $ok = special_list_call($key =&gt; $package);
</pre>
<dl> 
<dt>arg1: $key ( string )</dt> 
<dd>The name of the special list. At the moment only 'END' is supported.</dd> 
<dt>arg2: $package ( string )</dt> 
<dd>what package to special list is for</dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>true value if $key is known, false otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Notice that you need to register the package before it is loaded. If you register it after, Perl has already compiled the &quot;END&quot; blocks and there are no longer under your control.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
