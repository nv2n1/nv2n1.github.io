---
title: "nvme_log_phy_rx_eom_action(2)"
name: "nvme_log_phy_rx_eom_action"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_log_phy_rx_eom_action/"
description: "enum nvme_log_phy_rx_eom_action – Physical Interface Receiver Eye Opening Measurement Action"
---

<p>enum nvme_log_phy_rx_eom_action – Physical Interface Receiver Eye Opening Measurement Action</p> <h2>SYNOPSIS</h2>
<p>enum nvme_log_phy_rx_eom_action { NVME_LOG_PHY_RX_EOM_READ , NVME_LOG_PHY_RX_EOM_START_READ , NVME_LOG_PHY_RX_EOM_ABORT_CLEAR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LOG_PHY_RX_EOM_READ</dt> 
<dd>Read Log Data</dd> 
<dt>NVME_LOG_PHY_RX_EOM_START_READ</dt> 
<dd>Start Measurement and Read Log Data</dd> 
<dt>NVME_LOG_PHY_RX_EOM_ABORT_CLEAR</dt> 
<dd>Abort Measurement and Clear Log Data</dd>
</dl>
