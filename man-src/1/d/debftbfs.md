---
title: "debftbfs(1)"
name: "debftbfs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debftbfs/"
description: "debftbfs – list packages that have FTBFS bugs filed"
---

<p>debftbfs – list packages that have FTBFS bugs filed</p> <h2>DESCRIPTION</h2>
<p>usage: debftbfs [-h] [-d] [-v]</p>
<dl> 
 
<dd>[--distribution {stable,testing,unstable,experimental}] [--source {auto,udd-mirror.d.n,udd.d.o,bugs.d.o}]</dd>
</dl>
<p>Query udd or bugs.debian.org for all source packages which currently have FTBFS bugs filed against them for a given distribution (default: unstable) in &quot;main&quot;. If the psql utility is installed, the data will be queried from udd-mirror.debian.net. Otherwise it will come from udd.debian.org. Querying the former is a bit faster but the data might be not 100% up to date. The result is a line-based list of source package names, their FTBFS bug and the bug title, separated by a space. Only bugs tagged 'ftbfs' and with a severity greater or equal to 'serious' are selected. The result is sorted by source package name, alphabetically ascending.</p>
<p>The three available data sources differ in how fast it is to retrieve the data, how up-to-date the data is and in the chosen heuristic to decide which ftbfs bugs affect which source package in a given distribution. The fastest two data sources are udd-mirror.debian.net and udd.debian.org with the former being around 20% faster than the latter but either finish in under a second. The former will be more outdated than the latter though at is is only a mirror. The slowest method is directly querying bugs.debian.org via its SOAP interface. While querying bugs.debian.org will retrieve the most up-to-date information, the heuristics chosen to decide whether a source package is affected by an ftbfs bug slightly differs to the heuristic used by udd. Differences mostly occur for bugs that were re-assigned to different source packages or have otherwise missing or incorrect metadata stored.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable output of debugging messages</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose output</dd> 
<dt><b>--distribution</b> {stable,testing,unstable,experimental}</dt> 
<dd>Pick the distribution affected by the FTBFS issue</dd> 
<dt><b>--source</b> {auto,udd-mirror.d.n,udd.d.o,bugs.d.o}</dt> 
<dd>Choose the UDD source between udd-mirror.debian.net, udd.debian.org and bugs.debian.org.</dd>
</dl>
