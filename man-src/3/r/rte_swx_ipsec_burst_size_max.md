---
title: "RTE_SWX_IPSEC_BURST_SIZE_MAX(3)"
name: "rte_swx_ipsec_burst_size_max"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ipsec_burst_size_max/"
description: "rte_swx_ipsec.h"
---

<p>rte_swx_ipsec.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_crypto_sym.h&gt;
#include &lt;rte_ip6.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_swx_ipsec_burst_size struct rte_swx_ipsec_params struct rte_swx_ipsec_input_packet_metadata struct rte_swx_ipsec_sa_cipher_params struct rte_swx_ipsec_sa_authentication_params struct rte_swx_ipsec_sa_aead_params struct rte_swx_ipsec_sa_encap_params struct rte_swx_ipsec_sa_params</p><h3>Macros</h3><pre><code>#define RTE_SWX_IPSEC_NAME_SIZE 64
#define RTE_SWX_IPSEC_BURST_SIZE_MAX 256
#define RTE_SWX_IPSEC_KEY_SIZE_MAX 64</code></pre><h3>Functions</h3><pre><code>__rte_experimental struct rte_swx_ipsec * rte_swx_ipsec_find (const char *name)
__rte_experimental int rte_swx_ipsec_create (struct rte_swx_ipsec **ipsec, const char *name, struct rte_swx_ipsec_params *params, int numa_node)
__rte_experimental void rte_swx_ipsec_free (struct rte_swx_ipsec *ipsec)
__rte_experimental void rte_swx_ipsec_run (struct rte_swx_ipsec *ipsec)
__rte_experimental int rte_swx_ipsec_sa_add (struct rte_swx_ipsec *ipsec, struct rte_swx_ipsec_sa_params *sa_params, uint32_t *sa_id)
__rte_experimental void rte_swx_ipsec_sa_delete (struct rte_swx_ipsec *ipsec, uint32_t sa_id)
__rte_experimental struct rte_swx_ipsec_sa_params * rte_swx_ipsec_sa_read (struct rte_swx_ipsec *ipsec, const char *string, int *is_blank_or_comment, const char **errmsg)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Internet Protocol Security (IPsec)</p>

<p>The IPsec block is a companion block for the SWX pipeline used to provide IPsec support to the pipeline. The block is external to the pipeline, hence it needs to be explicitly instantiated by the user and connected to a pipeline instance through the pipeline I/O ports.</p>

<p>Main features:</p>
<dl> 
<dt>•</dt> 
<dd>IPsec inbound (encrypted input packets -&gt; clear text output packets) and outbound (clear text input packets -&gt; encrypted output packets) processing support for tunnel and transport modes.</dd>
</dl>
<p>Security Association (SA):</p>
<ul> <li>Each IPsec block instance has its own set of SAs used to process the input packets. Each SA is identified by its unique SA ID. The IPsec inbound and outbound SAs share the same ID space.</li> <li>Each input packet is first mapped to one of the existing SAs by using the SA ID and then processed according to the identified SA. The SA ID is read from input packet. The SA ID field is typically written by the pipeline before sending the packet to the IPsec block.</li>
</ul>
<p>Packet format:</p>
<dl> 
<dt>•</dt> 
<dd>IPsec block input packet (i.e. pipeline output packet):</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>IPsec block meta-data header:</dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_swx_ipsec_input_packet_metadata</b>.</p>
<dl> 
<dt> •</dt> 
<dd>IPv4 header.</dd> 
<dt> •</dt> 
<dd>IPv4 payload: on the inbound path, it includes the encrypted ESP packet.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>IPsec block output packet (i.e. pipeline input packet):</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>IPv4 header.</dd> 
<dt> •</dt> 
<dd>IPv4 payload: on the outbound path, it includes the encrypted ESP packet.</dd>
</dl>
<p>SA update procedure:</p>
<dl> 
<dt>•</dt> 
<dd>To add a new SA,</dd>
</dl>
<p><b>See also</b></p>
<p>function <b>rte_swx_ipsec_sa_add()</b>.</p>
<dl> 
<dt>•</dt> 
<dd>To delete an existing SA,</dd>
</dl>
<p><b>See also</b></p>
<p>function <b>rte_swx_ipsec_sa_delete()</b>.</p>
<dl> 
<dt>•</dt> 
<dd>To update an existing SA, the control plane has to follow the following steps:</dd>
</dl>
<dl> 
<dt> 1.</dt> 
<dd>Add a new SA with potentially a different set of configuration parameters. This step can fail, for example when the SA table is full.</dd> 
<dt> 2.</dt> 
<dd>Wait until no more packets are using the old SA.</dd> 
<dt> 3.</dt> 
<dd>Delete the old SA.</dd>
</dl>
<p>Definition in file <b>rte_swx_ipsec.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SWX_IPSEC_NAME_SIZE 64</h3>
<p>Name size.</p>
<p>Definition at line <b>66</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>#define RTE_SWX_IPSEC_BURST_SIZE_MAX 256</h3>
<p>Maximum burst size.</p>
<p>Definition at line <b>71</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>#define RTE_SWX_IPSEC_KEY_SIZE_MAX 64</h3>
<p>Maximum key size in bytes.</p>
<p>Definition at line <b>186</b> of file <b>rte_swx_ipsec.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_swx_ipsec * rte_swx_ipsec_find (const char * name)</h3>
<p>IPsec instance find</p>

<p><b>Parameters</b></p>
<p><i>name</i> IPsec instance name.</p>
<p><b>Returns</b></p>
<p>Valid IPsec instance handle if found or NULL otherwise.</p> <h3>__rte_experimental int rte_swx_ipsec_create (struct rte_swx_ipsec ** ipsec, const char * name, struct <b>rte_swx_ipsec_params</b> * params, int numa_node)</h3>
<p>IPsec instance create</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle. Must point to valid memory. Contains valid pipeline handle once this function returns successfully.
<br/>
<i>name</i> IPsec instance unique name.
<br/>
<i>params</i> IPsec instance configuration parameters.
<br/>
<i>numa_node</i> Non-Uniform Memory Access (NUMA) node.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Pipeline with this name already exists.</p> <h3>__rte_experimental void rte_swx_ipsec_free (struct rte_swx_ipsec * ipsec)</h3>
<p>IPsec instance free</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle.</p> <h3>__rte_experimental void rte_swx_ipsec_run (struct rte_swx_ipsec * ipsec)</h3>
<p>IPsec Data Plane API IPsec instance run</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle.</p> <h3>__rte_experimental int rte_swx_ipsec_sa_add (struct rte_swx_ipsec * ipsec, struct <b>rte_swx_ipsec_sa_params</b> * sa_params, uint32_t * sa_id)</h3>
<p>IPsec SA add</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle.
<br/>
<i>sa_params</i> SA parameters.
<br/>
<i>sa_id</i> On success, the SA ID.</p>
<p><b>Returns</b></p>
<p>0 on success or error code otherwise.</p> <h3>__rte_experimental void rte_swx_ipsec_sa_delete (struct rte_swx_ipsec * ipsec, uint32_t sa_id)</h3>
<p>IPsec SA delete</p>

<p>It is the responibility of the Control Plane to make sure the SA to be deleted is no longer used by the Data Plane.</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle.
<br/>
<i>sa_id</i> The SA ID.</p> <h3>__rte_experimental struct <b>rte_swx_ipsec_sa_params</b> * rte_swx_ipsec_sa_read (struct rte_swx_ipsec * ipsec, const char * string, int * is_blank_or_comment, const char ** errmsg)</h3>
<p>IPsec SA read from string</p>

<p>IPsec SA syntax:</p>

<p>&lt;sa&gt; : encrypt &lt;crypto_params&gt; &lt;encap_params&gt; | decrypt &lt;crypto_params&gt; &lt;encap_params&gt; ;</p>

<p>&lt;crypto_params&gt; : &lt;cipher&gt; &lt;auth&gt; | &lt;aead&gt; ;</p>

<p>&lt;cipher&gt; : cipher &lt;ciher_alg&gt; key &lt;cipher_key&gt; | cipher &lt;cipher_alg&gt; ;</p>

<p>&lt;auth&gt; : auth &lt;authentication_alg&gt; key &lt;authentication_key&gt; | auth &lt;authentication_alg&gt; ;</p>

<p>&lt;aead&gt; : aead &lt;aead_alg&gt; key &lt;aead_key&gt; ;</p>

<p>&lt;encap_params&gt; : esp spi &lt;spi&gt; tunnel ipv4 srcaddr &lt;ipv4_src_addr&gt; dstaddr &lt;ipv4_dst_addr&gt; | esp spi &lt;spi&gt; tunnel ipv6 srcaddr &lt;ipv6_src_addr&gt; dstaddr &lt;ipv6_dst_addr&gt; | esp spi &lt;spi&gt; transport ;</p>

<p><b>Parameters</b></p>
<p><i>ipsec</i> IPsec instance handle.
<br/>
<i>string</i> String containing the SA.
<br/>
<i>is_blank_or_comment</i> On error, when its input value is not NULL, this argument is set to a non-zero value when <i>string</i> contains a blank or comment line and to zero otherwise.
<br/>
<i>errmsg</i> On error, when its input value is not NULL, this argument points to a string with details on the detected error.</p>
<p><b>Returns</b></p>
<p>Pointer to valid IPsec SA parameters data structure on success or NULL on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
