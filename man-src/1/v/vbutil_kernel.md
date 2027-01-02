---
title: "vbutil_kernel(1)"
name: "vbutil_kernel"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vbutil_kernel/"
description: "vbutil_kernel – Utility to sign custom kernels to boot with Chrome OS devices"
---

<p>vbutil_kernel – Utility to sign custom kernels to boot with Chrome OS devices</p> <h2>SYNOPSIS</h2>
<pre><code>futility /usr/bin/vbutil_kernel --pack &lt;file&gt; [PARAMETERS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Key block in .keyblock format</dd> 
<dt><b>--signprivate</b> &lt;file&gt;</dt> 
<dd>Private key to sign kernel data, in .vbprivk format</dd> 
<dt><b>--version</b> &lt;number&gt;</dt> 
<dd>Kernel version</dd> 
<dt><b>--vmlinuz</b> &lt;file&gt;</dt> 
<dd>Linux kernel bzImage file</dd> 
<dt><b>--bootloader</b> &lt;file&gt;</dt> 
<dd>Bootloader stub</dd> 
<dt><b>--config</b> &lt;file&gt;</dt> 
<dd>Command line file</dd> 
<dt><b>--arch</b> &lt;arch&gt;</dt> 
<dd>Cpu architecture (default x86)</dd>
<dd>Optional:</dd></dl>
<dl> 
<dt><b>--kloadaddr</b> &lt;address&gt;</dt> 
<dd>Assign kernel body load address</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification padding size in bytes</dd> 
<dt><b>--vblockonly</b></dt> 
<dd>Emit just the verification blob</dd> 
<dt><b>--flags</b> NUM</dt> 
<dd>Flags to be passed in the header</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--repack</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--signprivate</b> &lt;file&gt;</dt> 
<dd>Private key to sign kernel data, in .vbprivk format</dd> 
<dt><b>--oldblob</b> &lt;file&gt;</dt> 
<dd>Previously packed kernel blob (including verification blob)</dd>
<dd>Optional:</dd></dl>
<dl> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Key block in .keyblock format</dd> 
<dt><b>--config</b> &lt;file&gt;</dt> 
<dd>New command line file</dd> 
<dt><b>--version</b> &lt;number&gt;</dt> 
<dd>Kernel version</dd> 
<dt><b>--kloadaddr</b> &lt;address&gt;</dt> 
<dd>Assign kernel body load address</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification blob size in bytes</dd> 
<dt><b>--vblockonly</b></dt> 
<dd>Emit just the verification blob</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--verify</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Optional:</dd>
</dl>
<dl> 
<dt><b>--signpubkey</b> &lt;file&gt;</dt> 
<dd>Public key to verify kernel keyblock, in .vbpubk format</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print a more detailed report</dd> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Outputs the verified key block, in .keyblock format</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification padding size in bytes</dd> 
<dt><b>--minversion</b> &lt;number&gt;</dt> 
<dd>Minimum combined kernel key version</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--get-vmlinuz</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--vmlinuz-out</b> &lt;file&gt;</dt> 
<dd>vmlinuz image output file</dd>
</dl>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--pack</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Key block in .keyblock format</dd> 
<dt><b>--signprivate</b> &lt;file&gt;</dt> 
<dd>Private key to sign kernel data, in .vbprivk format</dd> 
<dt><b>--version</b> &lt;number&gt;</dt> 
<dd>Kernel version</dd> 
<dt><b>--vmlinuz</b> &lt;file&gt;</dt> 
<dd>Linux kernel bzImage file</dd> 
<dt><b>--bootloader</b> &lt;file&gt;</dt> 
<dd>Bootloader stub</dd> 
<dt><b>--config</b> &lt;file&gt;</dt> 
<dd>Command line file</dd> 
<dt><b>--arch</b> &lt;arch&gt;</dt> 
<dd>Cpu architecture (default x86)</dd>
<dd>Optional:</dd></dl>
<dl> 
<dt><b>--kloadaddr</b> &lt;address&gt;</dt> 
<dd>Assign kernel body load address</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification padding size in bytes</dd> 
<dt><b>--vblockonly</b></dt> 
<dd>Emit just the verification blob</dd> 
<dt><b>--flags</b> NUM</dt> 
<dd>Flags to be passed in the header</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--repack</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--signprivate</b> &lt;file&gt;</dt> 
<dd>Private key to sign kernel data, in .vbprivk format</dd> 
<dt><b>--oldblob</b> &lt;file&gt;</dt> 
<dd>Previously packed kernel blob (including verification blob)</dd>
<dd>Optional:</dd></dl>
<dl> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Key block in .keyblock format</dd> 
<dt><b>--config</b> &lt;file&gt;</dt> 
<dd>New command line file</dd> 
<dt><b>--version</b> &lt;number&gt;</dt> 
<dd>Kernel version</dd> 
<dt><b>--kloadaddr</b> &lt;address&gt;</dt> 
<dd>Assign kernel body load address</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification blob size in bytes</dd> 
<dt><b>--vblockonly</b></dt> 
<dd>Emit just the verification blob</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--verify</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Optional:</dd>
</dl>
<dl> 
<dt><b>--signpubkey</b> &lt;file&gt;</dt> 
<dd>Public key to verify kernel keyblock, in .vbpubk format</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print a more detailed report</dd> 
<dt><b>--keyblock</b> &lt;file&gt;</dt> 
<dd>Outputs the verified key block, in .keyblock format</dd> 
<dt><b>--pad</b> &lt;number&gt;</dt> 
<dd>Verification padding size in bytes</dd> 
<dt><b>--minversion</b> &lt;number&gt;</dt> 
<dd>Minimum combined kernel key version</dd>
</dl>
<p>OR</p>
<p>Usage: futility <i>/usr/bin/vbutil_kernel</i> <b>--get-vmlinuz</b> &lt;file&gt; [PARAMETERS]</p>
<dl> 
 
<dd>Required parameters:</dd>
</dl>
<dl> 
<dt><b>--vmlinuz-out</b> &lt;file&gt;</dt> 
<dd>vmlinuz image output file  </dd>
</dl>
