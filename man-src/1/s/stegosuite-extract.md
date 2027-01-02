---
title: "stegosuite-extract(1)"
name: "stegosuite-extract"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stegosuite-extract/"
description: "stegosuite-extract – Extracts data from image"
---

<p>stegosuite-extract – Extracts data from image</p> <h2>SYNOPSIS</h2>
<pre><code>stegosuite extract [-d] (-k=&lt;key&gt; | --keyfile=&lt;keyfile&gt;) &lt;image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command extracts data from an image file using the provided key. It will only work, if stegosuite was used to embed data into the image file and if the key is identical to the one used during embedding.</p> <h2>OPTIONS</h2>
<p><b>-k</b>, <b>--key</b>=<i>&lt;key&gt;</i></p>
<p>The secret key used for encryption and hiding.</p>
<p><b>--keyfile</b>=<i>&lt;keyfile&gt;</i></p>
<p>Path to a file which contains the secret key. Reads its first line.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Shows debug information.</p> <h2>ARGUMENTS</h2>
<p><i>&lt;image&gt;</i></p>
<p>Path to the image file to process.</p> <h2>EXAMPLE</h2>
<p><b>stegosuite extract</b> -k <i>my_secret_key</i> /path/to/image_file.png</p> <h2>EXIT CODES:</h2>
<p><b>0</b></p>
<p>Successful program execution</p>
<p><b>1</b></p>
<p>Internal software error: An exception occurred when invoking the business logic of this command.</p>
<p><b>2</b></p>
<p>Usage error: User input for the command was incorrect, e.g., the wrong number of arguments.</p>
