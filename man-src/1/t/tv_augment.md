---
title: "tv_augment(1)"
name: "tv_augment"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_augment/"
description: "tv_augment – Augment XMLTV listings files with automatic and user-defined rules."
---

<p>tv_augment – Augment XMLTV listings files with automatic and user-defined rules.</p> <h2>SYNOPSIS</h2>
<p>tv_augment [--rule &lt;file&gt;] [--config &lt;file&gt;] [--input &lt;file&gt;] [--output &lt;file&gt;] [--log &lt;file&gt;] [--nostats] [--debug &lt;level&gt;]</p><p>tv_augment [-r &lt;file&gt;] [-c &lt;file&gt;] [-i &lt;file&gt;] [-o &lt;file&gt;] [-l &lt;file&gt;] [-n] [-d &lt;level&gt;]</p><h2>DESCRIPTION</h2>
<p>Augment an XMLTV xml file by applying corrections (&quot;fixups&quot;) to programmes matching defined criteria (&quot;rules&quot;).</p>
<p>Two types of rules are actioned: (i) automatic, (ii) user-defined.</p>
<p>Automatic rules use pre-programmed input and output to modify the input programmes. E.g. removing a &quot;title&quot; where it is repeated in a &quot;sub-title&quot; (e.g. &quot;Horizon&quot; / &quot;Horizon: Star Wars&quot;), or trying to identify and extract series/episode numbers from the programme title, sub-title or description.</p>
<p>User-defined rules use the content of a &quot;rules&quot; file which allows programmes matching certain user-defined criteria to be corrected/enhanced with the user data supplied (e.g. adding/changing categories for all episodes of &quot;Horizon&quot;, or fixing misspellings in titles, etc.)</p>
<p>(see &quot;perldoc XMLTV::Augment&quot; for more details)</p>
<p><b>--input FILE</b> read from FILE rather than standard input.</p>
<p><b>--output FILE</b> write to FILE rather than standard output.</p>
<p><b>--rule FILE</b> file containing the user-defined rules.</p>
<p><b>--config FILE</b> configuration file containing a list of which rules you want to run.</p>
<p><b>--nostats</b> do not print the summary log of actions performed, or list of suggested fixups.</p>
<p><b>--log FILE</b> output the stats to this FILE.</p>
<p><b>--debug LEVEL</b> print debug info to STDERR (debug level &gt; 3 is not likely to be of much use (it generates a lot of output))</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5)</p> <h2>AUTHOR</h2>
<p>Geoff Westcott, honir.at.gmail.dot.com, Dec. 2014.</p>
