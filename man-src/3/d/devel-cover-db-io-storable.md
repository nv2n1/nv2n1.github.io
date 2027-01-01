---
title: "Devel::Cover::DB::IO::Storable(3)"
name: "devel-cover-db-io-storable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-db-io-storable/"
description: "Devel::Cover::DB::IO::Storable – Storable based IO routines for Devel::Cover::DB"
---

<p>Devel::Cover::DB::IO::Storable – Storable based IO routines for Devel::Cover::DB</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Cover::DB::IO::Storable;
 my $io = Devel::Cover::DB::IO::Storable-&gt;new;
 my $data = $io-&gt;read($file);
 $io-&gt;write($data, $file);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Storable based IO routines for Devel::Cover::DB.</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre> my $io = Devel::Cover::DB::IO::Storable-&gt;new;
</pre>
<p>Constructs the IO object.</p> <h3>read</h3>
<pre> my $data = $io-&gt;read($file);
</pre>
<p>Returns a perl data structure representing the data read from $file.</p> <h3>write</h3>
<pre> $io-&gt;write($data, $file);
</pre>
<p>Writes $data to $file in the format specified when creating $io.</p> <h2>LICENCE</h2>
<p>Copyright 2011-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
