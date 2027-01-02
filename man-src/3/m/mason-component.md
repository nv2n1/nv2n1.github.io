---
title: "Mason::Component(3)"
name: "mason-component"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-component/"
description: "Mason::Component – Mason Component base class"
---

<p>Mason::Component – Mason Component base class</p> <h2>DESCRIPTION</h2>
<p>Every Mason component corresponds to a unique class that inherits, directly or indirectly, from this base class.</p>
<p>A new instance of the component class is created whenever a component is called - whether via a top level request, &quot;&lt;&amp; &amp;&gt;&quot; tags, or an &lt;&lt; $m-&gt;comp &gt;&gt; call. A component instance is only valid for the Mason request in which it was created.</p>
<p>We leave this class as devoid of built-in methods as possible, allowing you to create methods in your own components without worrying about name clashes.</p> <h2>STRUCTURAL METHODS</h2>
<p>This is the standard call chain for the page component (the initial component of a request).</p>

<pre>    handle -&gt; render -&gt; wrap -&gt; main
</pre>
<p>In many cases only &quot;main&quot; will actually do anything.</p>
<dl> 
<dt>handle</dt> 
<dd>This is the top-most method called on the page component. Its job is to decide how to handle the request, e.g.</dd>
</dl> <ul> <li>throw an error (e.g. permission denied)</li> <li>take some action and redirect (e.g. if handling a form in a web environment)</li> <li>defer to another component via &quot;$m-&gt;go&quot;</li> <li>render the page</li>
</ul> <p>It should not output any content itself. By default, it simply calls render.</p> <dl> 
<dt>render</dt> 
<dd>This method is invoked from handle on the page component. Its job is to output the full content of the page. By default, it simply calls wrap.</dd> 
<dt>wrap</dt> 
<dd>This method is invoked from render on the page component. By convention, &quot;wrap&quot; is an augmented method, with each superclass calling the next subclass. This is useful for cascading templates in which the top-most superclass generates the surrounding content.  <pre>    &lt;%augment wrap&gt;
      &lt;h3&gt;Subtitle section&lt;/h3&gt;
      &lt;div class=&quot;main&quot;&gt;
        &lt;% inner() %&gt;
      &lt;/div&gt;
    &lt;/%augment&gt;
    </pre> <p>By default, &quot;wrap&quot; simply calls &quot;inner()&quot; to go to the next subclass, and then main at the bottom subclass.</p> <p>To override a component's parent wrapper, a component can define its own &quot;wrap&quot; using &quot;method&quot; instead of &quot;augment&quot;:</p>  <pre>    &lt;%method wrap&gt;
      &lt;h3&gt;Parent wrapper will be ignored&lt;/h3&gt;
      &lt;% inner() %&gt;
    &lt;/%method&gt;
    </pre> <p>To do no wrapping at all, call the component class method &quot;no_wrap&quot;:</p>  <pre>    &lt;%class&gt;
    CLASS-&gt;no_wrap;
    &lt;/%class&gt;
    </pre> </dd> 
<dt>main</dt> 
<dd>This method is invoked when a non-page component is called, and from the default wrap method as well. It consists of the code and output in the main part of the component that is not inside a &quot;&lt;%method&gt;&quot; or &quot;&lt;%class&gt;&quot; tag.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>no_wrap</dt> 
<dd>A convenience method that redefines render to call main instead of wrap, thus skipping any content wrapper inherited from parent.  <pre>    &lt;%class&gt;
    CLASS-&gt;no_wrap;
    &lt;/%class&gt;
    </pre> </dd> 
<dt>allow_path_info</dt> 
<dd>This method is called when the request path has a path_info portion, to determine whether the path_info is allowed. Default is false. See Mason::Manual::RequestDispatch.  <pre>    &lt;%class&gt;
    method allow_path_info { 1 }
    &lt;/%class&gt;
    </pre> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>args</dt> 
<dd>Returns the hashref of arguments passed to this component's constructor, e.g. the arguments passed in a component call.</dd> 
<dt>cmeta</dt> 
<dd>Returns the Mason::Component::ClassMeta object associated with this component class, containing information such as the component's path and source file.  <pre>    my $path = $self-&gt;cmeta-&gt;path;
    </pre> </dd> 
<dt>m</dt> 
<dd>Returns the current request. This is also available via $m inside Mason components.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
