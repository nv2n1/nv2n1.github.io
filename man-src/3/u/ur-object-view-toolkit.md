---
title: "UR::Object::View::Toolkit(3)"
name: "ur-object-view-toolkit"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-toolkit/"
description: "UR::Object::View::Toolkit"
---

<p>UR::Object::View::Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>$v1 = $obj-&gt;create_view(toolkit =&gt; "gtk"); $v2 = $obj-&gt;create_view(toolkit =&gt; "tk");
is($v1-&gt;_toolkit_delegate, "UR::Object::View::Toolkit::Gtk"); is($v2-&gt;_toolkit_delegate, "UR::Object::View::Toolkit::Tk");</code></pre><h2>DESCRIPTION</h2>
<p>Each view delegates to one of these to interact with the toolkit environment</p>
