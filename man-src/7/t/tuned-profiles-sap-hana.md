---
title: "tuned-profiles-sap-hana(7)"
name: "tuned-profiles-sap-hana"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-sap-hana/"
description: "tuned-profiles-sap-hana – description of profiles provided for the SAP HANA"
---

<p>tuned-profiles-sap-hana – description of profiles provided for the SAP HANA</p>
 <h2>DESCRIPTION</h2>
<p>These profiles provides performance optimizations for the SAP HANA applications.</p>
 <h2>PROFILES</h2>
<p>The following profiles are provided:</p>

<dl> 
<dt><b>sap-hana</b></dt> 
<dd>A performance optimized profile for the SAP HANA applications. It allows sleep states down to C3 and enables sysctl settings that improve throughput performance of disk and network IO. CPU governor is set to performance and CPU energy performance bias is set to performance. It also disables transparent hugepages, locks CPU to the low C states (by PM QoS) and tunes sysctl regarding semaphores.  </dd> 
<dt><b>sap-hana-kvm-guest</b></dt> 
<dd>A performance optimized profile for the SAP HANA application when running as virtual guest on KVM. It loads the cpuidle-haltpoll driver to ensure lower latencies (at the cost of a higher power consumption). The clocksource is set to TSC, skew_tick is enabled.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/*</i>
<i>/usr/lib/tuned/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;</pre>
