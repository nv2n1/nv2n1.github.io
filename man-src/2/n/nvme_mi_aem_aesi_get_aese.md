---
title: "nvme_mi_aem_aesi_get_aese(2)"
name: "nvme_mi_aem_aesi_get_aese"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aesi_get_aese/"
description: "nvme_mi_aem_aesi_get_aese – return aese from aesi field"
---

<p>nvme_mi_aem_aesi_get_aese – return aese from aesi field</p> <h2>SYNOPSIS</h2>
<pre><code>bool nvme_mi_aem_aesi_get_aese (__le16 aesi );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>aesi</dt> 
<dd>aesi field from <i>nvme_mi_aem_supported_item</i></dd>
</dl> <h2>RETURN</h2>
<p>A bool representing the aese value</p>
