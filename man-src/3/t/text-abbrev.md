---
title: "Text::Abbrev(3)"
name: "text-abbrev"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-abbrev/"
description: "Text::Abbrev – abbrev - create an abbreviation table from a list"
---

<p>Text::Abbrev – abbrev - create an abbreviation table from a list</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Abbrev;
    abbrev $hashref, LIST</code></pre><h2>DESCRIPTION</h2>
<p>Stores all unambiguous truncations of each element of LIST as keys in the associative array referenced by $hashref. The values are the original list elements.</p> <h2>EXAMPLE</h2>
<pre>    $hashref = abbrev qw(list edit send abort gripe);
    %hash = abbrev qw(list edit send abort gripe);
    abbrev $hashref, qw(list edit send abort gripe);
    abbrev(*hash, qw(list edit send abort gripe));
</pre>
