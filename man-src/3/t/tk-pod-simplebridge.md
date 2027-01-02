---
title: "Tk::Pod::SimpleBridge(3)"
name: "tk-pod-simplebridge"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-simplebridge/"
description: "Tk::Pod::SimpleBridge – render Pod::Simple events to a Tk::Pod window"
---

<p>Tk::Pod::SimpleBridge -- render Pod::Simple events to a Tk::Pod window</p> <h2>SYNOPSIS</h2>
<pre><code>  [
    This is a class internal to Tk::Pod.
    No user-serviceable parts inside.
  ]</code></pre><h2>DESCRIPTION</h2>
<p>This class contains methods that Tk::Pod (specifically Tk::Pod::Text) uses to render a pod page's text into its window. It uses Pod::Simple (specifically Pod::Simple::PullParser) to do the parsing.</p>
<p>Tk::Pod used to use Tk::Parse (a snapshot of an old old Pod-parser) to do the Pod-parsing. But it doesn't anymore -- it now uses Pod::Simple via this module.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &lt;<i>sburke@cpan.org</i>&gt;, with bits of Tk code cribbed from the old Tk::Pod::Text code that Nick Ing-Simmons &lt;<i>nick@ni-s.u-net.com</i>&gt; originally wrote.</p>
<p>Current maintainer is Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;.</p>
