---
title: "ExtUtils::HasCompiler(3)"
name: "extutils-hascompiler"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-hascompiler/"
description: "ExtUtils::HasCompiler – Check for the presence of a compiler"
---

<p>ExtUtils::HasCompiler – Check for the presence of a compiler</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::HasCompiler 'can_compile_extension';
 if (can_compile_extension()) {
   ...
 }
 else {
   ...
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to check if the current system is capable of compiling, linking and loading an XS module.</p>
<p><b>Notice</b>: this is an early release, interface stability isn't guaranteed yet.</p> <h2>FUNCTIONS</h2> <h3>can_compile_loadable_object(%opts)</h3>
<p>This checks if the system can compile, link and load a perl loadable object. It may take the following options:</p>
<ul> <li>quiet <p>Do not output the executed compilation commands.</p> </li> <li>config <p>An ExtUtils::Config (compatible) object for configuration.</p> </li> <li>skip_load <p>This causes can_compile_loadable_object to not try to load the generated object. This defaults to true on a cross-compiling perl.</p> </li>
</ul> <h3>can_compile_static_library(%opts)</h3>
<p>This checks if the system can compile and link a perl static library. It does not check it it can compile a new perl with it. It may take the following options:</p>
<ul> <li>quiet <p>Do not output the executed compilation commands.</p> </li> <li>config <p>An ExtUtils::Config (compatible) object for configuration.</p> </li>
</ul> <h3>can_compile_extension(%opts)</h3>
<p>This will call either &quot;can_compile_loadable_object&quot;, or &quot;can_compile_static_library&quot;, depending on which is the default on your configuration. In addition to the arguments listed above, it can take one more optional argument:</p>
<dl> 
<dt>•</dt> 
<dd>linktype <p>This will force the linktype to be either static or dynamic. Dynamic compilation on a static perl won't work, but static libraries can be viable on a dynamic perl.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
