---
title: "Perlanet::Simple(3)"
name: "perlanet-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-simple/"
description: "Perlanet::Simple – a DWIM Perlanet"
---

<p>Perlanet::Simple – a DWIM Perlanet</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perlanet::Simple;
  my $perlanet = Perlanet::Simple-&gt;new_with_config(
    configfile =&gt; 'perlanet.yaml'
  );
  $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Perlanet provides the driving force behind all Perlanet applications, but it doesn't do a whole lot, which means you would normally have to write the functionality you require. However, in the motive of simplicity, Perlanet::Simple glues enough stuff together to allow you to get a very quick planet working out of the box.</p>
<p>Perlanet::Simple takes the standard Perlanet module, and adds support for caching, OPML feed generation, and Template rendering support. It will also attempt to clean each post using both HTML::Scrubber and HTML::Tidy.</p> <h3>Configuration</h3>
<p>Perlanet::Simple uses Perlanet::Trait::YAMLConfig to allow you to specify configuration through a file.</p> <h3>clean_html</h3>
<p>Some custom cleaning code to remove a nasty piece of BlogSpot HTML (and still running all other cleaning traits)</p>
