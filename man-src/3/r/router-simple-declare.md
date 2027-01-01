---
title: "Router::Simple::Declare(3)"
name: "router-simple-declare"
section: "3"
letter: "r"
url: "/docs/linux/man/3-router-simple-declare/"
description: "Router::Simple::Declare – declarative interface for Router::Simple"
---

<p>Router::Simple::Declare – declarative interface for Router::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>    use Router::Simple::Declare;
    my $router = router {
        connect '/{controller}/{action}/{id}';
        submapper('/account', {controller =&gt; 'Account'})
            -&gt;connect('/login', {action =&gt; 'login'})
            -&gt;connect('/logout', {action =&gt; 'logout'});
    };
    $router-&gt;match('/entry/show/3');</code></pre><h2>DESCRIPTION</h2>
<p>Easy way to declare router object.</p> <h2>USAGE</h2>
<p>look the SYNOPSIS.see Router::Simple for more details.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>router</dt> 
 
<dt>connect</dt> 
 
<dt>submapper</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Router::Simple</p>
