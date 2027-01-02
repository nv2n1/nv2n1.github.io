---
title: "Parse::Dia::SQL::Const(3)"
name: "parse-dia-sql-const"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-const/"
description: "Parse::Dia::SQL::Const – Constants and lookup methods"
---

<p>Parse::Dia::SQL::Const – Constants and lookup methods</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL::Const;
    my $const = Parse::Dia::SQL::Const-&gt;new();
    my @rdbms = $const-&gt;get_rdbms();</code></pre><h2>DESCRIPTION</h2>
<p>This module contains constants and related lookup methods.</p> <h3>new</h3>
<p>The constructor. No arguments.</p> <h3>get_rdbms</h3>
<p>Return list of supported databases.</p> <h3>get_small_pack_gen_seq</h3>
<p>Return list with sequence for small packages processing.</p> <h3>get_class_name</h3>
<p>Database to class lookup. Used by Output-&gt;new.</p>
