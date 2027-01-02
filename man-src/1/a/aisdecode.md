---
title: "aisdecode(1)"
name: "aisdecode"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aisdecode/"
description: "aisdecode – Library for decoding maritime AIS messages"
---

<p>aisdecode – Library for decoding maritime AIS messages</p> <h2>SYNOPSIS</h2>
<pre><code>aisdecode [OPTIONS] &lt; INFILE.nmea &gt; OUTFILE.json</code></pre><h2>DESCRIPTION</h2> <h3>Available opptions:</h3>
<p><b>--gpsd</b> Use gpsd compatible output</p>
<p><b>--copy-tagblock-timestamp</b>=<i>False</i></p>
<p><b>--encoding</b>=<i>msgpack</i> Use msgpack encoding</p>
<p><b>--encoding</b>=<i>json</i> Use json encoding (default)</p>
<p><b>--keep_nmea</b> Include the raw nmea as a field in the decoded output</p>
<p><b>--verbose</b></p>
<p><b>--max_errors</b>=<i>NUM</i> Terminate if error rate is &gt; NUM%.</p>
<p><b>--allow_unknown</b></p>
<p><b>--ignore_tagblock_station</b></p>
<p><b>--treat_ab_equal</b></p>
<p><b>--pass_invalid_checksums</b></p>
<p><b>--allow_missing_timestamps</b></p>
<p><b>--uscg</b>=<i>False</i></p>
<p><b>--validate_checksum</b>=<i>False</i></p>
