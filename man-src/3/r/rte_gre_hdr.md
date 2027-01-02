---
title: "rte_gre_hdr(3)"
name: "rte_gre_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gre_hdr/"
description: "rte_gre_hdr"
---

<p>rte_gre_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gre.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t res2:4 uint16_t s:1 uint16_t k:1 uint16_t res1:1 uint16_t c:1 uint16_t ver:3 uint16_t res3:5 rte_be16_t proto</p><h2>Detailed Description</h2>
<p>GRE Header</p>
<p>Definition at line <b>26</b> of file <b>rte_gre.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t res2</h3>
<p>Reserved</p>
<p>Definition at line <b>28</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t s</h3>
<p>Sequence Number Present bit</p>
<p>Definition at line <b>29</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t k</h3>
<p>Key Present bit</p>
<p>Definition at line <b>30</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t res1</h3>
<p>Reserved</p>
<p>Definition at line <b>31</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t c</h3>
<p>Checksum Present bit</p>
<p>Definition at line <b>32</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t ver</h3>
<p>Version Number</p>
<p>Definition at line <b>33</b> of file <b>rte_gre.h</b>.</p> <h3>uint16_t res3</h3>
<p>Reserved</p>
<p>Definition at line <b>34</b> of file <b>rte_gre.h</b>.</p> <h3><b>rte_be16_t</b> proto</h3>
<p>Protocol Type</p>
<p>Definition at line <b>44</b> of file <b>rte_gre.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
