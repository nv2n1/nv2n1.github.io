---
title: "tuned-profiles-oracle(7)"
name: "tuned-profiles-oracle"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-oracle/"
description: "tuned-profiles-oracle – description of profiles provided for the Oracle"
---

<p>tuned-profiles-oracle – description of profiles provided for the Oracle</p>
 <h2>DESCRIPTION</h2>
<p>These profiles are provided for the Oracle loads.</p>
 <h2>PROFILES</h2>
<p>The following profiles are provided:</p>

<dl> 
<dt><b>oracle</b></dt> 
<dd>Profile optimized for Oracle databases based on throughput-performance profile. It additionally disables transparent huge pages and modifies some other performance related kernel parameters.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/*</i>
<i>/usr/lib/tuned/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;</pre>
