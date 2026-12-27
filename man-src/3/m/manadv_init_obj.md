---
title: "manadv_init_obj(3)"
name: "manadv_init_obj"
section: "3"
letter: "m"
url: "/docs/linux/man/3-manadv_init_obj/"
description: "manadv_init_obj – Initialize mana direct verbs object from ibv_xxx structures"
---

<p>manadv_init_obj – Initialize mana direct verbs object from ibv_xxx structures</p> <h2>SYNOPSIS”</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/manadv.h&gt;</b>
int manadv_init_obj(<b>struct</b> manadv_obj *obj, uint64_t obj_type);
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>manadv_init_obj() This function will initialize manadv_xxx structs based on supplied type. The information for initialization is taken from ibv_xx structs supplied as part of input.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>obj</i></dt> 
<dd>The manadv_xxx structs be to returned.</dd>
<dd> <pre><b>struct</b> manadv_qp {
    void        *sq_buf;
    uint32_t    sq_count;
    uint32_t    sq_size;
    uint32_t    sq_id;
    uint32_t    tx_vp_offset;
    void        *db_page;
};
<b>struct</b> manadv_cq {
    void        *buf;
    uint32_t    count;
    uint32_t    cq_id;
};
<b>struct</b> manadv_rwq {
    void        *buf;
    uint32_t    count;
    uint32_t    size;
    uint32_t    wq_id;
    void        *db_page;
};
<b>struct</b> manadv_obj {
    <b>struct</b> {
        <b>struct</b> ibv_qp       *in;
        <b>struct</b> manadv_qp    *out;
    } qp;
    <b>struct</b> {
        <b>struct</b> ibv_cq       *in;
        <b>struct</b> manadv_cq    *out;
    } cq;
    <b>struct</b> {
        <b>struct</b> ibv_wq       *in;
        <b>struct</b> manadv_rwq   *out;
    } rwq;
};
    </pre> </dd></dl>
<dl> 
<dt><i>obj_type</i></dt> 
<dd>The types of the manadv_xxx structs to be returned.</dd>
<dd> <pre><b>enum</b> manadv_obj_type {
    MANADV_OBJ_QP   = 1 &lt;&lt; 0,
    MANADV_OBJ_CQ   = 1 &lt;&lt; 1,
    MANADV_OBJ_RWQ  = 1 &lt;&lt; 2,
};
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>0 on success or the value of errno on failure (which indicates the failure reason).</p> <h2>AUTHORS</h2>
<p>Long Li <a href="mailto:longli@microsoft.com">longli@microsoft.com</a></p>
