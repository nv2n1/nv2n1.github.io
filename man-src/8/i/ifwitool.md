---
title: "ifwitool(8)"
name: "ifwitool"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifwitool/"
description: "ifwitool – Utility for IFWI manipulation"
---

<p>ifwitool – Utility for IFWI manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>ifwitool [-h]
ifwitool FILE COMMAND [PARAMETERS]</code></pre><h2>DESCRIPTION</h2>
<p>ifwitool Utility for IFWI manipulation</p> <h2>COMMANDS</h2>
<pre><b>add</b> -f FILE -n NAME [-d -e ENTRY] [-s]
<b>create</b> -f FILE [-s]
<b>delete</b> -n NAME [-s]
<b>extract</b> -f FILE -n NAME [-d -e ENTRY] [-s]
<b>print</b> [-d] [-s]
<b>replace</b> -f FILE -n NAME [-d -e ENTRY] [-s]</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> FILE</dt> 
<dd>File to read/write/create/extract</dd> 
<dt><b>-s</b></dt> 
<dd>Use the second Logical Boot Partition</dd> 
<dt><b>-d</b></dt> 
<dd>Perform directory operation</dd> 
<dt><b>-e</b> ENTRY</dt> 
<dd>Name of directory entry to operate on</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose level</dd> 
<dt><b>-h</b></dt> 
<dd>Help message</dd> 
<dt><b>-n</b> NAME</dt> 
<dd>Name of sub-partition to operate on</dd> 
<dt>NAME should be one of:</dt> 
<dd> <pre>SMIP(SMIP)
RBEP(CSE_RBE)
FTPR(CSE_BUP)
UCOD(Microcode)
IBBP(Bootblock)
S_BPDT(S-BPDT)
OBBP(OEM boot block)
NFTP(CSE_MAIN)
ISHP(ISH)
DLMP(CSE_IDLM)
IFP_OVERRIDE(IFP_OVERRIDE)
DEBUG_TOKENS(Debug Tokens)
UFS_PHY(UFS Phy)
UFS_GPP(UFS GPP)
PMCP(PMC firmware)
IUNP(IUNIT)
NVM_CONFIG(NVM Config)
UEP(UEP)
UFS_RATE_B(UFS Rate B Config)</pre> </dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
