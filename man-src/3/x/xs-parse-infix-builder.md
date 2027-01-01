---
title: "XS::Parse::Infix::Builder(3)"
name: "xs-parse-infix-builder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-parse-infix-builder/"
description: "\"XS::Parse::Infix::Builder\" – build-time support for \"XS::Parse::Infix\""
---

<p>&quot;XS::Parse::Infix::Builder&quot; – build-time support for &quot;XS::Parse::Infix&quot;</p> <h2>SYNOPSIS</h2>
<p>In Build.PL:</p><pre><code>   use XS::Parse::Infix::Builder;
   my $build = Module::Build-&gt;new(
      ...,
      configure_requires =&gt; {
         ...
         'XS::Parse::Infix::Builder' =&gt; 0,
      }
   );
   XS::Parse::Infix::Builder-&gt;extend_module_build( $build );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist authors writing XS modules that use XS::Parse::Infix. It prepares a Module::Build-using distribution to be able to make use of &quot;XS::Parse::Infix&quot;.</p> <h2>FUNCTIONS</h2> <h3>write_XSParseInfix_h</h3>
<pre>   XS::Parse::Infix::Builder-&gt;write_XSParseInfix_h;
</pre>
<p>This method no longer does anything <i>since version 0.43</i>.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = XS::Parse::Infix::Builder-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>XSParseInfix.h</i> file.</p> <h3>extend_module_build</h3>
<pre>   XS::Parse::Infix::Builder-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
