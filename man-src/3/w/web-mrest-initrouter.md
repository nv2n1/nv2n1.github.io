---
title: "Web::MREST::InitRouter(3)"
name: "web-mrest-initrouter"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-initrouter/"
description: "Web::MREST::InitRouter – Routines for initializing our Path::Router instance"
---

<p>Web::MREST::InitRouter – Routines for initializing our Path::Router instance</p> <h2>SYNOPSIS</h2>
<p>Web::MREST uses Path::Router to match URIs to resources. All resources are packed into a single object. The singleton is exported as $router from this module and can be initialized by calling "init_router", which is also exported, with no arguments.</p><pre><code>    use Web::MREST::InitRouter qw( $router );
    ...
    Web::MREST::InitRouter::init_router() unless defined $router and $router-&gt;can( 'match' );</code></pre> <h2>EXPORTS</h2>
<p>This module provides the following exports:</p>
<dl> 
<dt>$router (Path::Router singleton)</dt> 
 
<dt>$resources (expanded resource definitions)</dt> 

</dl>
