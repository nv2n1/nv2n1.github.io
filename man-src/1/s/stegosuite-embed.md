---
title: "stegosuite-embed(1)"
name: "stegosuite-embed"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stegosuite-embed/"
description: "stegosuite-embed – Embeds data into image"
---

<p>stegosuite-embed – Embeds data into image</p> <h2>SYNOPSIS</h2>
<pre><code>stegosuite embed [-d] (-k=&lt;key&gt; | --keyfile=&lt;keyfile&gt;) [-m=&lt;message&gt;] [-o=&lt;outputPath&gt;] [-f=&lt;file&gt;[,&lt;file&gt;...]]... &lt;image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command embeds data into an image file using the provided key as seed for randomization and encryption. It is possible to embed a text message and multiple files of any type, as long as the image has enough capacity to embed data. The capacity depends on the size of the image and its type. It can be checked with <b>stegosuite capacity</b>.</p> <h2>OPTIONS</h2>
<p><b>-k</b>, <b>--key</b>=<i>&lt;key&gt;</i></p>
<p>The secret key used for encryption and hiding.</p>
<p><b>--keyfile</b>=<i>&lt;keyfile&gt;</i></p>
<p>Path to a file which contains the secret key. Reads its first line.</p>
<p><b>-m</b>, <b>--message</b>=<i>&lt;message&gt;</i></p>
<p>The text message to be embedded into the image.</p>
<p><b>-f</b>, <b>--files</b>=<i>&lt;file&gt;</i>[,<i>&lt;file&gt;</i>...]</p>
<p>Paths to the files to be embedded into the image.</p>
<p><b>-o</b>, <b>--output</b>=<i>&lt;outputPath&gt;</i></p>
<p>Specifies path to the generated image file.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Shows debug information.</p> <h2>ARGUMENTS</h2>
<p><i>&lt;image&gt;</i></p>
<p>Path to the image file to process.</p> <h2>EXAMPLE</h2>
<p><b>stegosuite embed</b> -k <i>my_secret_key</i> -m <i>&quot;My_secret_message&quot;</i> /path/to/image_file.png</p> <h2>EXIT CODES:</h2>
<p><b>0</b></p>
<p>Successful program execution</p>
<p><b>1</b></p>
<p>Internal software error: An exception occurred when invoking the business logic of this command.</p>
<p><b>2</b></p>
<p>Usage error: User input for the command was incorrect, e.g., the wrong number of arguments.</p>
