---
title: "nvme_log_phy_rx_eom_quality(2)"
name: "nvme_log_phy_rx_eom_quality"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_log_phy_rx_eom_quality/"
description: "enum nvme_log_phy_rx_eom_quality – Physical Interface Receiver Eye Opening Measurement Quality"
---

<p>enum nvme_log_phy_rx_eom_quality – Physical Interface Receiver Eye Opening Measurement Quality</p> <h2>SYNOPSIS</h2>
<p>enum nvme_log_phy_rx_eom_quality { NVME_LOG_PHY_RX_EOM_GOOD , NVME_LOG_PHY_RX_EOM_BETTER , NVME_LOG_PHY_RX_EOM_BEST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LOG_PHY_RX_EOM_GOOD</dt> 
<dd>&lt;= Better Quality</dd> 
<dt>NVME_LOG_PHY_RX_EOM_BETTER</dt> 
<dd>&lt;= Best Quality, &gt;= Good Quality</dd> 
<dt>NVME_LOG_PHY_RX_EOM_BEST</dt> 
<dd>&gt;= Better Quality</dd>
</dl>
