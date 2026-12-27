---
title: "overloading(3)"
name: "overloading"
section: "3"
letter: "o"
url: "/docs/linux/man/3-overloading/"
description: "overloading – perl pragma to lexically control overloading"
---

<p>overloading – perl pragma to lexically control overloading</p> <h2>SYNOPSIS</h2>
<pre><code>    {
        no overloading;
        my $str = "$object"; # doesn't call stringification overload
    }
    # it's lexical, so this stringifies:
    warn "$object";
    # it can be enabled per op
    no overloading qw("");
    warn "$object";
    # and also reenabled
    use overloading;</code></pre><h2>DESCRIPTION</h2>
<p>This pragma allows you to lexically disable or enable overloading.</p>
<dl> 
<dt>&quot;no overloading&quot;</dt> 
<dd>Disables overloading entirely in the current lexical scope.</dd> 
<dt>&quot;no overloading @ops&quot;</dt> 
<dd>Disables only specific overloads in the current lexical scope.</dd> 
<dt>&quot;use overloading&quot;</dt> 
<dd>Reenables overloading in the current lexical scope.</dd> 
<dt>&quot;use overloading @ops&quot;</dt> 
<dd>Reenables overloading only for specific ops in the current lexical scope.</dd>
</dl>
