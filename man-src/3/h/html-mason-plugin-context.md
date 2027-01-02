---
title: "HTML::Mason::Plugin::Context(3)"
name: "html-mason-plugin-context"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-plugin-context/"
description: "HTML::Mason::Plugin::Context – encapsulates arguments passed to plugin methods"
---

<p>HTML::Mason::Plugin::Context – encapsulates arguments passed to plugin methods</p> <h2>DESCRIPTION</h2>
<p>This file defines the minimalist context classes that are instantiated whenever a plugin hook is called. See HTML::Mason::Plugin for documentation about plugins.</p>
<p>For efficiency these objects have no <b>new()</b> method - they are created and blessed by hand inside HTML::Mason::Request just before they are used.</p>
