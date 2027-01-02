---
title: "Sys::Info::Helper(3)"
name: "sys-info-helper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-helper/"
description: "Sys::Info::Driver::<%ID%> – <%ID%> driver for Sys::Info"
---

<p>Sys::Info::Driver::&lt;%ID%&gt;::Device – Base class for &lt;%ID%&gt; device drivers</p> <h2>SYNOPSIS</h2>
<pre><code>    use parent qw( Sys::Info::Driver::&lt;%ID%&gt;::Device );</code></pre><h2>DESCRIPTION</h2>
<p>Base class for &lt;%ID%&gt; device drivers.</p> <h2>NAME</h2>
<p>Sys::Info::Driver::&lt;%ID%&gt; - &lt;%ID%&gt; driver for Sys::Info</p> <h2>SYNOPSIS</h2>
<pre>    use Sys::Info::Driver::&lt;%ID%&gt;;
</pre> <h2>DESCRIPTION</h2>
<p>This is the main module in the &quot;&lt;%ID%&quot;&gt; driver collection.</p> <h2>NAME</h2>
<p>Sys::Info::Driver::&lt;%ID%&gt;::Device::CPU - &lt;%ID%&gt; CPU Device Driver</p> <h2>SYNOPSIS</h2>
<p>-</p> <h2>DESCRIPTION</h2>
<p>Identifies the CPU.</p> <h2>METHODS</h2> <h3>identify</h3>
<p>See identify in Sys::Info::Device::CPU.</p> <h3>load</h3>
<p>See load in Sys::Info::Device::CPU.</p> <h3>bitness</h3>
<p>See bitness in Sys::Info::Device::CPU.</p> <h2>SEE ALSO</h2>
<p>Sys::Info, Sys::Info::Device::CPU.</p> <h2>NAME</h2>
<p>Sys::Info::Driver::&lt;%ID%&gt;::OS - &lt;%ID%&gt; backend</p> <h2>SYNOPSIS</h2>
<p>-</p> <h2>DESCRIPTION</h2>
<p>-</p> <h2>METHODS</h2>
<p>Please see Sys::Info::OS for definitions of these methods and more.</p> <h3>build</h3> <h3>domain_name</h3> <h3>edition</h3> <h3>fs</h3> <h3>is_root</h3> <h3>login_name</h3> <h3>logon_server</h3> <h3>meta</h3> <h3>name</h3> <h3>node_name</h3> <h3>tick_count</h3> <h3>tz</h3> <h3>uptime</h3> <h3>version</h3> <h3>bitness</h3> <h2>SEE ALSO</h2>
<p>Sys::Info, Sys::Info::OS.</p> <h2>NAME</h2>
<p>Sys::Info::Helper</p> <h2>VERSION</h2>
<p>version 0.7810</p>   <h2>NAME</h2>
<p>Sys::Info::Helper - Helps to create new Sys::Info drivers.</p> <h2>METHODS</h2> <h3>new</h3> <h2>FUNCTIONS</h2> <h3>new_driver</h3> <h2>SEE ALSO</h2>
<p>Sys::Info.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
