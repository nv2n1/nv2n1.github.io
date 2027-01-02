---
title: "HTML::Mason::Resolver(3)"
name: "html-mason-resolver"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-resolver/"
description: "HTML::Mason::Resolver – Component path resolver base class"
---

<p>HTML::Mason::Resolver – Component path resolver base class</p> <h2>SYNOPSIS</h2>
<pre><code>  # make a subclass and use it</code></pre><h2>DESCRIPTION</h2>
<p>The resolver is responsible for translating a component path like /foo/index.html into a component. By default, Mason expects components to be stored on the filesystem, and uses the HTML::Mason::Resolver::File class to get information on these components.</p>
<p>The HTML::Mason::Resolver provides a virtual parent class from which all resolver implementations should inherit.</p> <h2>Class::Container</h2>
<p>This class is used by most of the Mason object's to manage constructor parameters and has-a relationships with other objects.</p>
<p>See the documentation on this class for details on how to declare what parameters are valid for your subclass's constructor.</p>
<p>HTML::Mason::Resolver is a subclass of Class::Container so you do not need to subclass it yourself.</p> <h2>METHODS</h2>
<p>If you are interested in creating a resolver subclass, you must implement the following methods.</p>
<dl> 
<dt>new</dt> 
<dd>This method is optional. The new method included in this class is simply inherited from &quot;Class::Container&quot;. If you need something more complicated done in your new method you will need to override it in your subclass.</dd> 
<dt>get_info</dt> 
<dd>Takes three arguments: an absolute component path, a component root key, and a component root path. Returns a new HTML::Mason::ComponentSource object.</dd> 
<dt>glob_path</dt> 
<dd>Takes two arguments: a path glob pattern, something like &quot;/foo/*&quot; or &quot;/foo/*/bar&quot;, and a component root path. Returns a list of component paths for components which match this glob pattern. <p>For example, the filesystem resolver simply appends this pattern to the component root path and calls the Perl glob() function to find matching files on the filesystem.</p> </dd>
</dl> <h3>Using a Resolver with HTML::Mason::ApacheHandler</h3>
<p>If you are creating a new resolver that you intend to use with the HTML::Mason::ApacheHandler module, then you must implement the following method as well.</p>
<dl> 
<dt>apache_request_to_comp_path ($r, @comp_root_array)</dt> 
<dd>This method, given an Apache object and a list of component root pairs, should return a component path or undef if none exists. This method is used by the HTML::Mason::ApacheHandler class to translate web requests into component paths. You can omit this method if your resolver subclass will never be used in conjunction with HTML::Mason::ApacheHandler.</dd>
</dl>
