---
title: "Object::Pluggable::Constants(3)"
name: "object-pluggable-constants"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pluggable-constants/"
description: "Object::Pluggable::Constants – Importable constants for Object::Pluggable"
---

<p>Object::Pluggable::Constants – Importable constants for Object::Pluggable</p> <h2>SYNOPSIS</h2>
<pre><code> use Object::Pluggable::Constants qw(:ALL);</code></pre><h2>DESCRIPTION</h2>
<p>Object::Pluggable::Constants defines a number of constants that are required by the plugin system.</p> <h2>EXPORTS</h2> <h3>&quot;PLUGIN_EAT_NONE&quot;</h3>
<p>Value: 1</p>
<p>This means the event will continue to be processed by remaining plugins and finally, sent to interested sessions that registered for it.</p> <h3>&quot;PLUGIN_EAT_CLIENT&quot;</h3>
<p>Value: 2</p>
<p>This means the event will continue to be processed by remaining plugins but it will not be sent to any sessions that registered for it.</p> <h3>&quot;PLUGIN_EAT_PLUGIN&quot;</h3>
<p>Value: 3</p>
<p>This means the event will not be processed by remaining plugins, it will go straight to interested sessions.</p> <h3>&quot;PLUGIN_EAT_ALL&quot;</h3>
<p>Value: 4</p>
<p>This means the event will be completely discarded, no plugin or session will see it.</p> <h2>MAINTAINER</h2>
<p>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>SEE ALSO</h2>
<p>Object::Pluggable</p>
