---
title: "nvme_mi_aem_get_next_event(2)"
name: "nvme_mi_aem_get_next_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_get_next_event/"
description: "nvme_mi_aem_get_next_event – Get details for the next event to parse"
---

<p>nvme_mi_aem_get_next_event – Get details for the next event to parse</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_event * nvme_mi_aem_get_next_event (nvme_mi_ep_t ep );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>The endpoint with the event</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When inside a aem_handler, call this and a returned struct pointer will provide details of event information. Will return NULL when end of parsing is occurred. spec_info and vend_spec_info must be copied to persist as they will not be valid after the handler_next_action has returned.</p> <h2>RETURN</h2>
<p>Pointer no next nvme_mi_event or NULL if this is the last one</p>
