---
title: "bfb-tool(8)"
name: "bfb-tool"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bfb-tool/"
description: "bfb-tool – Tool for extracting and repackaging BFBs"
---

<p>bfb-tool – Tool for extracting and repackaging BFBs</p>
 <h2>SYNOPSIS</h2>
<pre><code>bfb-tool &lt;action&gt; --bfb &lt;BFB&gt; --psid &lt;PSID&gt;|--opn &lt;OPN&gt;|--all [-p|--profile &lt;Profile&gt;] [-o|--output-dir &lt;dir&gt;] [-f|--output-format &lt;format&gt;] [-B|--output-bfb] [-v|--verbose] [-j|--json]</code></pre><h2>DESCRIPTION</h2>
<p>The bfb-tool is used for managing BFBs (bf-bundle/bf-fwbundle). It supports the following actions: extract, repack and info.</p>
<p>The repack action involves extracting and building a new BFB for a specific OPN/PSID.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b></dt> 
<dd>Specify the action to perform. Supported actions are: extract, repack and info</dd>
</dl> <dl> 
<dt><b>extract</b></dt> 
<dd>Extract the payload from the BFB.</dd> 
<dt><b>repack</b></dt> 
<dd>Extract and build a new BFB for a specific OPN/PSID.</dd> 
<dt><b>info</b></dt> 
<dd>Print version information for components contained in a BFB</dd>
</dl> 
<dl> 
<dt><b>--bfb &lt;BFB&gt;</b></dt> 
<dd>Specify the BFB file (either bf-bundle or bf-fwbundle).  </dd> 
<dt><b>--psid &lt;PSID&gt;</b></dt> 
<dd>Specify the PSID of the DPU for payload extraction.  </dd> 
<dt><b>--opn &lt;OPN&gt;</b></dt> 
<dd>Specify the OPN of the DPU for payload extraction.  </dd> 
<dt><b>--all</b></dt> 
<dd>Extract or repack for all applicable configurations.  </dd> 
<dt><b>-p, --profile &lt;Profile&gt;</b></dt> 
<dd>Specify a configuration profile.  </dd> 
<dt><b>-o, --output-dir &lt;dir&gt;</b></dt> 
<dd>Specify the directory where results will be stored.  </dd> 
<dt><b>-f, --output-format &lt;format&gt;</b></dt> 
<dd>Specify the output BFB format (bundle, flat). &quot;bundle&quot; format is the format for DPU mode (default). &quot;flat&quot; format is the format for NIC mode.  </dd> 
<dt><b>-B, --output-bfb &lt;bfb&gt;</b></dt> 
<dd>Specify output BFB file name. The default for bundle format: bf-fwbundle-&lt;version&gt;-prod-&lt;OPN&gt;.bfb The default for flat format: bf-fwbundle-&lt;version&gt;-prod-&lt;OPN&gt;.flat.bfb  </dd> 
<dt><b>-j, --json</b></dt> 
<dd>Print version information in JSON format  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose mode for detailed output.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Extract payload from a BFB for a specific PSID:</p>
<p>bfb-tool extract --bfb bf-fwbundle-2.9.2-40_25.02-prod.bfb --psid MT_0000001070</p>
<p>Repack a BFB for a specific OPN:</p>
<p>bfb-tool repack --bfb bf-fwbundle-2.9.2-40_25.02-prod.bfb --opn 900-9D3B6-F2SV-PA0_Ax</p>
 <h2>SEE ALSO</h2>
<p>mlx-mkbfb(8)</p>
 <h2>AUTHOR</h2>
<p>Written by Vladimir Sokolovsky &lt;vlad@nvidia.com&gt;</p>
