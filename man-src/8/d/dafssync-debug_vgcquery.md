---
title: "dafssync-debug_vgcquery(8)"
name: "dafssync-debug_vgcquery"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dafssync-debug_vgcquery/"
description: "fssync-debug_vgcquery – Displays VG cache contents (FSYNC_VG_QUERY opcode)"
---

<p>fssync-debug_vgcquery – Displays VG cache contents (FSYNC_VG_QUERY opcode)</p> <h2>SYNOPSIS</h2>
<p>fssync-debug vgcquery -partition &lt;exact partition name&gt; -volumeid &lt;volume ID&gt; [-reason &lt;sync protocol reason code&gt;] [-programtype &lt;program type code&gt;] [-help]</p><p>fssync-debug vgcq -pa &lt;exact partition name&gt; -v &lt;volume ID&gt; [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><p>fssync-debug vgcqry -pa &lt;exact partition name&gt; -v &lt;volume ID&gt; [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fssync-debug vgcquery</b> command displays an entry from the volume group cache (VGC), and possibly starts a VGC scan if appropriate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-partition</b> &lt;<i>exact partition name</i>&gt;</dt> 
<dd>Specifies the exact partition name (e.g. <i>/vicepa</i>). Abbreviations are not permitted.</dd> 
<dt><b>-volumeid</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the numeric volume ID. Volume names are not permitted.</dd> 
<dt><b>-reason</b> &lt;<i>sync protocol reason code</i>&gt;</dt> 
<dd>Specifies numeric sync protocol reason code. Available codes are listed in OpenAFS source file <i>src/vol/fssync_inline.h</i>. For SYNC_REASON_NONE, use <b>-reason </b><b><i>0</i></b>.</dd> 
<dt><b>-programtype</b> &lt;<i>program type code</i>&gt;</dt> 
<dd>Specifies program type code. Permitted values are <i>fileServer</i>, <i>volumeUtility</i>, <i>salvager</i>, <i>salvageServer</i>, <i>volumeServer</i> and <i>volumeSalvager</i>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have write access to the file server. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>fssync-debug_vgcadd</b>(8), <b>fssync-debug_vgcdel</b>(8), <b>fssync-debug_vgcscan</b>(8), <b>fssync-debug_vgcscanall</b>(8),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Sine Nomine Associates</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Andrew Deason and Davor Ocelic for OpenAFS.</p>
