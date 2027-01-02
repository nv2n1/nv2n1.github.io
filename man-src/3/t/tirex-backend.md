---
title: "Tirex::Backend(3)"
name: "tirex-backend"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-backend/"
description: "Tirex::Backend – Generic Tirex rendering backend"
---

<p>Tirex::Backend – Generic Tirex rendering backend</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Backend::Test;
 my $backend = Tirex::Backend::Test-&gt;new();
 $backend-&gt;main();</code></pre><h2>DESCRIPTION</h2>
<p>This is a parent class for rendering backends written in Perl. To use it create a subclass (such as Tirex::Backend::Test).</p> <h2>METHODS</h2> <h3>Tirex::Backend-&gt;new($name)</h3>
<p>This class should not be instantiated. Create instances of a subclass instead.</p> <h3>$backend-&gt;check_map_config($map)</h3>
<p>Check a map config for this backend for syntactic and other validity. Should croak if it fails.</p>
<p>Overwrite this in the subclass.</p> <h3>$backend-&gt;set_status('text')</h3>
<p>Set status text which is shown on the ps output.</p> <h3>$backend-&gt;<b>main()</b></h3>
<p>Core backend method. Call this directly after creating a subclass with <b>new()</b>. It will parse the config file(s), set everything up and then wait for rendering requests and fulfill them by calling <b>create_metatile()</b>.</p> <h3>$backend-&gt;create_metatile($map, $metatile)</h3>
<p>Create a metatile.</p>
<p>This method has to be overwritten in subclasses.</p> <h3>$backend-&gt;write_metatile($image, $filename, $metatile)</h3>
<p>Takes a single image the size of a metatile, cuts it into tiles and then re-assembles those tiles into a metatile and write it to disk.</p> <h3>$backend-&gt;create_error_image($map, $metatile)</h3>
<p>Create an error image in case a renderer didn't work. The error image is a black/yellow checkerboard pattern.</p>
<p>This method can be overwritten in subclasses.</p>
