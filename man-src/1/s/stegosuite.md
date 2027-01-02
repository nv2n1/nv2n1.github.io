---
title: "stegosuite(1)"
name: "stegosuite"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stegosuite/"
description: "stegosuite – Steganography tool to hide information in image files"
---

<p>stegosuite – Steganography tool to hide information in image files</p> <h2>SYNOPSIS</h2>
<pre><code>stegosuite [-hV] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>Stegosuite is a steganography tool to easily hide information in image files. It allows the embedding of text messages and multiple files of any type. In addition, the embedded data is encrypted using AES. Currently supported file types are BMP, GIF, JPG and PNG.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Show this help message and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version information and exit.</p> <h2>COMMANDS</h2>
<p><b>help</b></p>
<p>Displays help information about the specified command</p>
<p><b>gui</b></p>
<p>Starts the GUI</p>
<p><b>embed</b></p>
<p>Embeds data into image</p>
<p><b>extract</b></p>
<p>Extracts data from image</p>
<p><b>capacity</b></p>
<p>Shows the maximum amount of embeddable data</p> <h2>EXAMPLE</h2>
<p><b>stegosuite help embed</b></p>
<p>Displays help for <b>stegosuite embed</b></p> <h2>EXIT CODES:</h2>
<p><b>0</b></p>
<p>Successful program execution</p>
<p><b>1</b></p>
<p>Internal software error: an exception occurred when invoking the business logic of this command.</p>
<p><b>2</b></p>
<p>Usage error: user input for the command was incorrect, e.g., the wrong number of arguments</p>
