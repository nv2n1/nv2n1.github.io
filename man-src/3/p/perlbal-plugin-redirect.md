---
title: "Perlbal::Plugin::Redirect(3)"
name: "perlbal-plugin-redirect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-redirect/"
description: "Perlbal::Plugin::Redirect – Plugin to do redirecting in Perlbal land"
---

<p>Perlbal::Plugin::Redirect – Plugin to do redirecting in Perlbal land</p> <h2>SYNOPSIS</h2>
<pre><code>    LOAD redirect
    
    CREATE SERVICE redirector
        SET role = web_server
        SET plugins = redirect
        REDIRECT HOST example.com www.example.net
    ENABLE redirector</code></pre><h2>LIMITATIONS</h2>
<p>Right now this can only redirect at the hostname level. Also, it just assumes you want an http: URL.</p>
