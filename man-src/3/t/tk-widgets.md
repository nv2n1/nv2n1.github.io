---
title: "Tk::widgets(3)"
name: "tk-widgets"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-widgets/"
description: "Tk::widgets – preload widget classes"
---

<p>Tk::widgets – preload widget classes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::widgets qw(Button Label Frame);</code></pre><h2>DESCRIPTION</h2>
<p>Does a 'require Tk::Foo' for each 'Foo' in the list. May speed startup by avoiding AUTOLOADs.</p>
