---
title: "tuned-profiles-openshift(7)"
name: "tuned-profiles-openshift"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-openshift/"
description: "tuned-profiles-openshift – description of profiles provided for the OpenShift platform"
---

<p>tuned-profiles-openshift – description of profiles provided for the OpenShift platform</p>
 <h2>DESCRIPTION</h2>
<p>These profiles are provided for the OpenShift platform.</p>
 <h2>PROFILES</h2>
<p>The following profiles are provided:</p>

<dl> 
<dt><b>openshift</b></dt> 
<dd>Parent profile containing tuning shared by OpenShift control plane and worker nodes.  </dd> 
<dt><b>openshift-control-plane</b></dt> 
<dd>Profile optimized for OpenShift control plane.  </dd> 
<dt><b>openshift-node</b></dt> 
<dd>Profile optimized for general workloads on OpenShift worker nodes.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/*</i>
<i>/usr/lib/tuned/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Jiří Mencák &lt;jmencak@redhat.com&gt;</pre>
