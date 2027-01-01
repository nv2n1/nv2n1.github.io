---
title: "nvme_status_result(2)"
name: "nvme_status_result"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_result/"
description: "enum nvme_status_result – Result of the device self-test operation"
---

<p>enum nvme_status_result – Result of the device self-test operation</p> <h2>SYNOPSIS</h2>
<p>enum nvme_status_result { NVME_ST_RESULT_NO_ERR , NVME_ST_RESULT_ABORTED , NVME_ST_RESULT_CLR , NVME_ST_RESULT_NS_REMOVED , NVME_ST_RESULT_ABORTED_FORMAT , NVME_ST_RESULT_FATAL_ERR , NVME_ST_RESULT_UNKNOWN_SEG_FAIL , NVME_ST_RESULT_KNOWN_SEG_FAIL , NVME_ST_RESULT_ABORTED_UNKNOWN , NVME_ST_RESULT_ABORTED_SANITIZE , NVME_ST_RESULT_NOT_USED , NVME_ST_RESULT_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ST_RESULT_NO_ERR</dt> 
<dd>Operation completed without error.</dd> 
<dt>NVME_ST_RESULT_ABORTED</dt> 
<dd>Operation was aborted by a Device Self-test command.</dd> 
<dt>NVME_ST_RESULT_CLR</dt> 
<dd>Operation was aborted by a Controller Level Reset.</dd> 
<dt>NVME_ST_RESULT_NS_REMOVED</dt> 
<dd>Operation was aborted due to a removal of a namespace from the namespace inventory.</dd> 
<dt>NVME_ST_RESULT_ABORTED_FORMAT</dt> 
<dd>Operation was aborted due to the processing of a Format NVM command.</dd> 
<dt>NVME_ST_RESULT_FATAL_ERR</dt> 
<dd>A fatal error or unknown test error occurred while the controller was executing the device self-test operation and the operation did not complete.</dd> 
<dt>NVME_ST_RESULT_UNKNOWN_SEG_FAIL</dt> 
<dd>Operation completed with a segment that failed and the segment that failed is not known.</dd> 
<dt>NVME_ST_RESULT_KNOWN_SEG_FAIL</dt> 
<dd>Operation completed with one or more failed segments and the first segment that failed is indicated in the Segment Number field.</dd> 
<dt>NVME_ST_RESULT_ABORTED_UNKNOWN</dt> 
<dd>Operation was aborted for unknown reason.</dd> 
<dt>NVME_ST_RESULT_ABORTED_SANITIZE</dt> 
<dd>Operation was aborted due to a sanitize operation.</dd> 
<dt>NVME_ST_RESULT_NOT_USED</dt> 
<dd>Entry not used (does not contain a test result).</dd> 
<dt>NVME_ST_RESULT_MASK</dt> 
<dd>Mask to get the status result value from the <i>struct nvme_st_result</i>.dsts field.</dd>
</dl>
