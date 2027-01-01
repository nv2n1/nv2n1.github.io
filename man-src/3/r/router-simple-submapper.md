---
title: "Router::Simple::SubMapper(3)"
name: "router-simple-submapper"
section: "3"
letter: "r"
url: "/docs/linux/man/3-router-simple-submapper/"
description: "Router::Simple::SubMapper – submapper"
---

<p>Router::Simple::SubMapper – submapper</p> <h2>SYNOPSIS</h2>
<pre><code>    use Router::Simple;
    my $router = Router::Simple-&gt;new();
    my $s = $router-&gt;submapper('/entry/{id}', {controller =&gt; 'Entry'});
    $s-&gt;connect('/edit' =&gt; {action =&gt; 'edit'})
      -&gt;connect('/show' =&gt; {action =&gt; 'show'});</code></pre><h2>DESCRIPTION</h2>
<p>Router::Simple::SubMapper is sub-mapper for Router::Simple. This class provides shorthand to create routes, that have common parts.</p> <h2>METHODS</h2>
<dl> 
<dt>my $submapper = $router-&gt;submapper(%args);</dt> 
<dd>Do not call this method directly.You should create new instance from $router-&gt;submapper(%args).</dd> 
<dt>$submapper-&gt;connect(@args)</dt> 
<dd>This method creates new route to parent $router with @args and arguments of -&gt;<b>submapper()</b>. <p>This method returns $submapper itself for method-chain.</p> </dd> 
<dt>$submapper-&gt;submapper(%args)</dt> 
<dd><b>submapper()</b> can be called recursively to build nested routes. <p>This method returns $submapper itself for method-chain.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Router::Simple</p>
