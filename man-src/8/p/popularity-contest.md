---
title: "popularity-contest(8)"
name: "popularity-contest"
section: "8"
letter: "p"
url: "/docs/linux/man/8-popularity-contest/"
description: "popularity-contest – list the most popular Debian packages"
---

<p>popularity-contest – list the most popular Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>popularity-contest</code></pre><h2>DESCRIPTION</h2>
<p>The <b>popularity-contest</b> command gathers information about Debian packages installed on the system, and prints the name of the most recently used executable program in that package as well as its last-accessed time (atime) and last-attribute-changed time (ctime) to stdout.</p>
<p>When aggregated with the output of <b>popularity-contest</b> from many other systems, this information is valuable because it can be used to determine which Debian packages are commonly installed, used, or installed and never used. This helps Debian maintainers make decisions such as which packages should be installed by default on new systems.</p>
<p>The resulting statistic is available from the project home page <b>https://popcon.debian.org/</b>.</p>
<p>Normally, <b>popularity-contest</b> is run from a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job, <b>/etc/cron.daily/popularity-contest</b>, which automatically submits the results to Debian package maintainers (only once a week) according to the settings in <b>/etc/popularity-contest.conf</b> and <b>/usr/share/popularity-contest/default.conf</b>.</p> <h2>SEE ALSO</h2>
<p>The popularity-contest FAQ at <b>/usr/share/doc/popularity-contest/FAQ</b> <b><a href="/docs/linux/man/8-popcon-largest-unused/">popcon-largest-unused</a></b>(8), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)</p>
<p>Additional documentation is in <b>/usr/share/doc/popularity-contest/</b>.</p> <h2>AUTHOR</h2>
<p>Avery Pennarun, now maintained by the Popularity Contest Developers &lt;debian-popcon@lists.debian.org&gt;</p>
