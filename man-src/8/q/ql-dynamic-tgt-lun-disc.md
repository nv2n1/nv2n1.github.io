---
title: "ql-dynamic-tgt-lun-disc(8)"
name: "ql-dynamic-tgt-lun-disc"
section: "8"
letter: "q"
url: "/docs/linux/man/8-ql-dynamic-tgt-lun-disc/"
description: "ql-dynamic-tgt-lun-disc – Scans for newly added LUNs."
---

<p>ql-dynamic-tgt-lun-disc – Scans for newly added LUNs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ql-dynamic-tgt-lun-disc [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Dynamic TGT-LUN Discovery Utility</p>
<p>This utility scans for newly added LUNs. After adding new LUNs, you do not need to unload, then load the QLogic FC driver or reboot the system</p>
<p>To begin scanning the LUNs issue following command:</p>
<dl> 
 
<dd># /usr/sbin/ql-dynamic-tgt-lun-disc</dd>
</dl>
<dl> 
<dt><b>-al</b>, <b>--allow-lip</b></dt> 
<dd>LIP is not issued by default, even if it is required for scanning new LUNs Setting this option, allows the utility to issue LIP.</dd> 
<dt><b>-cl</b>, <b>--current-luns</b></dt> 
<dd>Displays LUNS currently present</dd> 
<dt><b>-e</b>, <b>--extended-scan</b></dt> 
<dd>Use this option as &quot;-e | <b>--extended-scan</b>&quot;. to rescan LUNs. This will identify any change in attributes of existing LUNs. This option can be used in combination of scan/refresh or max luns</dd> 
<dt><b>-h</b>, <b>--help</b>, ?</dt> 
<dd>Prints this help message</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Use this option to use the menu driven program</dd> 
<dt><b>-is</b>, <b>--iscsi</b></dt> 
<dd>Use this option to operate on ISCSI HBAs, this option can be used in combination of any other supported option.</dd> 
<dt><b>-m</b>, <b>--max-lun</b></dt> 
<dd>To set the maximum LUNs to be scanned</dd> 
<dt><b>-p</b>, <b>--proc</b></dt> 
<dd>Use PROC file system for LUN scanning</dd> 
<dt><b>-r</b>, <b>--refresh</b></dt> 
<dd>To refresh, that is remove LUNs that are lost use the options &quot;-r|--refresh&quot;. This will remove the LUNs which no more exist.</dd> 
<dt><b>-s</b>, <b>--scan</b> [ <b>-r</b>|--refresh ]</dt> 
<dd>The QLogic LUN scan utility re-scans all the devices connected to the QLogic HBA</dd>
</dl> <h2>SEE ALSO</h2>
<p>ql-lun-state-online(8), ql-hba-snapshot(8), ql-set-cmd-timeout(8)</p>
