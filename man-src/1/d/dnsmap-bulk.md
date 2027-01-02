---
title: "dnsmap-bulk(1)"
name: "dnsmap-bulk"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsmap-bulk/"
description: "dnsmap-bulk – mass scan using dnsmap"
---

<p><b>dnsmap-bulk </b>- mass scan using dnsmap <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dnsmap-bulk &lt;domains-file&gt; [results-path]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsmap-bulk</b> is used to bruteforce several target domains in bulk fashion. In other words, is possible get a list of domains from a file to scan multiple targets using dnsmap as backend.</p>
<p>WARNING: using <b>dnsmap-bulk</b>, dnsmap will always use the default options, i.e. built-in wordlist, delay = 10 ms, never ignoring IPs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>domain-file</b></dt> 
<dd>A file with domains to be scanned, one per line.</dd> 
<dt><b><i>results-path</i></b></dt> 
<dd>A path where the results will be saved. dnsmap will use the <b>-r</b> option to name files and will be created a file for each domain. This item is optional and if not supplied, dnsmap won't create files.</dd>
</dl> <h2>EXAMPLE</h2>
<p>For bruteforcing a list of target domains in a bulk fashion, saving all results inside a directory:</p>

<pre>    $ dnsmap-bulk domains.txt /tmp/results/
</pre> <h2>SEE ALSO</h2>
<p><b>dnsmap</b>(1)</p> <h2>AUTHOR</h2>
<p><b>dnsmap-bulk</b> was originally written by &quot;pagvac&quot; in 2006. Currently it is maintained by volunteers, inside dnsmap project, at https://github.com/resurrecting-open-source-projects/dnsmap/</p>
<p>This manpage was written by Joao Eriberto Mota Filho.</p>
