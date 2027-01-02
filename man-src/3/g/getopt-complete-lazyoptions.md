---
title: "Getopt::Complete::LazyOptions(3)"
name: "getopt-complete-lazyoptions"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-complete-lazyoptions/"
description: "Getopt::Complete::LazyOptions – internal object used as a placeholder for unprocessed options"
---

<p>Getopt::Complete::LazyOptions – internal object used as a placeholder for unprocessed options</p> <h2>VERSION</h2>
<p>This document describes Getopt::Complete::LazyOptions 0.26.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Complete (
        "foo=n" =&gt; [11,22,33],
        "bar=s" =&gt; "f",
        "&gt;"     =&gt;  sub {
                        my $values = [];
                        # code to generate completions for this option here...
                        return $values;
                    }
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class is used internally by Getopt::Complete::Options.</p>
