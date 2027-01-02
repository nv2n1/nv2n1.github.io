---
title: "Data::Checks::Builder(3)"
name: "data-checks-builder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-checks-builder/"
description: "\"Data::Checks::Builder\" – build-time support for \"Data::Checks\""
---

<p>&quot;Data::Checks::Builder&quot; – build-time support for &quot;Data::Checks&quot;</p> <h2>SYNOPSIS</h2>
<p>In Build.PL:</p><pre><code>   use Data::Checks::Builder;
   my $build = Module::Build-&gt;new(
      ...,
      configure_requires =&gt; {
         ...
         'Data::Checks::Builder' =&gt; 0,
      }
   );
   Data::Checks::Builder-&gt;extend_module_build( $build );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist authors writing XS modules that use Data::Checks. It prepares a Module::Build-using distribution to be able to make use of &quot;Data::Checks&quot;.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = Data::Checks::Builder-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>DataChecks.h</i> file.</p> <h3>extend_module_build</h3>
<pre>   Data::Checks::Builder-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
