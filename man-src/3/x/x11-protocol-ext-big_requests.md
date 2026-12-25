---
title: "X11::Protocol::Ext::BIG_REQUESTS(3)"
name: "x11-protocol-ext-big_requests"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-big_requests/"
description: "X11::Protocol::Ext::BIG_REQUESTS – Perl module for the X11 protocol Big Requests extension"
---

<p>X11::Protocol::Ext::BIG_REQUESTS – Perl module for the X11 protocol Big Requests extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new($ENV{'DISPLAY'});
  $x-&gt;init_extension('BIG_REQUESTS') or die;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by the X11::Protocol module to participate in the 'Big Requests' extension to the X protocol. Once initialized, it transparently allows requests of more than 262140 (65535 * 4) bytes. The new maximum request length is available as &quot;$x-&gt;maximum_request_length&quot;.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>Big Requests Extension (X Consortium Standard)</i>.</p>
