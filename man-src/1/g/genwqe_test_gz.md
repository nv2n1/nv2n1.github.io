---
title: "genwqe_test_gz(1)"
name: "genwqe_test_gz"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_test_gz/"
description: "genwqe_test_gz – IBM Hardware Accelerator Tool."
---

<p>genwqe_test_gz – IBM Hardware Accelerator Tool.</p> <h2>DESCRIPTION</h2> <h3>Usage of genwqe_test_gz:</h3>
<dl> 
 
<dd>[-h] Print this help message. [-s] Run on software zlib if genwqe_card is not loaded. [-S] Run on software zlib even if genwqe_card is loaded. [-i] &lt;iterations&gt; repeat multiple times for more testing.</dd> 
 
<dd>Default: 100</dd> 
 
<dd>[-p] &lt;number of instances&gt; of this test to run in parallel.</dd> 
 
<dd>Default: 10</dd> 
 
<dd>[-A] &lt;accelerator&gt; use either GENWQE for the PCIe and CAPI for</dd> 
 
<dd>CAPI based solution available only on System p Use SW to use software compress/decompression</dd> 
 
<dd>[-C] &lt;card&gt; set the compression card to use (0, 1, ... ).</dd> 
 
<dd>RED (or <b>-1</b>) drive work to all available cards.</dd> 
 
<dd>[-t] &lt;testdata.tar.gz&gt; Define alternate for test-data.tar.gz. [-v] Print status and informational output.</dd>
</dl>
<p><b>-vv</b> for more verbosity</p>
<dl> 
 
<dd>[-V] Print program version (https://github.com/ibm-genwqe/genwqe-user)</dd>
</dl>
