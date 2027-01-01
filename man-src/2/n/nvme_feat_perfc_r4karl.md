---
title: "nvme_feat_perfc_r4karl(2)"
name: "nvme_feat_perfc_r4karl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_perfc_r4karl/"
description: "enum nvme_feat_perfc_r4karl – standard performance attribute random 4 kib average latency"
---

<p>enum nvme_feat_perfc_r4karl – standard performance attribute random 4 kib average latency</p> <h2>SYNOPSIS</h2>
<p>enum nvme_feat_perfc_r4karl { NVME_FEAT_PERFC_R4KARL_NO_REPORT , NVME_FEAT_PERFC_R4KARL_GE_100_SEC , NVME_FEAT_PERFC_R4KARL_GE_50_SEC , NVME_FEAT_PERFC_R4KARL_GE_10_SEC , NVME_FEAT_PERFC_R4KARL_GE_5_SEC , NVME_FEAT_PERFC_R4KARL_GE_1_SEC , NVME_FEAT_PERFC_R4KARL_GE_500_MS , NVME_FEAT_PERFC_R4KARL_GE_100_MS , NVME_FEAT_PERFC_R4KARL_GE_50_MS , NVME_FEAT_PERFC_R4KARL_GE_10_MS , NVME_FEAT_PERFC_R4KARL_GE_5_MS , NVME_FEAT_PERFC_R4KARL_GE_1_MS , NVME_FEAT_PERFC_R4KARL_GE_500_US , NVME_FEAT_PERFC_R4KARL_GE_100_US , NVME_FEAT_PERFC_R4KARL_GE_50_US , NVME_FEAT_PERFC_R4KARL_GE_10_US , NVME_FEAT_PERFC_R4KARL_GE_5_US , NVME_FEAT_PERFC_R4KARL_GE_1_US , NVME_FEAT_PERFC_R4KARL_GE_500_NS , NVME_FEAT_PERFC_R4KARL_GE_100_NS , NVME_FEAT_PERFC_R4KARL_GE_50_NS , NVME_FEAT_PERFC_R4KARL_GE_10_NS , NVME_FEAT_PERFC_R4KARL_GE_5_NS , NVME_FEAT_PERFC_R4KARL_GE_1_NS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FEAT_PERFC_R4KARL_NO_REPORT</dt> 
<dd>not reported</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_100_SEC</dt> 
<dd>greater than or equal to 100 secs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_50_SEC</dt> 
<dd>greater than or equal to 50 secs and less than 100 secs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_10_SEC</dt> 
<dd>greater than or equal to 10 secs and less than 50 secs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_5_SEC</dt> 
<dd>greater than or equal to 5 secs and less than 10 secs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_1_SEC</dt> 
<dd>greater than or equal to 1 sec and less than 5 secs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_500_MS</dt> 
<dd>greater than or equal to 500 msecs and less than 1 sec</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_100_MS</dt> 
<dd>greater than or equal to 100 msecs and less than 500 msecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_50_MS</dt> 
<dd>greater than or equal to 50 msecs and less than 100 msecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_10_MS</dt> 
<dd>greater than or equal to 10 msecs and less than 50 msecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_5_MS</dt> 
<dd>greater than or equal to 5 msecs and less than 10 msecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_1_MS</dt> 
<dd>greater than or equal to 1 msec and less than 5 msecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_500_US</dt> 
<dd>greater than or equal to 500 usecs and less than 1 msec</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_100_US</dt> 
<dd>greater than or equal to 100 usecs and less than 500 usecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_50_US</dt> 
<dd>greater than or equal to 50 usecs and less than 100 usecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_10_US</dt> 
<dd>greater than or equal to 10 usecs and less than 50 usecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_5_US</dt> 
<dd>greater than or equal to 5 usecs and less than 10 usecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_1_US</dt> 
<dd>greater than or equal to 1 usec and less than 5 usecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_500_NS</dt> 
<dd>greater than or equal to 500 nsecs and less than 1 usec</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_100_NS</dt> 
<dd>greater than or equal to 100 nsecs and less than 500 nsecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_50_NS</dt> 
<dd>greater than or equal to 50 nsecs and less than 100 nsecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_10_NS</dt> 
<dd>greater than or equal to 10 nsecs and less than 50 nsecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_5_NS</dt> 
<dd>greater than or equal to 5 nsecs and less than 10 nsecs</dd> 
<dt>NVME_FEAT_PERFC_R4KARL_GE_1_NS</dt> 
<dd>greater than or equal to 1 nsec and less than 5 nsecs</dd>
</dl>
