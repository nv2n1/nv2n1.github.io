---
title: "dafssync-debug_stats(8)"
name: "dafssync-debug_stats"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dafssync-debug_stats/"
description: "fssync-debug_stats – Displays various statistics"
---

<p>fssync-debug_stats – Displays various statistics</p> <h2>SYNOPSIS</h2>
<p>fssync-debug stats -cmd &lt;subcommand&gt; [-arg1 &lt;arg1&gt;] [-arg2 &lt;arg2&gt;] [-reason &lt;sync protocol reason code&gt;] [-programtype &lt;program type code&gt;] [-help]</p><p>fssync-debug s -c &lt;subcommand&gt; [-arg1 &lt;arg1&gt;] [-arg2 &lt;arg2&gt;] [-r &lt;sync protocol reason code&gt;] [-p &lt;program type code&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fssync-debug stats</b> command displays statistics according to the value of the option <b>-cmd</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cmd</b> &lt;<i>subcommand</i>&gt;</dt> 
<dd>Specifies statistics subcommand. Available subcommands are:</dd>
</dl> <ul> <li><b>pkg</b> -- general volume package statistics</li> <li><b>vicep</b> -- vice partition statistics</li> <li><b>hash</b> -- volume hash chain statistics</li> <li><b>hdr</b> -- volume header cache statistics</li> <li><b>vlru</b> -- vlru generation statistics</li> <li><b>help</b> -- display list of available subcommands</li>
</ul> 
<dl> 
<dt><b>-arg1</b> &lt;<i>arg1</i>&gt;</dt> 
<dd>Specifies first optional argument, in the context of the chosen subcommand. For <i>vicep</i> statistics, it specifies partition name; for <i>hash</i> statistics, it specifies hash bucket number; for <i>vlru</i> statistics it specifies vlru generation number.</dd> 
<dt><b>-arg2</b> &lt;<i>arg2</i>&gt;</dt> 
<dd>Specifies second optional argument, in the context of the chose subcommand. Currently, none of the subcommands use it.</dd> 
<dt><b>-reason</b> &lt;<i>sync protocol reason code</i>&gt;</dt> 
<dd>Specifies numeric sync protocol reason code. Available codes are listed in OpenAFS source file <i>src/vol/fssync_inline.h</i>. For SYNC_REASON_NONE, use <b>-reason </b><b><i>0</i></b>.</dd> 
<dt><b>-programtype</b> &lt;<i>program type code</i>&gt;</dt> 
<dd>Specifies program type code. Permitted values are <i>fileServer</i>, <i>volumeUtility</i>, <i>salvager</i>, <i>salvageServer</i>, <i>volumeServer</i> and <i>volumeSalvager</i>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have write access to the file server. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>fssync-debug_header</b>(8), <b>fssync-debug_query</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Davor Ocelic &lt;docelic@spinlocksolutions.com&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Davor Ocelic for OpenAFS, based on documentation from Steven Jenkins, Tom Keiser and Simon Wilkinson.</p>
