---
title: "Plucene::Store::InputStream(3)"
name: "plucene-store-inputstream"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-store-inputstream/"
description: "Plucene::Store::InputStream – a random-access input stream"
---

<p>Plucene::Store::InputStream – a random-access input stream</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa IO::File</code></pre><h2>DESCRIPTION</h2>
<p>A random-access input stream.Used for all Plucene index input operations.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $inputstream = Plucene::Store::InputStream-&gt;new($file);
</pre>
<p>Create a new input stream.</p> <h3>fh / read / seek / tell / getc / print / eof / close</h3>
<p>File operations</p> <h3>clone</h3>
<p>This will return a clone of this stream.</p> <h3>read_byte</h3>
<p>This will read and return a single byte.</p> <h3>read_int</h3>
<p>This will read four bytes and return an integer.</p> <h3>read_vint</h3>
<p>This will read an integer stored in a variable-length format.</p> <h3>read_vlong</h3>
<p>This will read a long and stored in variable-length format</p> <h3>read_string</h3>
<p>This will read a string.</p> <h3>read_long</h3>
<p>This will read eight bytes and return a long.</p>
