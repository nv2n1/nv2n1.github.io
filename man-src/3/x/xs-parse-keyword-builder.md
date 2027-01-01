---
title: "XS::Parse::Keyword::Builder(3)"
name: "xs-parse-keyword-builder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-parse-keyword-builder/"
description: "\"XS::Parse::Keyword::Builder\" – build-time support for \"XS::Parse::Keyword\""
---

<p>&quot;XS::Parse::Keyword::Builder&quot; – build-time support for &quot;XS::Parse::Keyword&quot;</p> <h2>SYNOPSIS</h2>
<p>In Build.PL:</p><pre><code>   use XS::Parse::Keyword::Builder;
   my $build = Module::Build-&gt;new(
      ...,
      configure_requires =&gt; {
         ...
         'XS::Parse::Keyword::Builder' =&gt; 0,
      }
   );
   XS::Parse::Keyword::Builder-&gt;extend_module_build( $build );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist authors writing XS modules that use XS::Parse::Keyword. It prepares a Module::Build-using distribution to be able to make use of &quot;XS::Parse::Keyword&quot;.</p> <h2>FUNCTIONS</h2> <h3>write_XSParseKeyword_h</h3>
<pre>   XS::Parse::Keyword::Builder-&gt;write_XSParseKeyword_h;
</pre>
<p>This method no longer does anything <i>since version 0.43</i>.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = XS::Parse::Keyword::Builder-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>XSParseKeyword.h</i> file.</p> <h3>extend_module_build</h3>
<pre>   XS::Parse::Keyword::Builder-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
