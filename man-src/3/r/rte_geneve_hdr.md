---
title: "rte_geneve_hdr(3)"
name: "rte_geneve_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_geneve_hdr/"
description: "rte_geneve_hdr"
---

<p>rte_geneve_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_geneve.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t ver:2 uint8_t opt_len:6 uint8_t oam:1 uint8_t critical:1 uint8_t reserved1:6 rte_be16_t proto uint8_t vni [3] uint8_t reserved2 uint32_t opts []</p><h2>Detailed Description</h2>
<p>GENEVE protocol header. (draft-ietf-nvo3-geneve-09) Contains: 2-bits version (must be 0). 6-bits option length in four byte multiples, not including the eight bytes of the fixed tunnel header. 1-bit control packet. 1-bit critical options in packet. 6-bits reserved 16-bits Protocol Type. The protocol data unit after the Geneve header following the EtherType convention. Ethernet itself is represented by the value 0x6558. 24-bits Virtual Network Identifier (VNI). Virtual network unique identified. 8-bits reserved bits (must be 0 on transmission and ignored on receipt). More-bits (optional) variable length options.</p>
<p>Definition at line <b>37</b> of file <b>rte_geneve.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t ver</h3>
<p>Version.</p>
<p>Definition at line <b>39</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t opt_len</h3>
<p>Options length.</p>
<p>Definition at line <b>40</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t oam</h3>
<p>Control packet.</p>
<p>Definition at line <b>41</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t critical</h3>
<p>Critical packet.</p>
<p>Definition at line <b>42</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t reserved1</h3>
<p>Reserved.</p>
<p>Definition at line <b>43</b> of file <b>rte_geneve.h</b>.</p> <h3><b>rte_be16_t</b> proto</h3>
<p>Protocol type.</p>
<p>Definition at line <b>51</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>Virtual network identifier.</p>
<p>Definition at line <b>52</b> of file <b>rte_geneve.h</b>.</p> <h3>uint8_t reserved2</h3>
<p>Reserved.</p>
<p>Definition at line <b>53</b> of file <b>rte_geneve.h</b>.</p> <h3>uint32_t opts[]</h3>
<p>Variable length options.</p>
<p>Definition at line <b>54</b> of file <b>rte_geneve.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
