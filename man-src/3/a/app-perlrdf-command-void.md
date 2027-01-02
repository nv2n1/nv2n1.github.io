---
title: "App::perlrdf::Command::Void(3)"
name: "app-perlrdf-command-void"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlrdf-command-void/"
description: "App::perlrdf::Command::Void – Generate VoID descriptions on the command line"
---

<p>App::perlrdf::Command::Void – Generate VoID descriptions on the command line</p> <h2>SYNOPSIS</h2>
<p>For full documentation, install App::perlrdf and go</p><pre><code>  perlrdf void</code></pre><p>Typical use might be</p><pre><code>  perlrdf store_load -Q=test.sqlite t/data/basic.ttl
  perlrdf void -Q test.sqlite --endpoint_urls http://example.org/sparql -o - 'http://example.org/void#dataset'</code></pre><h2>DESCRIPTION</h2>
<p>This module implements functionality so that VoID descriptions can be generated on the command line using perlrdf.</p> <h2>METHODS</h2> <h3>execute</h3>
<p>This module only implements one method, execute, which runs the generator.</p> <h2>FURTHER DOCUMENTATION</h2>
<p>Please see RDF::Generator::Void for further documentation.</p> <h2>AUTHORS AND COPYRIGHT</h2>
<p>Please see RDF::Generator::Void for information about authors and copyright for this module.</p>
