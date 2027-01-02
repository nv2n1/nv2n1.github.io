---
title: "Plucene::Store::OutputStream(3)"
name: "plucene-store-outputstream"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-store-outputstream/"
description: "Plucene::Store::OutputStream – a random-access output stream"
---

<p>Plucene::Store::OutputStream – a random-access output stream</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Store::InputStream</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract class for output to a file in a Directory. A random-access output stream. Used for all Plucene index output operations.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new Plucene::Store::OutputStream</p> <h3>clone</h3>
<p>Clone this</p> <h3>fh / read / seek / tell / getc / print / eof / close</h3>
<p>File operations</p> <h3>write_byte</h3>
<p>This will write a single byte.</p> <h3>write_int</h3>
<p>This will write an int as four bytes.</p> <h3>write_vint</h3>
<p>This will write an int in a variable length format.</p> <h3>write_long</h3>
<p>This will write a long as eight bytes.</p> <h3>write_vlong</h3>
<p>This will write a long in variable length format.</p> <h3>write_string</h3>
<p>This will write a string.</p>
