---
title: "dafssync-debug(8)"
name: "dafssync-debug"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dafssync-debug/"
description: "fssync-debug, dafssync-debug – Introduction to the fssync-debug command suite"
---

<p>fssync-debug, dafssync-debug – Introduction to the fssync-debug command suite</p> <h2>DESCRIPTION</h2>
<p>The <b>fssync-debug</b> command suite allows low-level inspection and control of the file server volume packages. The <b>dafssync-debug</b> command suite is identical to <b>fssync-debug</b>, but is built with demand-attach support.</p>
<p>This command suite operates at an extremely low-level and hence requires detailed knowledge of the OpenAFS architecture and code. An understanding of the OpenAFS volume finite-state machine is required before the state of a volume should be manipulated. Indiscriminate use of <b>fssync-debug</b> or <b>dafssync-debug</b> in control mode can lead to extremely bad things occurring. Use with care.</p> <h2>OPTIONS</h2>
<p>The following arguments and flags are available on many commands in the <b>fssync-debug</b> suite. The reference page for each command also lists them, but they may be described here in greater detail.</p>
<dl> 
<dt><b>-volumeid</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the numeric volume ID. Volume names are not permitted.</dd> 
<dt><b>-partition</b> &lt;<i>exact partition name</i>&gt;</dt> 
<dd>Specifies the exact partition name (e.g. <i>/vicepa</i>). Abbreviations are not permitted.</dd> 
<dt><b>-reason</b> &lt;<i>sync protocol reason code</i>&gt;</dt> 
<dd>Specifies numeric sync protocol reason code. Available codes are listed in OpenAFS source file <i>src/vol/fssync_inline.h</i>. For SYNC_REASON_NONE, use <b>-reason </b><b><i>0</i></b>.</dd> 
<dt><b>-programtype</b> &lt;<i>program type code</i>&gt;</dt> 
<dd>Specifies program type code. Permitted values are <i>fileServer</i>, <i>volumeUtility</i>, <i>salvager</i>, <i>salvageServer</i>, <i>volumeServer</i> and <i>volumeSalvager</i>.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have write access to the file server. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>fssync-debug_apropos</b>(8), <b>fssync-debug_attach</b>(8), <b>fssync-debug_callback</b>(8), <b>fssync-debug_detach</b>(8), <b>fssync-debug_error</b>(8), <b>fssync-debug_header</b>(8), <b>fssync-debug_help</b>(8), <b>fssync-debug_leaveoff</b>(8), <b>fssync-debug_list</b>(8), <b>fssync-debug_mode</b>(8), <b>fssync-debug_move</b>(8), <b>fssync-debug_offline</b>(8), <b>fssync-debug_online</b>(8), <b>fssync-debug_query</b>(8), <b>fssync-debug_stats</b>(8), <b>fssync-debug_vgcadd</b>(8), <b>fssync-debug_vgcdel</b>(8), <b>fssync-debug_vgcquery</b>(8), <b>fssync-debug_vgcscan</b>(8), <b>fssync-debug_vgcscanall</b>(8), <b>fssync-debug_vnode</b>(8), <b>fssync-debug_volop</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Davor Ocelic &lt;docelic@spinlocksolutions.com&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Davor Ocelic for OpenAFS, based on documentation from Steven Jenkins, Tom Keiser and Simon Wilkinson.</p>
