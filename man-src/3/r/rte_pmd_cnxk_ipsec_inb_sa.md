---
title: "rte_pmd_cnxk_ipsec_inb_sa(3)"
name: "rte_pmd_cnxk_ipsec_inb_sa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_ipsec_inb_sa/"
description: "rte_pmd_cnxk_ipsec_inb_sa"
---

<p>rte_pmd_cnxk_ipsec_inb_sa</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk.h&gt;</code></pre><h3>Data Fields</h3><p>union { } w0 union { } w1 union { } w2 uint64_t rsvd7 uint8_t cipher_key [RTE_PMD_CNXK_CTX_MAX_CKEY_LEN] union { } w8 union { } w10 union rte_pmd_cnxk_ipsec_outer_ip_hdr outer_hdr uint8_t hmac_opad_ipad [RTE_PMD_CNXK_CTX_MAX_OPAD_IPAD_LEN] struct rte_pmd_cnxk_ipsec_inb_ctx_update_reg ctx</p><h2>Detailed Description</h2>
<p>Inbound IPsec SA</p>
<p>Definition at line <b>170</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t ar_win</h3>
<p>AR window size</p>
<p>Definition at line <b>175</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t hard_life_dec</h3>
<p>Hard life enable</p>
<p>Definition at line <b>177</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t soft_life_dec</h3>
<p>Soft life enable</p>
<p>Definition at line <b>179</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_glb_octets</h3>
<p>Count global octets</p>
<p>Definition at line <b>182</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_glb_pkts</h3>
<p>Count global pkts</p>
<p>Definition at line <b>184</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_mib_bytes</h3>
<p>Count bytes</p>
<p>Definition at line <b>186</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_mib_pkts</h3>
<p>Count pkts</p>
<p>Definition at line <b>189</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t hw_ctx_off</h3>
<p>HW context offset</p>
<p>Definition at line <b>191</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_id</h3>
<p>Context ID</p>
<p>Definition at line <b>194</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t orig_pkt_fabs</h3>
<p>Original packet free absolute</p>
<p>Definition at line <b>197</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t orig_pkt_free</h3>
<p>Original packet free</p>
<p>Definition at line <b>199</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t pkind</h3>
<p>PKIND for second pass</p>
<p>Definition at line <b>201</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t et_ovrwr</h3>
<p>Ether type overwrite</p>
<p>Definition at line <b>205</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t pkt_output</h3>
<p>Packet output type</p>
<p>Definition at line <b>207</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t pkt_format</h3>
<p>Packet format type</p>
<p>Definition at line <b>209</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t defrag_opt</h3>
<p>Defrag option</p>
<p>Definition at line <b>211</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t x2p_dst</h3>
<p>Reserved for X2P dest</p>
<p>Definition at line <b>213</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_push_size</h3>
<p>Context push size</p>
<p>Definition at line <b>216</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_hdr_size</h3>
<p>Context header size</p>
<p>Definition at line <b>220</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t aop_valid</h3>
<p>AOP enable</p>
<p>Definition at line <b>222</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_size</h3>
<p>Context size</p>
<p>Definition at line <b>225</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w0</h3>
<p>Word0</p> <h3>uint64_t orig_pkt_aura</h3>
<p>Original packet aura</p>
<p>Definition at line <b>234</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t orig_pkt_foff</h3>
<p>Original packet free offset</p>
<p>Definition at line <b>237</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t cookie</h3>
<p>SA cookie</p>
<p>Definition at line <b>239</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w1</h3>
<p>Word1</p> <h3>uint64_t valid</h3>
<p>SA valid</p>
<p>Definition at line <b>248</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t dir</h3>
<p>SA direction</p>
<p>Definition at line <b>250</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipsec_mode</h3>
<p>IPsec mode</p>
<p>Definition at line <b>254</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipsec_protocol</h3>
<p>IPsec protocol</p>
<p>Definition at line <b>256</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t aes_key_len</h3>
<p>AES key length</p>
<p>Definition at line <b>258</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t enc_type</h3>
<p>Encryption algo</p>
<p>Definition at line <b>261</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t life_unit</h3>
<p>Soft life and hard life unit</p>
<p>Definition at line <b>263</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t auth_type</h3>
<p>Authentication algo</p>
<p>Definition at line <b>265</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t encap_type</h3>
<p>Encapsulation type</p>
<p>Definition at line <b>268</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t et_ovrwr_ddr_en</h3>
<p>Ether type override enable</p>
<p>Definition at line <b>270</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t esn_en</h3>
<p>ESN enable</p>
<p>Definition at line <b>272</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t tport_l4_incr_csum</h3>
<p>Transport mode L4 checksum incrementally update</p>
<p>Definition at line <b>274</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ip_hdr_verify</h3>
<p>Outer IP header verification</p>
<p>Definition at line <b>276</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t udp_ports_verify</h3>
<p>UDP enacapsulation ports verification</p>
<p>Definition at line <b>278</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t l3hdr_on_err</h3>
<p>Return 64B of L2/L3 header on error</p>
<p>Definition at line <b>281</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t spi</h3>
<p>SPI</p>
<p>Definition at line <b>286</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w2</h3>
<p>Word 2</p> <h3>uint64_t rsvd7</h3>
<p>Word3</p>
<p>Definition at line <b>292</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t cipher_key[RTE_PMD_CNXK_CTX_MAX_CKEY_LEN]</h3>
<p>Word4 - Word7</p>
<p>Definition at line <b>295</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t salt[4]</h3>
<p>IV salt</p>
<p>Definition at line <b>302</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w8</h3>
<p>Word8 - Word9</p> <h3>uint64_t udp_src_port</h3>
<p>UDP encapsulation source port</p>
<p>Definition at line <b>313</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t udp_dst_port</h3>
<p>UDP encapsulation destination port</p>
<p>Definition at line <b>315</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w10</h3>
<p>Word10</p> <h3>union <b>rte_pmd_cnxk_ipsec_outer_ip_hdr</b> outer_hdr</h3>
<p>Word11 - Word14</p>
<p>Definition at line <b>321</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t hmac_opad_ipad[RTE_PMD_CNXK_CTX_MAX_OPAD_IPAD_LEN]</h3>
<p>Word15 - Word30</p>
<p>Definition at line <b>324</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>struct <b>rte_pmd_cnxk_ipsec_inb_ctx_update_reg</b> ctx</h3>
<p>Word31 - Word100</p>
<p>Definition at line <b>327</b> of file <b>rte_pmd_cnxk.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
