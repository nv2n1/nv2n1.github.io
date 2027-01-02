---
title: "Pod::Abstract::Filter(3)"
name: "pod-abstract-filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-filter/"
description: "Pod::Abstract::Filter – Generic Pod-in to Pod-out filter."
---

<p>Pod::Abstract::Filter – Generic Pod-in to Pod-out filter.</p> <h2>DESCRIPTION</h2>
<p>This is a superclass for filter modules using Pod::Abstract. Subclasses should override the &quot;filter&quot; sub. Pod::Abstract::Filter classes in the Pod::Abstract::Filter namespace will be used by the &quot;paf&quot; utility.</p>
<p>To create a filter, you need to implement:</p>
<dl> 
<dt>filter</dt> 
<dd>Takes a Pod::Abstract::Node tree, and returns either another tree, or a string. If a string is returned, it will be re-parsed to be input to any following filter, or output directly if it is the last filter in the list. <p>It is recommended your filter method produce a Node tree if you are able to, as this will improve interoperability with other &quot;Pod::Abstract&quot; based software.</p> </dd> 
<dt>require_params</dt> 
<dd>If you want positional arguments following your filter in the style of:  <pre> paf find [thing] Pod::Abstract
    </pre> <p>then override require_params to list the named arguments that are to be accepted after the filter name.</p> </dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new filter with the specified arguments.</p> <h3>plugins_info</h3>
<pre> my $info = Pod::Abstract::Filter-&gt;plugins_info;
</pre>
<p>Gets information for each paf command/plugin.</p> <h3>require_params</h3>
<p>Override to return a list of parameters that must be provided. This will be accepted in order on the command line, unless they are first set using the &quot;-flag=xxx&quot; notation.</p> <h3>param</h3>
<p>Get the named param. Read only.</p> <h3>filter</h3>
<p>Stub method. Does nothing, just returns the original tree.</p> <h3>run</h3>
<p>Run the filter. If $arg is a string, it will be parsed first. Otherwise, the Abstract tree will be used. Returns either a string or an abstract tree (which may be the original tree, modified).</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
