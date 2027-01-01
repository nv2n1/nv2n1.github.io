---
title: "rateup(1)"
name: "rateup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rateup/"
description: "rateup – tool to generate images for MRTG"
---

<p>rateup – tool to generate images for MRTG</p> <h2>SYNOPSIS</h2>
<p>rateup -f &lt;parameter file&gt;</p><p>rateup directory basename [sampletime] [t sampletime] [-(t)ransparent] [-(b)order] [u|a|g|h|m in out abs_max] [i/p file maxvi maxvo maxx maxy growright step bits]</p><h2>DESCRIPTION</h2>
<p>rateup is a fast add-on to the great MRTG Traffic monitor. It makes the database file updates much faster, and creates the graphic image files, ready for processing by PPMTOGIF. It also reduces memory requirements by a factor of 10, and increases the speed of updates by a factor of at least 10. This makes it feasible to run mrtg every 5 minutes.</p>
<p>rateup attempts to compensate for missed updates by repeating the last sample, and also tries to catch bad update times. The .log file stores real history every five minutes for 31 hours, then 'compresses' the history into 30 minute samples for a week, then 2-hour samples for 31 days, then daily samples for two years. This ensures that the log files don't grow in size.</p>
<p>The log files are a slightly different format, but convert.perl will fix that for you.</p> <h2>AUTHOR</h2>
<p>Dave Rand &lt;dlr@bungi.com&gt;, Tobias Oetiker &lt;tobi@oetiker.ch&gt;, Alexandre Steinberg &lt;steinberg@base.com.br&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1), <b><a href="/docs/linux/man/1-mrtg-reference/">mrtg-reference</a></b>(1), <b><a href="/docs/linux/man/1-mrtg-logfile/">mrtg-logfile</a></b>(1), <b>mrtg-traffic-sum</b>(1), <b><a href="/docs/linux/man/1-cfgmaker/">cfgmaker</a></b>(1), <b><a href="/docs/linux/man/1-indexmaker/">indexmaker</a></b>(1)</p>
