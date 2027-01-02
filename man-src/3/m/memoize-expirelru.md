---
title: "Memoize::ExpireLRU(3)"
name: "memoize-expirelru"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoize-expirelru/"
description: "Memoize::ExpireLRU – Expiry plug-in for Memoize that adds LRU cache expiration"
---

<p>Memoize::ExpireLRU – Expiry plug-in for Memoize that adds LRU cache expiration</p> <h2>SYNOPSIS</h2>
<pre><code>    use Memoize;
    memoize('slow_function',
            TIE =&gt; [Memoize::ExpireLRU,
                    CACHESIZE =&gt; n,
                   ]);</code></pre><p>Note that one need not "use" this module. It will be found by the Memoize module.</p><p>The argument to "CACHESIZE" must be an integer. Normally, this is all that is needed. Additional options are available:</p><pre><code>        TUNECACHESIZE =&gt; m,
        INSTANCE      =&gt; 'descriptive_name',
        TIE           =&gt; '[DB_File, $filename, O_RDWR | O_CREATE, 0666]'</code></pre><h2>DESCRIPTION</h2>
<p>For the theory of Memoization, please see the Memoize module documentation. This module implements an expiry policy for Memoize that follows LRU semantics, that is, the last n results, where n is specified as the argument to the &quot;CACHESIZE&quot; parameter, will be cached.</p> <h2>PERFORMANCE TUNING</h2>
<p>It is often quite difficult to determine what size cache will give optimal results for a given function. To aid in determining this, ExpireLRU includes cache tuning support. Enabling this causes a definite performance hit, but it is often useful before code is released to production.</p>
<p>To enable cache tuning support, simply specify the optional &quot;TUNECACHESIZE&quot; parameter with a size greater than that of the &quot;CACHESIZE&quot; parameter.</p>
<p>When the program exits, a set of statistics will be printed to stderr. If multiple routines have been memoized, separate sets of statistics are printed for each routine. The default names are somewhat cryptic: this is the purpose of the &quot;INSTANCE&quot; parameter. The value of this parameter will be used as the identifier within the statistics report.</p> <h2>DIAGNOSTIC METHODS</h2>
<p>Two additional routines are available but not exported. Memoize::ExpireLRU::ShowStats returns a string identical to the statistics report printed to STDERR at the end of the program if test caches have been enabled; Memoize::ExpireLRU::DumpCache takes the instance name of a memoized function as a parameter, and returns a string describing the current state of that instance.</p> <h2>SEE ALSO</h2>
<p>Memoize</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Memoize-ExpireLRU&gt;</p> <h2>AUTHOR</h2>
<p>Brent B. Powers (B2Pi), Powers@B2Pi.com</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1999 by Brent B. Powers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
