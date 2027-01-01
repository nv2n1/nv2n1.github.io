---
title: "nvme_resv_rtype(2)"
name: "nvme_resv_rtype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_rtype/"
description: "enum nvme_resv_rtype – Reservation Type Encoding"
---

<p>enum nvme_resv_rtype – Reservation Type Encoding</p> <h2>SYNOPSIS</h2>
<p>enum nvme_resv_rtype { NVME_RESERVATION_RTYPE_WE , NVME_RESERVATION_RTYPE_EA , NVME_RESERVATION_RTYPE_WERO , NVME_RESERVATION_RTYPE_EARO , NVME_RESERVATION_RTYPE_WEAR , NVME_RESERVATION_RTYPE_EAAR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_RESERVATION_RTYPE_WE</dt> 
<dd>Write Exclusive Reservation</dd> 
<dt>NVME_RESERVATION_RTYPE_EA</dt> 
<dd>Exclusive Access Reservation</dd> 
<dt>NVME_RESERVATION_RTYPE_WERO</dt> 
<dd>Write Exclusive - Registrants Only Reservation</dd> 
<dt>NVME_RESERVATION_RTYPE_EARO</dt> 
<dd>Exclusive Access - Registrants Only Reservation</dd> 
<dt>NVME_RESERVATION_RTYPE_WEAR</dt> 
<dd>Write Exclusive - All Registrants Reservation</dd> 
<dt>NVME_RESERVATION_RTYPE_EAAR</dt> 
<dd>Exclusive Access - All Registrants Reservation</dd>
</dl>
