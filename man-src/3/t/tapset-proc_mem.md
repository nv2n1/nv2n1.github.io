---
title: "tapset::proc_mem(3)"
name: "tapset-proc_mem"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-proc_mem/"
description: "tapset::proc_mem – systemtap proc_mem tapset"
---

<p>tapset::proc_mem – systemtap proc_mem tapset</p>
 <h2>DESCRIPTION</h2><p> Process memory query and utility functions provide information about <br/> the memory usage of the current application. These functions provide <br/> information about the full size, resident, shared, code and data used <br/> by the current process. And provide utility functions to query the <br/> page size of the current architecture and create human readable string <br/> representations of bytes and pages used.</p>

<dl> 
<dt><b>proc_mem_size</b></dt> 
<dd>Total program virtual memory size in pages</dd>
<dd>See <i>function::proc_mem_size</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_size</b></dt> 
<dd>Total program virtual memory size in pages</dd>
<dd>See <i>function::proc_mem_size</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_rss</b></dt> 
<dd>Program resident set size in pages</dd>
<dd>See <i>function::proc_mem_rss</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_rss</b></dt> 
<dd>Program resident set size in pages</dd>
<dd>See <i>function::proc_mem_rss</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_shr</b></dt> 
<dd>Program shared pages (from shared mappings)</dd>
<dd>See <i>function::proc_mem_shr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_shr</b></dt> 
<dd>Program shared pages (from shared mappings)</dd>
<dd>See <i>function::proc_mem_shr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_txt</b></dt> 
<dd>Program text (code) size in pages</dd>
<dd>See <i>function::proc_mem_txt</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_txt</b></dt> 
<dd>Program text (code) size in pages</dd>
<dd>See <i>function::proc_mem_txt</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_data</b></dt> 
<dd>Program data size (data + stack) in pages</dd>
<dd>See <i>function::proc_mem_data</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_data</b></dt> 
<dd>Program data size (data + stack) in pages</dd>
<dd>See <i>function::proc_mem_data</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>mem_page_size</b></dt> 
<dd>Number of bytes in a page for this architecture</dd>
<dd>See <i>function::mem_page_size</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>bytes_to_string</b></dt> 
<dd>Human readable string for given bytes</dd>
<dd>See <i>function::bytes_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pages_to_string</b></dt> 
<dd>Turns pages into a human readable string</dd>
<dd>See <i>function::pages_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_string</b></dt> 
<dd>Human readable string of process memory usage</dd>
<dd>See <i>function::proc_mem_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>proc_mem_string</b></dt> 
<dd>Human readable string of process memory usage</dd>
<dd>See <i>function::proc_mem_string</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::proc_mem_size</i>(3stap), <i>function::proc_mem_rss</i>(3stap), <i>function::proc_mem_shr</i>(3stap), <i>function::proc_mem_txt</i>(3stap), <i>function::proc_mem_data</i>(3stap), <i>function::mem_page_size</i>(3stap), <i>function::bytes_to_string</i>(3stap), <i>function::pages_to_string</i>(3stap), <i>function::proc_mem_string</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
