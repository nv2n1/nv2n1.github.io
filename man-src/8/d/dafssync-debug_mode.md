---
title: "dafssync-debug_mode(8)"
name: "dafssync-debug_mode"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dafssync-debug_mode/"
description: "fssync-debug_mode – Changes volume attach mode (FSYNC_VOL_NEEDVOLUME opcode)"
---

<p>fssync-debug_mode – Changes volume attach mode (FSYNC_VOL_NEEDVOLUME opcode)</p> <h2>SYNOPSIS</h2>
<p>fssync-debug mode -volumeid &lt;volume ID&gt; [-partition &lt;exact partition name&gt;] [-reason &lt;sync protocol reason code&gt;] [-programtype &lt;program type code&gt;] [-help]</p><p>fssync-debug mod -v &lt;volume ID&gt; [-pa &lt;exact partition name&gt;] [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><p>fssync-debug needvolume -v &lt;volume ID&gt; [-pa &lt;exact partition name&gt;] [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><p>fssync-debug n -v &lt;volume ID&gt; [-pa &lt;exact partition name&gt;] [-r &lt;sync protocol reason code&gt;] [-pr &lt;program type code&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fssync-debug mode</b> command changes volume attach mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-volumeid</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the numeric volume ID. Volume names are not permitted.</dd> 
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
<p><b>fssync-debug_attach</b>(8), <b>fssync-debug_detach</b>(8), <b>fssync-debug_callback</b>(8), <b>fssync-debug_online</b>(8), <b>fssync-debug_offline</b>(8), <b>fssync-debug_error</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Davor Ocelic &lt;docelic@spinlocksolutions.com&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Davor Ocelic for OpenAFS, based on documentation from Steven Jenkins, Tom Keiser and Simon Wilkinson.</p>
