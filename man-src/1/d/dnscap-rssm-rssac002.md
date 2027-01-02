---
title: "dnscap-rssm-rssac002(1)"
name: "dnscap-rssm-rssac002"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnscap-rssm-rssac002/"
description: "dnscap-rssm-rssac002 – Combine RSSAC002v3 YAML files"
---

<p>dnscap-rssm-rssac002 – Combine RSSAC002v3 YAML files</p> <h2>SYNOPSIS</h2>
<pre><code>dnscap-rssm-rssac002 [ --no-recompile --keep-dnscap-rssm --sort ] files...</code></pre><h2>DESCRIPTION</h2>
<p>This Perl script will merge and remove metric specific to this plugin and replace others to fill in correct values for the new time period. The earliest <i>start-period</i> found will be used for all metrics.</p>
<p><b>NOTE</b> no parsing of <i>start-period</i> is performed, it is up to the operator to only give input files related to the same 24 hour period.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-recompile</b></dt> 
<dd>Disabled the combining of metrics and the removal of metrics specific to this plugin.</dd> 
<dt><b>--keep-dnscap-rssm</b></dt> 
<dd>Do the combining but keep the metrics specific to this plugin.</dd> 
<dt><b>--sort</b></dt> 
<dd>Output will always start with <i>version:</i>, <i>service:</i>, <i>start-period:</i> and <i>metric:</i>, rest of the values are not ordered by label. This option enabled sorting of them, which is not required by the specification but may help in debugging and testing cases.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnscap</b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnscap/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
