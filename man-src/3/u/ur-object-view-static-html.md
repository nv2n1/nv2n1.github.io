---
title: "UR::Object::View::Static::Html(3)"
name: "ur-object-view-static-html"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-static-html/"
description: "UR::Object::View::Static::Html – represent object state in HTML format"
---

<p>UR::Object::View::Static::Html – represent object state in HTML format</p> <h2>SYNOPSIS</h2>
<pre><code>package Genome::Sample::Set::View::Detail::Html;
class Genome::Sample::Set::View::Detail::Html {
is =&gt; 'UR::Object::View::Static::Html',
has_constant =&gt; [
toolkit =&gt; { value =&gt; 'html' },
perspective =&gt; { value =&gt; 'detail' }
] };</code></pre><h2>DESCRIPTION</h2>
<p>The current default HTML class creates HTML by getting XML and applying XSL. This class, on the other hand, displays some static html</p> <h2>SEE ALSO</h2>
<p>UR::Object::View::Default::Html, UR::Object::View::Default::Text, UR::Object::View, UR::Object::View::Toolkit::XML, UR::Object::View::Toolkit::Text, UR::Object</p>
