---
title: "tirex-check-config(1)"
name: "tirex-check-config"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-check-config/"
description: "tirex-check-config – check Tirex config files"
---

<p>tirex-check-config – check Tirex config files</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-check-config [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Checks the Tirex config files and outputs errors and warnings. All lines beginning with 'X' are errors, all warnings begin with '!'.</p>
<p>Note that this program is intended to help the admin. It can't detect all errors.</p>
<p>Currently only the main config file is checked. Checking of renderer and map config should be added. Patches welcome!</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>tirex-check-config returns</p>
<dl> 
<dt>0 if the config looks ok</dt> 
 
<dt>1 if warnings were found</dt> 
 
<dt>2 if errors were found</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
