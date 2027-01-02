---
title: "Math::Calc::Units(3)"
name: "math-calc-units"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-calc-units/"
description: "Math::Calc::Units – Human-readable unit-aware calculator"
---

<p>Math::Calc::Units – Human-readable unit-aware calculator</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::Calc::Units qw(calc readable convert equal);
    print "It will take ".calc("10MB/(384Kbps)")." to download\n";
    my @alternative_descriptions = readable("10MB/(384Kbps)");
    print "A week is ".convert("1 week", "seconds")." long\n";
    if (equal("$rate bytes / sec", "1 MB/sec")) { ... };</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Math::Calc::Units&quot; is a simple calculator that keeps track of units. It currently handles combinations of byte sizes and duration only, although adding any other multiplicative types is easy. Any unknown type is treated as a unique user type (with some effort to map English plurals to their singular forms).</p>
<p>The primary intended use is via the &quot;ucalc&quot; script that prints out all of the &quot;readable&quot; variants of a value. For example, &quot;3 bytes&quot; will only produce &quot;3 byte&quot;, but &quot;3 byte / sec&quot; produces the original along with &quot;180 byte / minute&quot;, &quot;10.55 kilobyte / hour&quot;, etc.</p>
<p>The &quot;Math::Calc::Units&quot; interface only provides for string-based computations, which could result in a large loss of precision for some applications. If you need the exact result, you may pass in an extra parameter 'exact' to &quot;calc&quot; or &quot;convert&quot;, causing them to return a 2-element list containing the numerical result and a string describing the units of that result:</p>

<pre>    my ($value, $units) = convert(&quot;10MB/sec&quot;, &quot;GB/day&quot;);
</pre>
<p>(In scalar context, they just return the numeric value.)</p> <h3>Examples of use</h3>
<ul> <li>Estimate transmission rates (e.g., 10MB at 384 kilobit/sec)</li> <li>Estimate performance characteristics (e.g., disk I/O rates)</li> <li>Figure out how long something will take to complete</li>
</ul>
<p>I tend to work on performance-sensitive code that involves a lot of network and disk traffic, so I wrote this tool after I became very sick of constantly converting KB/sec to GB/day when trying to figure out how long a run is going to take, or what the theoretical maximum performance would be if we were 100% disk bound. Now I can't live without it.</p> <h3>Contraindications</h3>
<p>If you are just trying to convert from one unit to another, you'll probably be better off with &quot;Math::Units&quot; or &quot;Convert::Units&quot;. This module really only makes sense when you're converting to and from human-readable values.</p> <h2>AUTHOR</h2>
<p>Steve Fink &lt;sfink@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>ucalc, Math::Units, Convert::Units.</p>
