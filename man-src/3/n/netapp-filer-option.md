---
title: "NetApp::Filer::Option(3)"
name: "netapp-filer-option"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-filer-option/"
description: "NetApp::Filer::Option – OO Class for representing NetApp Filer options"
---

<p>NetApp::Filer::Option -- OO Class for representing NetApp Filer options</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    my $filer = NetApp::Filer-&gt;new({ ... });
    my @options         = $filer-&gt;get_options;
    my $options         = $filer-&gt;get_option( $name );
    $filer-&gt;set_option(
        name            =&gt; $name,
        value           =&gt; $value,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to encapsulate the NetApp Filer options.</p> <h2>METHODS</h2> <h3>get_name</h3>
<p>Returns the name of the option.</p> <h3>get_value</h3>
<p>Returns the value for the option.</p>
