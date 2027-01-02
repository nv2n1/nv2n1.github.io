---
title: "orcaxymon(1)"
name: "orcaxymon"
section: "1"
letter: "o"
url: "/docs/linux/man/1-orcaxymon/"
description: "orcaxymon – Xymon client utility to grab data from ORCA"
---

<p>orcaxymon – Xymon client utility to grab data from ORCA</p> <h2>SYNOPSIS</h2>
<pre><code>orcaxymon --orca=PREFIX [options]</code></pre><h2>NOTICE</h2>
<p>This utility is included in the client distribution for Xymon 4.2. However, the backend module to parse the data it sends it <b>NOT</b> included in Xymon 4.2. It is possible to use the generic Xymon NCV data handler in <i>xymond_rrd(8)</i> to process ORCA data, if you have an urgent need to do so.</p>
 <h2>DESCRIPTION</h2>
<p><b>orcaxymon</b> is an add-on tool for the Xymon client. It is used to grab data collected by the ORCA data collection tool (orcallator.se), and send it to the Xymon server in NCV format.</p>
<p>orcaxymon should run from the client <i>xymonlaunch(8)</i> utility, i.e. there must be an entry in the <i>clientlaunch.cfg(5)</i> file for orcaxymon.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--orca=PREFIX</dt> 
<dd>The filename prefix for the ORCA data log. Typically this is the directory for the ORCA logs, followed by &quot;orcallator&quot;. The actual filename for the ORCA logs include a timestamp and sequence number, e.g. &quot;orcallator-2006-06-20-000&quot;. This option is required.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(7), clientlaunch.cfg(5)</p>
