---
title: "Tirex(3)"
name: "tirex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex/"
description: "Tirex – Tirex Tile Rendering System"
---

<p>Tirex – Tirex Tile Rendering System</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex;</code></pre><h2>DESCRIPTION</h2>
<p>There are only a few utility functions and config variables in the Tirex namespace.</p> <h2>METHODS</h2> <h3>Tirex::parse_msg($string)</h3>
<p>Parse a message with linefeed separated var=value assignments into a hash ref. Carriage returns are removed.</p> <h3>tirex::create_msg($msg)</h3>
<p>Create a message string with lines of the format key=value from a hash.</p> <h3>Tirex::print_msg($msg)</h3>
<p>Create a message string with lines of the format key=value from a hash. Each line has two leading spaces. For debugging output.</p> <h2>SEE ALSO</h2>
<p>Tirex::Backend, Tirex::Backend::Test, Tirex::Backend::WMS, Tirex::Config, Tirex::Job, Tirex::Manager::Bucket, Tirex::Manager::RenderingJobs, Tirex::Manager, Tirex::Map, Tirex::Message, Tirex::Metatile, Tirex::Metatiles::Range, Tirex::PrioQueue, Tirex::Queue, Tirex::Renderer, Tirex::Source, Tirex::Status, Tirex::Zoomrange, &lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p>
