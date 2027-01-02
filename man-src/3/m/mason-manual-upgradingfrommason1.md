---
title: "Mason::Manual::UpgradingFromMason1(3)"
name: "mason-manual-upgradingfrommason1"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-upgradingfrommason1/"
description: "Mason::Manual::UpgradingFromMason1 – Summary of differences between Mason 1 and Mason 2"
---

<p>Mason::Manual::UpgradingFromMason1 – Summary of differences between Mason 1 and Mason 2</p> <h2>DESCRIPTION</h2>
<p>Mason 2.x comes ten years after Mason 1.0 (known as HTML::Mason) and twelve years after the original Mason release. It has been rearchitected and reimplemented from the ground up.</p>
<p>That said, the philosophy and core syntax are similar enough that it should still be recognizable and &quot;feel like Mason&quot; to existing users.</p>
<p>This manual attempts to summarize the differences between Mason 1 and 2, to help existing users decide if they are interested and, if so, migrate their projects.</p>
<p>There is currently no automated way to convert a Mason 1 to a Mason 2 site, but there hopefully will be someday. (Contributions welcome. :))</p> <h2>ARCHITECTURE</h2>
<ul> <li>In Mason 1, each component was an instance of a common Component class. In Mason 2, each component is its <i>own</i> Moose class, with a class name generated from the component path.</li> <li>The main component body - the content and the inline Perl sections - are placed into a &quot;main&quot; method.</li> <li>Calling a component (via &quot;&lt;&amp; &amp;&gt;&quot; or &quot;$m-&gt;comp&quot; ) entails creating a new instance of the component class, and calling its &quot;main&quot; method. Component call parameters are passed to the constructor and placed in attributes.</li>
</ul> <h2>MAJOR FEATURES</h2>
<ul> <li><b>Plugins</b> now utilize Moose roles and are much more powerful and flexible than in Mason 1. Some features that were (or would have been) in the core of Mason 1 are now in plugins. See Mason::Manual::Plugins.</li> <li><b>Web integration</b> in Mason 1 was centered around mod_perl and was part of the core. In Mason 2 all web integration has been split out into a companion web framework, Poet, which in turn uses PSGI to integrate with any server backend. You can also use Mason as the templating layer in popular web frameworks such as Catalyst and Dancer. There is no longer anything web-specific in the Mason core.</li> <li><b>Subcomponents</b> have been eliminated, replaced with class methods.</li> <li><b>Error processing/formatting</b> has been eliminated. Mason now simply throws fatal errors to the caller. In a Plack environment, Plack::Middleware::StackTrace will catch the error and format it nicely.</li> <li><b>Resolvers</b> and <b>Anonymous components</b> have been eliminated. Components need to be in files. If your components live in another data source, you could use FUSE &lt;http://fuse.sourceforge.net/&gt; or a custom plugin to keep a file hierarchy up to date with the data source.</li> <li><b>Caching</b> support has been simplified. &quot;$m-&gt;cache&quot; simply returns a CHI object with an appropriate namespace for the component.</li>
</ul> <h2>SYNTAX</h2>
<ul> <li>&quot;&lt;%once&gt;&quot; has been replaced with &quot;&lt;%class&gt;&quot;.</li> <li>&quot;&lt;%cleanup&gt;&quot; has been eliminated; it was not very useful anyway, since it was not guaranteed to run after an exception. You can use add_cleanup to add cleanup code for the end of the request, which is good enough in most cases, or you can add a &quot;DEMOLISH&quot; method to the component.</li> <li>Single blank lines between blocks are now removed, so you can space blocks out for readability without generating a ton of newlines.</li> <li>Whitespace is required after a %-line and around the expression in a &quot;&lt;% %&gt;&quot; tag. This improves readability and leaves open the possibility of additional syntax.</li> <li>&quot;&lt;%args&gt;&quot; and &quot;&lt;%shared&gt;&quot; are gone. Use Moose attributes instead.</li> <li>The &quot;&lt;%ARGS&gt;&quot; hash is gone, you can instead use &quot;$.args&quot; or &quot;$self-&gt;args&quot; to get all the parameters passed to a component.</li> <li>&quot;&lt;%method&gt;&quot; and &quot;&lt;%def&gt;&quot; have been replaced with just &quot;&lt;%method&gt;&quot;, which creates a true class method rather than a subcomponent.</li> <li>The &quot;&lt;%filter&gt;&quot; tag is now used to define filters, instead of automatically applying a filter to the current component.</li> <li>&quot;Components with content&quot; syntax has been eliminated; use the CompCall filter instead.</li> <li>&quot;Escape flags&quot; in substitution tags now utilize filters.</li>
</ul> <h2>MISC PARAMETER CHANGES</h2> <h3>Interp parameters</h3>
<ul> <li>&quot;buffer_preallocate_size&quot;, &quot;code_cache_max_size&quot; and &quot;use_object_files&quot; have been deemed unnecessary and eliminated.</li> <li>&quot;escape_flags&quot; has been eliminated; define filters instead.</li> <li>&quot;data_dir&quot; now defaults to a directory created with tempdir.</li> <li>&quot;preloads&quot; has been eliminated; this code does roughly the same:  <pre>    $interp-&gt;load($_) for (grep { /some_condition/ } $interp-&gt;all_paths);
    </pre> </li>
</ul> <h3>Request parameters</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;autoflush&quot; and &quot;max_recurse&quot; have been eliminated because they are too difficult to implement efficiently.</dd>
</dl> <h3>Compiler parameters</h3>
<ul> <li>&quot;preprocess&quot;, &quot;postprocess_perl&quot;, and &quot;postprocess_text&quot; have been eliminated; similar effects can be achieved with plugins targeting Mason::Compilation.</li> <li>&quot;default_escape_flags&quot; has been eliminated, but see Mason::Plugin::DefaultFilter for a third-party substitute.</li>
</ul> <h2>MISC METHOD CHANGES</h2> <h3>Interp methods</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;exec&quot; has been renamed to run.</dd>
</dl> <h3>Request methods</h3>
<ul> <li>&quot;cache_self&quot; has been eliminated; use the Cache filter instead.</li> <li>&quot;callers&quot;, &quot;caller&quot; and &quot;caller_args&quot; have been eliminated; now that component calls are simply method calls underneath, they are too difficult to implement efficiently.</li> <li>&quot;call_next&quot; has been replaced with Moose's &quot;inner&quot;.</li> <li>&quot;call_self&quot; has been eliminated; use filters instead.</li> <li>&quot;current_comp&quot; has been eliminated. Within a component, use $self; outside a component you can call current_comp_class, which will at least get you the class.</li> <li>&quot;dhandler_arg&quot; has been renamed to path_info.</li> <li>&quot;exec&quot; has been renamed to run.</li> <li>&quot;fetch_comp&quot; has been renamed to load.</li> <li>&quot;subexec&quot; has been replaced with visit and go.</li>
</ul> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
