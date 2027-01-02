---
title: "dafssync-debug_vgcscan(8)"
name: "dafssync-debug_vgcscan"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dafssync-debug_vgcscan/"
description: "fssync-debug_vgcscan – Force a VG cache rescan (FSYNC_VG_SCAN opcode)"
---

<p>fssync-debug_vgcscan – Force a VG cache rescan (FSYNC_VG_SCAN opcode)</p> <h2>SYNOPSIS</h2>
<p>fssync-debug vgcscan -partition &lt;exact partition name&gt; [-reason &lt;sync protocol reason code&gt;] [-programtype &lt;program type code&gt;] [-help]</p><p>fssync-debug vgcscan -pa &lt;exact partition name&gt; [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fssync-debug vgcscan</b> command forces a rescan of the volume group cache (VGC) for a particular partition.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-partition</b> &lt;<i>exact partition name</i>&gt;</dt> 
<dd>Specifies the exact partition name (e.g. <i>/vicepa</i>). Abbreviations are not permitted.</dd> 
<dt><b>-reason</b> &lt;<i>sync protocol reason code</i>&gt;</dt> 
<dd>Specifies numeric sync protocol reason code. Available codes are listed in OpenAFS source file <i>src/vol/fssync_inline.h</i>. For SYNC_REASON_NONE, use <b>-reason </b><b><i>0</i></b>.</dd> 
<dt><b>-programtype</b> &lt;<i>program type code</i>&gt;</dt> 
<dd>Specifies program type code. Permitted values are <i>fileServer</i>, <i>volumeUtility</i>, <i>salvager</i>, <i>salvageServer</i>, <i>volumeServer</i> and <i>volumeSalvager</i>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have write access to the file server. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>fssync-debug_vgcadd</b>(8), <b>fssync-debug_vgcdel</b>(8), <b>fssync-debug_vgcquery</b>(8), <b>fssync-debug_vgcscanall</b>(8),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Sine Nomine Associates</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Andrew Deason and Davor Ocelic for OpenAFS.</p>
