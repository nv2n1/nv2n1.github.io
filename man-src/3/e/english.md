---
title: "English(3)"
name: "english"
section: "3"
letter: "e"
url: "/docs/linux/man/3-english/"
description: "English – use nice English (or awk) names for ugly punctuation variables"
---

<p>English – use nice English (or awk) names for ugly punctuation variables</p> <h2>SYNOPSIS</h2>
<pre><code>    use English;
    use English qw( -no_match_vars ) ;  # Avoids regex performance
                                        # penalty in perl 5.18 and
                                        # earlier
    ...
    if ($ERRNO =~ /denied/) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides aliases for the built-in variables whose names no one seems to like to read. Variables with side-effects which get triggered just by accessing them (like $0) will still be affected.</p>
<p>For those variables that have an <b>awk</b> version, both long and short English alternatives are provided. For example, the $/ variable can be referred to either $RS or $INPUT_RECORD_SEPARATOR if you are using the English module.</p>
<p>See perlvar for a complete list of these.</p> <h2>PERFORMANCE</h2>
<p>NOTE: This was fixed in perl 5.20. Mentioning these three variables no longer makes a speed difference. This section still applies if your code is to run on perl 5.18 or earlier.</p>
<p>This module can provoke sizeable inefficiencies for regular expressions, due to unfortunate implementation details. If performance matters in your application and you don't need $PREMATCH, $MATCH, or $POSTMATCH, try doing</p>

<pre>   use English qw( -no_match_vars ) ;
</pre>
<p>. <b>It is especially important to do this in modules to avoid penalizing</b> <b>all applications which use them.</b></p>
