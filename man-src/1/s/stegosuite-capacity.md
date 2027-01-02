---
title: "stegosuite-capacity(1)"
name: "stegosuite-capacity"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stegosuite-capacity/"
description: "stegosuite-capacity – Shows the maximum amount of embeddable data"
---

<p>stegosuite-capacity – Shows the maximum amount of embeddable data</p> <h2>SYNOPSIS</h2>
<pre><code>stegosuite capacity [-d] &lt;image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command shows the maximum amount of embeddable data of an image file. It depends on the size of the image (number of pixels) and its type.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--debug</b></p>
<p>Shows debug information.</p> <h2>ARGUMENTS</h2>
<p><i>&lt;image&gt;</i></p>
<p>Path to the image file to process.</p> <h2>EXIT CODES:</h2>
<p><b>0</b></p>
<p>Successful program execution</p>
<p><b>1</b></p>
<p>Internal software error: An exception occurred when invoking the business logic of this command.</p>
<p><b>2</b></p>
<p>Usage error: User input for the command was incorrect, e.g., the wrong number of arguments.</p>
