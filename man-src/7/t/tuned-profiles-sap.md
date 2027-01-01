---
title: "tuned-profiles-sap(7)"
name: "tuned-profiles-sap"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-sap/"
description: "tuned-profiles-sap – description of profiles provided for the SAP NetWeaver"
---

<p>tuned-profiles-sap – description of profiles provided for the SAP NetWeaver</p>
 <h2>DESCRIPTION</h2>
<p>These profiles provides performance optimizations for the SAP NetWeaver applications.</p>
 <h2>PROFILES</h2>
<p>The following profiles are provided:</p>

<dl> 
<dt><b>sap-netweaver</b></dt> 
<dd>A performance optimized profile for the SAP NetWeaver applications. It is based on throughput-performance profile. It additionally tunes sysctl settings regarding shared memory, semaphores and maximum number of memory map areas a process may have.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/*</i>
<i>/usr/lib/tuned/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;</pre>
