---
title: "perlver-fast(1)"
name: "perlver-fast"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlver-fast/"
description: "perlver-fast – Minimum perl version detector"
---

<p>perlver-fast – Minimum perl version detector</p> <h2>SYNOPSIS</h2>
<p>reports minimum version and minimum syntax version. Adding "-c" tries to add detailed information.</p><p>Analyze from file list</p><pre><code>    $ perlver-fast lib/Acme/Kensiro.pm t/00.load.t
    lib/Acme/Kensiro.pm: 5.008001 / 5.006
    t/00.load.t: 5.006 / 5.006</code></pre><p>Analyze from STDIN</p><pre><code>    $ perlver-fast &lt; lib/Acme/Kensiro.pm
    STDIN: 5.008001 / 5.006</code></pre><p>Analyze from expression</p><pre><code>    $ perlver-fast -e '$a //= 42'
    -e: 5.010 / 5.010
    $ perlver-fast -v -e '$a //= 42'
    -e: 5.010 / 5.010
    5.010      //= operator
    $ perlver-fast -e 'use 5.24.1; $a //= 42'
    -e: 5.24 / 5.010</code></pre>
