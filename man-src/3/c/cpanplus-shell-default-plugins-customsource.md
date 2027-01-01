---
title: "CPANPLUS::Shell::Default::Plugins::CustomSource(3)"
name: "cpanplus-shell-default-plugins-customsource"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell-default-plugins-customsource/"
description: "CPANPLUS::Shell::Default::Plugins::CustomSource – add custom sources to CPANPLUS"
---

<p>CPANPLUS::Shell::Default::Plugins::CustomSource – add custom sources to CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    ### elaborate help text
    CPAN Terminal&gt; /? cs
    ### add a new custom source
    CPAN Terminal&gt; /cs --add file:///path/to/releases
    ### list all your custom sources by
    CPAN Terminal&gt; /cs --list
    ### display the contents of a custom source by URI or ID
    CPAN Terminal&gt; /cs --contents file:///path/to/releases
    CPAN Terminal&gt; /cs --contents 1
    ### Update a custom source by URI or ID
    CPAN Terminal&gt; /cs --update file:///path/to/releases
    CPAN Terminal&gt; /cs --update 1
    ### Remove a custom source by URI or ID
    CPAN Terminal&gt; /cs --remove file:///path/to/releases
    CPAN Terminal&gt; /cs --remove 1
    ### Write an index file for a custom source, to share
    ### with 3rd parties or remote users
    CPAN Terminal&gt; /cs --write file:///path/to/releases
    ### Make sure to save your sources when adding/removing
    ### sources, so your changes are reflected in the cache:
    CPAN Terminal&gt; x</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;CPANPLUS::Shell::Default&quot; plugin that can add custom sources to your CPANPLUS installation. This is a wrapper around the &quot;custom module sources&quot; code as outlined in &quot;CUSTOM MODULE SOURCES&quot; in CPANPLUS::Backend.</p>
<p>This allows you to extend your index of available modules beyond what's available on &quot;CPAN&quot; with your own local distributions, or ones offered by third parties.</p>
