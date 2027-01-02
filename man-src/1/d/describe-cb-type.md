---
title: "describe-cb-type(1)"
name: "describe-cb-type"
section: "1"
letter: "d"
url: "/docs/linux/man/1-describe-cb-type/"
description: "describe-cb-type – describe a Theme-D-Intr callback type"
---

<p>describe-cb-type – describe a Theme-D-Intr callback type</p> <h2>SYNOPSIS</h2>
<pre><code>describe-cb-type namespace callback [version]</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>describe-cb-type</b> computes the Theme-D target name and Theme-D procedure type of an introspected callback type. Argument <i>namespace</i> is the namespace of the type. Argument <i>callback</i> is the name of the callback type. Command <b>describe-cb-type</b> displays the Theme-D name and Theme-D procedure type of the callback type.</p>
 <h2>EXAMPLE</h2>
<p><b>describe-cb-type</b> <i>Gtk</i> <i>CustomMeasureFunc</i> <i>4.0</i></p> <h2>SEE ALSO</h2>
<p><b>generate-intr-interface</b>(1), <b>generate-intr-target-module</b>(1)</p>
