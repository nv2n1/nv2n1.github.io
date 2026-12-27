---
title: "ibv_set_ece(3)"
name: "ibv_set_ece"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_set_ece/"
description: "ibv_set_ece – set ECE options and use them for QP configuration stage."
---

<p>ibv_set_ece – set ECE options and use them for QP configuration stage.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_set_ece(<b>struct</b> ibv_qp *qp, <b>struct</b> ibv_ece *ece);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_set_ece()</b> set ECE options and use them for QP configuration stage.</p>
<p>The desired ECE options will be used during various modify QP stages based on supported options in relevant QP state.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 
<dd>The queue pair (QP) associated with the ECE options.</dd> 
<dt>## <i>ece</i> Argument</dt> 
<dd>The requested ECE values. This is IN/OUT field, the accepted options will be returned in this field.</dd>
<dd> <pre><b>struct</b> ibv_ece {
    uint32_t vendor_id;
    uint32_t options;
    uint32_t comp_mask;
};
    </pre> </dd></dl>
<dl> 
<dt><i>vendor_id</i></dt> 
<dd>Unique identifier of the provider vendor on the network. The providers will set IEEE OUI here to distinguish itself in non-homogenius network.</dd> 
<dt><i>options</i></dt> 
<dd>Provider specific attributes which are supported or needed to be enabled by ECE users.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_set_ece()</b> returns 0 when the call was successful, or the errno value which indicates the failure reason.</p>
<dl> 
<dt><i>EOPNOTSUPP</i></dt> 
<dd>libibverbs or provider driver doesn’t support the ibv_set_ece() verb.</dd> 
<dt><i>EINVAL</i></dt> 
<dd>In one of the following: o The QP is invalid. o The ECE options are invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ibv_query_ece</b>(3),</p> <h2>AUTHOR</h2>
<p>Leon Romanovsky <a href="mailto:leonro@mellanox.com">leonro@mellanox.com</a></p>
