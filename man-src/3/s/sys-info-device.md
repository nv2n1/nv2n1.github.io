---
title: "Sys::Info::Device(3)"
name: "sys-info-device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-device/"
description: "Sys::Info::Device – Information about devices"
---

<p>Sys::Info::Device</p> <h2>VERSION</h2>
<p>version 0.7810</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Info;
    my $info      = Sys::Info-&gt;new;
    my $device    = $info-&gt;device( $device_id );
    my @available = $info-&gt;device('available');</code></pre><p>or</p><pre><code>    use Sys::Info::Device;
    my $device    = Sys::Info::Device-&gt;new( $device_id );
    my @available = Sys::Info::Device-&gt;new('available');</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface to the available devices such as the &quot;CPU&quot;.</p> <h2>NAME</h2>
<p>Sys::Info::Device - Information about devices</p> <h2>METHODS</h2> <h3>new DEVICE_ID</h3>
<p>Returns an object to the related device or dies if &quot;DEVICE_ID&quot; is bogus or false.</p>
<p>If &quot;DEVICE_ID&quot; has the value of &quot;available&quot;, then the names of the available devices will be returned.</p> <h2>SEE ALSO</h2>
<p>Sys::Info::Device::CPU, Sys::Info.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
