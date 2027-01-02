---
title: "ModPerl::Util(3)"
name: "modperl-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-util/"
description: "ModPerl::Util – Helper mod_perl Functions"
---

<p>ModPerl::Util – Helper mod_perl Functions</p> <h2>Synopsis</h2>
<pre><code>  use ModPerl::Util;
  
  # e.g. PerlResponseHandler
  $callback = ModPerl::Util::current_callback;
  
  # exit w/o killing the interpreter
  ModPerl::Util::exit();
  
  # untaint a string (do not use it! see the doc)
  ModPerl::Util::untaint($string);
  
  # removes a stash (.so, %INC{$stash}, etc.) as best as it can
  ModPerl::Util::unload_package($stash);
  
  # current perl's address (0x92ac760 or 0x0 under non-threaded perl)
  ModPerl::Util::current_perl_id();</code></pre><h2>Description</h2>
<p>&quot;ModPerl::Util&quot; provides mod_perl utilities API.</p> <h2>API</h2>
<p>&quot;ModPerl::Util&quot; provides the following functions and/or methods:</p> <h3>&quot;current_callback&quot;</h3>
<p>Returns the currently running callback name, e.g. 'PerlResponseHandler'.</p>

<pre>  $callback = ModPerl::Util::current_callback();
</pre>
<dl> 
<dt>ret: $callback ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;current_perl_id&quot;</h3>
<p>Return the memory address of the perl interpreter</p>

<pre>  $perl_id = ModPerl::Util::current_perl_id();
</pre>
<dl> 
<dt>ret: $perl_id ( string )</dt> 
<dd>Under threaded perl returns something like: 0x92ac760 <p>Under non-thread perl returns 0x0</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Mainly useful for debugging applications running under threaded-perl.</p> <h3>&quot;exit&quot;</h3>
<p>Terminate the request, but not the current process (or not the current Perl interpreter with threaded mpms).</p>

<pre>  ModPerl::Util::exit($status);
</pre>
<dl> 
<dt>opt arg1: $status ( integer )</dt> 
<dd>The exit status, which as of this writing is ignored. (it's accepted to be compatible with the core &quot;exit&quot; function.)</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Normally you will use the plain exit() in your code. You don't need to use &quot;ModPerl::Util::exit&quot; explicitly, since mod_perl overrides exit() by setting &quot;CORE::GLOBAL::exit&quot; to &quot;ModPerl::Util::exit&quot;. Only if you redefine &quot;CORE::GLOBAL::exit&quot; once mod_perl is running, you may want to use this function.</p>
<p>The original exit() is still available via CORE::exit().</p>
<p>&quot;ModPerl::Util::exit&quot; is implemented as a special die() call, therefore if you call it inside &quot;eval BLOCK&quot; or &quot;eval &quot;STRING&quot;&quot;, while an exception is being thrown, it is caught by &quot;eval&quot;. For example:</p>

<pre>  exit;
  print &quot;Still running&quot;;
</pre>
<p>will not print anything. But:</p>

<pre>  eval {
     exit;
  }
  print &quot;Still running&quot;;
</pre>
<p>will print <i>Still running</i>. So you either need to check whether the exception is specific to &quot;exit&quot; and call exit() again:</p>

<pre>  use ModPerl::Const -compile =&gt; 'EXIT';
  eval {
     exit;
  }
  exit if $@ &amp;&amp; ref $@ eq 'APR::Error' &amp;&amp; $@ == ModPerl::EXIT;
  print &quot;Still running&quot;;
</pre>
<p>or use CORE::exit():</p>

<pre>  eval {
     CORE::exit;
  }
  print &quot;Still running&quot;;
</pre>
<p>and nothing will be printed. The problem with the latter is the current process (or a Perl Interpreter) will be killed; something that you really want to avoid under mod_perl.</p> <h3>&quot;unload_package&quot;</h3>
<p>Unloads a stash from the current Perl interpreter in the safest way possible.</p>

<pre>  ModPerl::Util::unload_package($stash);
</pre>
<dl> 
<dt>arg1: $stash ( string )</dt> 
<dd>The Perl stash to unload. e.g. &quot;MyApache2::MyData&quot;.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Unloading a Perl stash (package) is a complicated business. This function tries very hard to do the right thing. After calling this function, it should be safe to use() a new version of the module that loads the wiped package.</p>
<p>References to stash elements (functions, variables, etc.) taken from outside the unloaded package will still be valid.</p>
<p>This function may wipe off things loaded by other modules, if the latter have inserted things into the $stash it was told to unload.</p>
<p>If a stash had a corresponding XS shared object (.so) loaded it will be unloaded as well.</p>
<p>If the stash had a corresponding entry in %INC, it will be removed from there.</p>
<p>unload_package() takes care to leave sub-stashes intact while deleting the requested stash. So for example if &quot;CGI&quot; and &quot;CGI::Carp&quot; are loaded, calling unload_package('CGI') won't affect &quot;CGI::Carp&quot;.</p> <h3>&quot;untaint&quot;</h3>
<p>Untaint the variable, by turning its tainted SV flag off (used internally).</p>

<pre>  ModPerl::Util::untaint($tainted_var);
</pre>
<dl> 
<dt>arg1: $tainted_var (scalar)</dt> 
 
<dt>ret: no return value</dt> 
<dd>$tainted_var is untainted.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Do not use this function unless you know what you are doing. To learn how to properly untaint variables refer to the <i>perlsec</i> manpage.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
