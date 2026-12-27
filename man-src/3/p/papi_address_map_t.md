---
title: "papi_address_map_t(3)"
name: "papi_address_map_t"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_address_map_t/"
description: "PAPI_address_map_t – get the executable's address space info"
---

<p>PAPI_address_map_t – get the executable's address space info</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;papi.h&gt;</code></pre><h3>Data Fields</h3><p>char name [1024] vptr_t text_start vptr_t text_end vptr_t data_start vptr_t data_end vptr_t bss_start vptr_t bss_end</p><h2>Field Documentation</h2> <h3>vptr_t PAPI_address_map_t::bss_end</h3>
<p>End address of program bss segment</p> <h3>vptr_t PAPI_address_map_t::bss_start</h3>
<p>Start address of program bss segment</p> <h3>vptr_t PAPI_address_map_t::data_end</h3>
<p>End address of program data segment</p> <h3>vptr_t PAPI_address_map_t::data_start</h3>
<p>Start address of program data segment</p> <h3>vptr_t PAPI_address_map_t::text_end</h3>
<p>End address of program text segment</p> <h3>vptr_t PAPI_address_map_t::text_start</h3>
<p>Start address of program text segment</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
