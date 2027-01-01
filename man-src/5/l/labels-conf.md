---
title: "labels.conf(5)"
name: "labels-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labels-conf/"
description: "labels.conf – Performance Co-Pilot labels configuration"
---

<p><b>labels.conf</b> - Performance Co-Pilot labels configuration</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/pcp/labels.conf</code></pre><h2>DESCRIPTION</h2>
<p>Several Performance Co-Pilot (PCP) tools and utilities support the use of metric labels. This functionality applied a hierarchical set of labels to each instance of every metric, as described in <b>pmLookupLabels</b>(3).</p>
<p>The <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) daemons are particularly important to the labels system, respectively providing the labels in real-time and then discovering recorded (archive) labels and indexing these for <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) queries using a distributed key-value service such as <b>https://valkey.io/</b>.</p>
<p>The <i>/etc/pcp/labels.conf</i> file is a single point of configuration for behaviour affecting all labels exported by <b>pmcd</b> or through tools using PMAPI local context services. It uses the common ``ini'' file format and any variable it specifies that is not in an explicit square-bracket enclosed section is considered a [global] variable.</p>
<p>The available configuration variables are as follows :</p>
<dl> 
<dt><b>machineid_hash</b>=<i>none</i>|<i>sha256</i></dt> 
<dd>When specified in the [global] section, controls the manner in which the local <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) is exported as a label. The default setting (none) exports a &quot;machineid&quot; context label with value reflecting the contents of the <i>/etc/machine-id</i> file, on any platforms that provide this file. The alternative (sha256) exports a &quot;machineid_sha256&quot; label, instead, and the value is the SHA256 (one-way) hash of the file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmLookupLabels</b>(3) and <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5).</p>
