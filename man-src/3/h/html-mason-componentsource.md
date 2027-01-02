---
title: "HTML::Mason::ComponentSource(3)"
name: "html-mason-componentsource"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-componentsource/"
description: "HTML::Mason::ComponentSource – represents information about an component"
---

<p>HTML::Mason::ComponentSource – represents information about an component</p> <h2>SYNOPSIS</h2>
<pre><code>    my $info = $resolver-&gt;get_info($comp_path);</code></pre><h2>DESCRIPTION</h2>
<p>Mason uses the ComponentSource class to store information about a source component, one that has yet to be compiled.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>This method takes the following arguments:</dd>
</dl> <ul> <li>comp_path <p>The component's component path.</p> </li> <li>last_modified <p>This is the last modification time for the component, in Unix time (seconds since the epoch).</p> </li> <li>comp_id <p>This is a unique id for the component used to distinguish two components with the same name in different component roots.</p> <p>If your resolver does not support multiple component roots, this can simply be the same as the &quot;comp_path&quot; key or it can be any other id you wish.</p> <p>This value will be used when constructing filesystem paths so it needs to be something that works on different filesystems. If it contains forward slashes, these will be converted to the appropriate filesystem-specific path separator.</p> <p>In fact, we encourage you to make sure that your component ids have some forward slashes in them or also <b>all</b> of your generated object files will end up in a single directory, which could affect performance.</p> </li> <li>comp_class <p>The component class into which this particular component should be blessed when it is created. This must be a subclass of &quot;HTML::Mason::Component&quot;, which is the default.</p> </li> <li>friendly_name <p>This is used when displaying error messages related to the component, like parsing errors. This should be something that will help whoever sees the message identify the component. For example, for component stored on the filesystem, this should be the absolute path to the component.</p> </li> <li>source_callback <p>This is a subroutine reference which, when called, returns the component source.</p> <p>The reasoning behind using this parameter is that it helps avoid a profusion of tiny little &quot;HTML::Mason::ComponentSource&quot; subclasses that don't do very much.</p> </li> <li>extra <p>This optional parameter should be a hash reference. It is used to pass information from the resolver to the component class.</p> <p>This is needed since a &quot;HTML::Mason::Resolver&quot; subclass and a &quot;HTML::Mason::Component&quot; subclass can be rather tightly coupled, but they must communicate with each through the interpreter (this may change in the future).</p> </li>
</ul> 
<dl> 
<dt>comp_path</dt> 
 
<dt>last_modified</dt> 
 
<dt>comp_id</dt> 
 
<dt>comp_class</dt> 
 
<dt>friendly_name</dt> 
 
<dt>extra</dt> 
<dd>These are all simple accessors that return the value given to the constructor.</dd> 
<dt>comp_source</dt> 
<dd>Returns the source of the component.</dd> 
<dt>object_code ( compiler =&gt; $compiler )</dt> 
<dd>Given a compiler, this method returns the object code for the component.</dd>
</dl>
<p>HTML::Mason, HTML::Mason::Admin, HTML::Mason::Component</p>
