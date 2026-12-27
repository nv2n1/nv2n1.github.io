---
title: "efadv_query_ah(3)"
name: "efadv_query_ah"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_query_ah/"
description: "efadv_query_ah – Query EFA specific Address Handle attributes"
---

<p>efadv_query_ah – Query EFA specific Address Handle attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
int efadv_query_ah(<b>struct</b> ibv_ah *ibvah, <b>struct</b> efadv_ah_attr *attr,
           uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_query_ah()</b> queries device-specific Address Handle attributes.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_ah_attr {
    uint64_t comp_mask;
    uint16_t ahn;
    uint8_t reserved[6];
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_ah_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>ahn</i></dt> 
<dd>Device’s Address Handle number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>efadv_query_ah()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Compatibility mask (comp_mask) is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a></p>
