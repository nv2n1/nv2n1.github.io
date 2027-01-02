---
title: "mme(1)"
name: "mme"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mme/"
description: "mme – Qualcomm Atheros vendor-specific message enumerator"
---

<p>mme – Qualcomm Atheros vendor-specific message enumerator</p>
 <h2>SYNOPSIS</h2>
<pre><code>mme [options]</code></pre><h2>DESCRIPTION</h2>
<p>Print Atheros vendor-specific message types and names with associated error codes and text on stdout. Output can be printed in various formats such as <b>HTML</b>, <b>CSV</b> and plain text. The plain text format is ideal for searching using a utility like <b>grep</b>.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b></dt> 
<dd>Output in Comma Separated Value (CSV) format. This format is suitable for import into a spreadsheet or database.  </dd> 
<dt>-<b>h</b></dt> 
<dd>Output in Hypertext Markup Language (HTML) format. This format is suitable for inclusion on a basic webpage.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using. See the HomePlug AV Specification for a description of all HomePlug AV message types. See the Qualcomm Atheros INT6000 Firmware Reference Manual for a description of Atheros Vendor Specific message types.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example prints Atheros vendor-specific message codes and names, along with associated error codes and text, on stdout. The output format is plain text because no formatting options were specified on the command line.</p>

<p> <br/> # mme <br/> 0xA005 VS_WR_MEM.CNF 0x14 &quot;Bad Checksum&quot; <br/> 0xA005 VS_WR_MEM.CNF 0x1C &quot;Bad Length&quot; <br/> 0xA005 VS_WR_MEM.CNF 0x38 &quot;Bad Address&quot; <br/> 0xA005 VS_WR_MEM.CNF 0x3C &quot;Bad Data Alignment&quot; <br/> 0xA009 VS_RD_MEM.CNF 0x10 &quot;Bad Offset&quot; <br/> 0xA009 VS_RD_MEM.CNF 0x14 &quot;Bad Length&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x10 &quot;Bad Module ID&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x14 &quot;Bad Image Checksum&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x1C &quot;Bad Image Length&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x38 &quot;Bad Image Load Address&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x3C &quot;Bad Data Alignment&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x40 &quot;Bad Start Address&quot; <br/> 0xA011 VS_GET_NVM.CNF 0x10 &quot;No NVRAM&quot; <br/> 0xA01D VS_RS_DEV.CNF 0x01 &quot;Device Failed to Reset&quot; <br/> 0xA01D VS_RS_DEV.CNF 0x02 &quot;Device Busy&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x10 &quot;Bad Module&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x12 &quot;Bad Length&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x14 &quot;Bad Checksum&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x20 &quot;Bad Offset&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x40 &quot;Operation Blocked&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x50 &quot;Fail to lock NVM&quot; <br/> 0xA025 VS_RD_MOD.CNF 0x10 &quot;Bad Module&quot; <br/> 0xA025 VS_RD_MOD.CNF 0x12 &quot;Bad Length&quot; <br/> 0xA025 VS_RD_MOD.CNF 0x14 &quot;Bad Checksum&quot; <br/> ......</p>

<p>The next example does the same thing but output is piped into the <b>grep</b> utility which selects only those lines containing the substring &quot;<b>0x40</b>&quot;. The result shows that this error code is used by two different Atheros vendor-specific messages.</p>

<p> <br/> # mme | grep &quot;0x40&quot; <br/> 0xA00D VS_ST_MAC.CNF 0x40 &quot;Bad Start Address&quot; <br/> 0xA021 VS_WR_MOD.CNF 0x40 &quot;Operation Blocked&quot; <br/> ......</p>

 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify management message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>efsu</b>(<b>1</b>), <b>hpav</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
