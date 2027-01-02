---
title: "HTML::Mason::Compiler::ToObject(3)"
name: "html-mason-compiler-toobject"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-compiler-toobject/"
description: "HTML::Mason::Compiler::ToObject – A Compiler subclass that generates Mason object code"
---

<p>HTML::Mason::Compiler::ToObject – A Compiler subclass that generates Mason object code</p> <h2>SYNOPSIS</h2>
<pre><code>  my $compiler = HTML::Mason::Compiler::ToObject-&gt;new;
  my $object_code =
      $compiler-&gt;compile( comp_source =&gt; $source,
                          name        =&gt; $comp_name,
                          comp_path   =&gt; $comp_path,
                        );</code></pre><h2>DESCRIPTION</h2>
<p>This Compiler subclass generates Mason object code (Perl code). It is the default Compiler class used by Mason.</p> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<p>All of these parameters are optional.</p>
<dl> 
<dt>comp_class</dt> 
<dd>The class into which component objects are blessed. This defaults to HTML::Mason::Component.</dd> 
<dt>subcomp_class</dt> 
<dd>The class into which subcomponent objects are blessed. This defaults to HTML::Mason::Component::Subcomponent.</dd> 
<dt>in_package</dt> 
<dd>This is the package in which a component's code is executed. For historical reasons, this defaults to &quot;HTML::Mason::Commands&quot;.</dd> 
<dt>preamble</dt> 
<dd>Text given for this parameter is placed at the beginning of each component, but after the execution of any &quot;&lt;%once&gt;&quot; block. See also postamble. The request will be available as $m in preamble code.</dd> 
<dt>postamble</dt> 
<dd>Text given for this parameter is placed at the end of each component. See also preamble. The request will be available as $m in postamble code.</dd> 
<dt>use_strict</dt> 
<dd>True or false, default is true. Indicates whether or not a given component should &quot;use strict&quot;.</dd> 
<dt>use_warnings</dt> 
<dd>True or false, default is false. Indicates whether or not a given component should &quot;use warnings&quot;.</dd> 
<dt>named_component_subs</dt> 
<dd>When compiling a component, use uniquely named subroutines for the a component's body, subcomponents, and methods. Doing this allows you to effectively profile Mason components. Without this, all components simply show up as __ANON__ or something similar in the profiler.</dd> 
<dt>define_args_hash</dt> 
<dd>One of &quot;always&quot;, &quot;auto&quot;, or &quot;never&quot;. This determines whether or not an %ARGS hash is created in components. If it is set to &quot;always&quot;, one is always defined. If set to &quot;never&quot;, it is never defined. <p>The default, &quot;auto&quot;, will cause the hash to be defined only if some part of the component contains the string &quot;ARGS&quot;. This is somewhat crude, and may result in some false positives, but this is preferable to false negatives.</p> <p>Not defining the args hash means that we can avoid copying component arguments, which can save memory and slightly improve execution speed.</p> </dd>
</dl> <h2>ACCESSOR METHODS</h2>
<p>All of the above properties have read-only accessor methods of the same name. You cannot change any property of a compiler after it has been created (but you can create multiple compilers with different properties).</p> <h2>METHODS</h2>
<p>This class is primarily meant to be used by the Interpreter object, and as such has a very limited public API.</p>
<dl> 
<dt>compile(...)</dt> 
<dd>This method will take component source and return the compiled object code for that source. See &quot;compile(...)&quot; in HTML::Mason::Compiler for details on this method. <p>This subclass also accepts a &quot;comp_class&quot; parameter, allowing you to override the class into which the component is compiled.</p> </dd>
</dl>
