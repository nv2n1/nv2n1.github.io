---
title: "rte_pmd_cnxk_crypto_qp_stats_get(3)"
name: "rte_pmd_cnxk_crypto_qp_stats_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_crypto_qp_stats_get/"
description: "rte_pmd_cnxk_crypto.h"
---

<p>rte_pmd_cnxk_crypto.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_crypto.h&gt;
#include &lt;rte_security.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_cnxk_crypto_qp_stats Crypto CNXK queue pair stats. struct rte_pmd_cnxk_crypto_sess Crypto CNXK PMD session structure. struct rte_pmd_cnxk_crypto_ae_ec_group_params AE EC (Elliptic Curve) group parameters structure.</p><h3>Enumerations</h3><p>enum rte_pmd_cnxk_ae_ec_id</p><h3>Functions</h3><pre><code>__rte_experimental struct rte_pmd_cnxk_crypto_qptr * rte_pmd_cnxk_crypto_qptr_get (uint8_t dev_id, uint16_t qp_id)
__rte_experimental void rte_pmd_cnxk_crypto_submit (struct rte_pmd_cnxk_crypto_qptr *qptr, void *inst, uint16_t nb_inst)
__rte_experimental int rte_pmd_cnxk_crypto_cptr_flush (struct rte_pmd_cnxk_crypto_qptr *qptr, struct rte_pmd_cnxk_crypto_cptr *cptr, bool invalidate)
__rte_experimental struct rte_pmd_cnxk_crypto_cptr * rte_pmd_cnxk_crypto_cptr_get (struct rte_pmd_cnxk_crypto_sess *rte_sess)
__rte_experimental int rte_pmd_cnxk_crypto_cptr_read (struct rte_pmd_cnxk_crypto_qptr *qptr, struct rte_pmd_cnxk_crypto_cptr *cptr, void *data, uint32_t len)
__rte_experimental int rte_pmd_cnxk_crypto_cptr_write (struct rte_pmd_cnxk_crypto_qptr *qptr, struct rte_pmd_cnxk_crypto_cptr *cptr, void *data, uint32_t len)
__rte_experimental int rte_pmd_cnxk_crypto_qp_stats_get (struct rte_pmd_cnxk_crypto_qptr *qptr, struct rte_pmd_cnxk_crypto_qp_stats *stats)
__rte_experimental const uint64_t * rte_pmd_cnxk_ae_fpm_table_get (uint8_t dev_id)
__rte_experimental const struct rte_pmd_cnxk_crypto_ae_ec_group_params ** rte_pmd_cnxk_ae_ec_grp_table_get (uint8_t dev_id, uint16_t *nb_max_entries)</code></pre><h2>Detailed Description</h2>
<p>Marvell CNXK Crypto PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_cnxk_ae_ec_id</b></h3>
<p>Enumerates supported elliptic curves</p>
<p>Definition at line <b>26</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_pmd_cnxk_crypto_qptr * rte_pmd_cnxk_crypto_qptr_get (uint8_t dev_id, uint16_t qp_id)</h3>
<p>Get queue pointer of a specific queue in a cryptodev.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device identifier of cryptodev device.
<br/>
<i>qp_id</i> Index of the queue pair.</p>
<p><b>Returns</b></p> <ul> <li>On success, pointer to queue pair structure that would be the input to submit APIs.</li> <li>NULL on error.</li>
</ul> <h3>__rte_experimental void rte_pmd_cnxk_crypto_submit (struct rte_pmd_cnxk_crypto_qptr * qptr, void * inst, uint16_t nb_inst)</h3>
<p>Submit CPT instruction (cpt_inst_s) to hardware (CPT).</p>

<p>The qp is a pointer obtained from rte_pmd_cnxk_crypto_qp_get. Application should make sure it doesn't overflow the internal hardware queues. It may do so by making sure the inflight packets are not more than the number of descriptors configured.</p>

<p>This API may be called only after the cryptodev and queue pair is configured and is started.</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_qptr_get</b><b>.</b>
<br/>
<i>inst</i> Pointer to an array of instructions prepared by application.
<br/>
<i>nb_inst</i> Number of instructions.</p> <h3>__rte_experimental int rte_pmd_cnxk_crypto_cptr_flush (struct rte_pmd_cnxk_crypto_qptr * qptr, struct rte_pmd_cnxk_crypto_cptr * cptr, bool invalidate)</h3>
<p>Flush the CPTR from CPT CTX cache.</p>

<p>This API must be called only after the cryptodev and queue pair is configured and is started.</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_qptr_get</b><b>.</b>
<br/>
<i>cptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_cptr_get</b><b> or any valid CPTR address that can be used with CPT CTX cache.</b>
<br/>
<i>invalidate</i> If true, invalidate the CTX cache entry. If false, flush the CTX cache entry.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative value on error.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL if the input parameters are invalid.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP if the operation is not supported.</dd> 
<dt> •</dt> 
<dd>-EAGAIN if the operation is not successful.</dd> 
<dt> •</dt> 
<dd>-EFAULT if the operation failed.</dd>
</dl> <h3>__rte_experimental struct rte_pmd_cnxk_crypto_cptr * rte_pmd_cnxk_crypto_cptr_get (struct <b>rte_pmd_cnxk_crypto_sess</b> * rte_sess)</h3>
<p>Get the HW CPTR pointer from the rte_crypto/rte_security session.</p>

<p><b>Parameters</b></p>
<p><i>rte_sess</i> Pointer to the structure holding rte_cryptodev or rte_security session.</p>
<p><b>Returns</b></p> <ul> <li>On success, pointer to the HW CPTR.</li> <li>NULL on error.</li>
</ul> <h3>__rte_experimental int rte_pmd_cnxk_crypto_cptr_read (struct rte_pmd_cnxk_crypto_qptr * qptr, struct rte_pmd_cnxk_crypto_cptr * cptr, void * data, uint32_t len)</h3>
<p>Read HW context (CPTR).</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_qptr_get</b><b>.</b>
<br/>
<i>cptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_cptr_get</b><b> or any valid CPTR address that can be used with CPT CTX cache.</b>
<br/>
<i>data</i> Destination pointer to copy CPTR context for application.
<br/>
<i>len</i> Length of CPTR context to copy into data parameter.</p>
<p><b>Returns</b></p> <ul> <li>0 On success.</li> <li>Negative value on error.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL if the input parameters are invalid.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP if the operation is not supported.</dd> 
<dt> •</dt> 
<dd>-EAGAIN if the operation is not successful.</dd> 
<dt> •</dt> 
<dd>-EFAULT if the operation failed.</dd>
</dl> <h3>__rte_experimental int rte_pmd_cnxk_crypto_cptr_write (struct rte_pmd_cnxk_crypto_qptr * qptr, struct rte_pmd_cnxk_crypto_cptr * cptr, void * data, uint32_t len)</h3>
<p>Write HW context (CPTR).</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_qptr_get</b><b>.</b>
<br/>
<i>cptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_cptr_get</b><b> or any valid CPTR address that can be used with CPT CTX cache.</b>
<br/>
<i>data</i> Source pointer to copy CPTR context from application.
<br/>
<i>len</i> Length of CPTR context to copy from data parameter.</p>
<p><b>Returns</b></p> <ul> <li>0 On success.</li> <li>Negative value on error.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL if the input parameters are invalid.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP if the operation is not supported.</dd> 
<dt> •</dt> 
<dd>-EAGAIN if the operation is not successful.</dd> 
<dt> •</dt> 
<dd>-EFAULT if the operation failed.</dd>
</dl> <h3>__rte_experimental int rte_pmd_cnxk_crypto_qp_stats_get (struct rte_pmd_cnxk_crypto_qptr * qptr, struct <b>rte_pmd_cnxk_crypto_qp_stats</b> * stats)</h3>
<p>Get the HW Queue Pair (LF) stats.</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_crypto_qptr_get</b><b>.</b>
<br/>
<i>stats</i> Pointer to the structure where stats will be copied.</p>
<p><b>Returns</b></p> <ul> <li>0 On success.</li> <li>Negative value on error.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL if the input parameters are invalid.</dd>
</dl> <h3>__rte_experimental const uint64_t * rte_pmd_cnxk_ae_fpm_table_get (uint8_t dev_id)</h3>
<p>Retrieves the addresses of the AE FPM (Finite Precision Math) tables.</p>

<p>This API should be called only after the cryptodev device has been successfully configured. The returned pointer reference memory that is valid as long as the device remains configured and is not destroyed or reconfigured. If the device is reconfigured or destroyed, the memory referenced by the returned pointer becomes invalid and must not be used.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device identifier of cryptodev device.</p>
<p><b>Returns</b></p> <ul> <li>On success pointer to the AE FPM table addresses.</li> <li>NULL on error.</li>
</ul> <h3>__rte_experimental const struct <b>rte_pmd_cnxk_crypto_ae_ec_group_params</b> ** rte_pmd_cnxk_ae_ec_grp_table_get (uint8_t dev_id, uint16_t * nb_max_entries)</h3>
<p>Retrieves the addresses of the AE EC group table.</p>

<p>This API should be called only after the cryptodev device has been successfully configured. The returned pointer reference memory that is valid as long as the device remains configured and is not destroyed or reconfigured. If the device is reconfigured or destroyed, the memory referenced by the returned pointer becomes invalid and must not be used.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device identifier of cryptodev device.
<br/>
<i>nb_max_entries</i> Pointer to store the maximum number of entries in the EC group table. This value is set by the function to indicate how many entries can be retrieved from the table.</p>
<p><b>Returns</b></p> <ul> <li>On success, pointer to the AE EC group table structure address.</li> <li>NULL on error.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
