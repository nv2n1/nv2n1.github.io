---
title: "Future::AsyncAwait::ExtensionBuilder(3)"
name: "future-asyncawait-extensionbuilder"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-asyncawait-extensionbuilder/"
description: "\"Future::AsyncAwait::ExtensionBuilder\" – build-time support for extensions to \"Future::AsyncAwait\""
---

<p>&quot;Future::AsyncAwait::ExtensionBuilder&quot; – build-time support for extensions to &quot;Future::AsyncAwait&quot;</p> <h2>SYNOPSIS</h2>
<p>In Build.PL:</p><pre><code>   use Future::AsyncAwait::ExtensionBuilder;
   my $build = Module::Build-&gt;new(
      ...,
      configure_requires =&gt; {
         ...
         'Future::AsyncAwait::ExtensionBuilder' =&gt; 0,
      }
   );
   Future::AsyncAwait::ExtensionBuilder-&gt;extend_module_build( $build );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist authors writing XS modules that provide extensions to Future::AsyncAwait. It prepares a Module::Build-using distribution to be able to make use of the &quot;Future::AsyncAwait&quot; extension API.</p> <h2>FUNCTIONS</h2> <h3>write_AsyncAwait_h</h3>
<pre>   Future::AsyncAwait::ExtensionBuilder-&gt;write_AsyncAwait_h;
</pre>
<p>This method no longer does anything <i>since version 0.67</i>.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = Future::AsyncAwait::ExtensionBuilder-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>AsyncAwait.h</i> file.</p> <h3>extend_module_build</h3>
<pre>   Future::AsyncAwait::ExtensionBuilder-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
