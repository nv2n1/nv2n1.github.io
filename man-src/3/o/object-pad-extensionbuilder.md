---
title: "Object::Pad::ExtensionBuilder(3)"
name: "object-pad-extensionbuilder"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-extensionbuilder/"
description: "\"Object::Pad::ExtensionBuilder\" – build-time support for extensions to \"Object::Pad\""
---

<p>&quot;Object::Pad::ExtensionBuilder&quot; – build-time support for extensions to &quot;Object::Pad&quot;</p> <h2>SYNOPSIS</h2>
<p>In Build.PL:</p><pre><code>   use Object::Pad::ExtensionBuilder;
   my $build = Module::Build-&gt;new)
      ...,
      configure_requires =&gt; {
         'Object::Pad::ExtensionBuilder' =&gt; 0,
      },
   );
   Object::Pad::ExtensionBuilder-&gt;extend_module_build( $build );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist authors writing XS modules that provide Object::Pad extensions. It prepares a Module::Build-using distribution to be able to compile it.</p> <h2>METHODS</h2> <h3>write_object_pad_h</h3>
<pre>   Object::Pad::ExtensionBuilder-&gt;write_object_pad_h;
</pre>
<p>This method no longer does anything <i>since version 0.810</i>.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = Object::Pad::ExtensionBuilder-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>object_pad.h</i> file.</p> <h3>extend_module_build</h3>
<pre>   Object::Pad::ExtensionBuilder-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
