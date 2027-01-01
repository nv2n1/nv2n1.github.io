---
title: "Devel::Cover::DB::Digests(3)"
name: "devel-cover-db-digests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-db-digests/"
description: "Devel::Cover::DB::Digests – store digests for Devel::Cover::DB"
---

<p>Devel::Cover::DB::Digests – store digests for Devel::Cover::DB</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Cover::DB::Digests;
 my $digests = Devel::Cover::DB::Digests-&gt;new(db =&gt; $DB);
 $digests-&gt;read;
 $digests-&gt;write;</code></pre><h2>DESCRIPTION</h2>
<p>This module stores digests for Devel::Cover::DB.</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
 Devel::Cover::DB
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre> my $digests = Devel::Cover::DB::Digests-&gt;new(db =&gt; $DB);
</pre>
<p>Constructs the digests object.</p> <h3>read</h3>
<pre> $digests-&gt;read;
</pre>
<p>Read the digests from the DB.</p> <h3>write</h3>
<pre> $digests-&gt;write;
</pre>
<p>Write the digests to the DB.</p> <h2>LICENCE</h2>
<p>Copyright 2011-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
