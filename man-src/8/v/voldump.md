---
title: "voldump(8)"
name: "voldump"
section: "8"
letter: "v"
url: "/docs/linux/man/8-voldump/"
description: "voldump – Dump an AFS volume without using the Volume Server"
---

<p>voldump – Dump an AFS volume without using the Volume Server</p> <h2>SYNOPSIS</h2>
<p>voldump -part &lt;partition&gt; -volumeid &lt;volume id&gt; [-file &lt;dump file&gt;] [-time &lt;dump from time&gt;] [-pad-errors] [-verbose] [-help]</p><p>voldump -p &lt;partition&gt; -vo &lt;volume id&gt; [-f &lt;dump file&gt;] [-time &lt;dump from time&gt;] [-ve] [-h]</p><h2>DESCRIPTION</h2>
<p><b>voldump</b> dumps an AFS volume in the format used by <b>vos dump</b> without using the Volume Server. It must be run on the file server machine and usually must be run as the superuser &quot;root&quot; to have permissions to read the file server data. It's primary use is to recover data from a file server machine where the Volume Server cannot be started for some reason.</p>
<p>The dump output will go to standard output, or to a file if <b>-file</b> is specified. <b>vos restore</b> can be used to load the resulting dump into a new AFS volume. <b>voldump</b> always does a full dump.</p> <h2>CAUTIONS</h2>
<p>Normally, use <b>vos dump</b> instead of this command. <b>voldump</b> is a tool of last resort to try to extract data from the raw data structures stored on the file server machine and is not as regularly tested or used as the normal <b>vos dump</b> implementation.</p>
<p>If the AFS volume being dumped changes while <b>voldump</b> is running, the results may be inconsistent. If the File Server and Volume Server are running, stop them with <b>bos shutdown</b> or a similar method before running this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-part</b> &lt;<i>partition</i>&gt;</dt> 
<dd>Names the partition on which the volume to be dumped is located. <b>voldump</b> does not take the normal full range of ways of specifying a partition. Instead, <i>partition</i> must be either a single letter between &quot;a&quot; and &quot;z&quot;, corresponding to <i>/vicepa</i> through <i>/vicepz</i>, or the full path to the file server partition. &quot;aa&quot; is not recognized; use <i>/vicepaa</i> instead.</dd> 
<dt><b>-volumeid</b> &lt;<i>volume id</i>&gt;</dt> 
<dd>Specifies the ID of the volume to dump. The volume must be specified by numeric ID, not by name.</dd> 
<dt><b>-file</b> &lt;<i>dump file</i>&gt;</dt> 
<dd>Specifies the output file for the dump. If this option is not given, the volume will be dumped to standard output.</dd> 
<dt><b>-time</b> &lt;<i>dump from time</i>&gt;</dt> 
<dd>Specifies whether the dump is full or incremental. Omit this argument to create a full dump, or provide one of the valid values listed in <b>vos_dump</b>(1).</dd> 
<dt><b>-pad-errors</b></dt> 
<dd>When reading vnode data from disk, if <b>voldump</b> encounters an I/O error or unexpected EOF, by default <b>voldump</b> will print an error and exit. If <b>-pad-errors</b> is given, instead <b>voldump</b> will pad the unreadable region with NUL bytes, and continue with the dump. <p>This option may be useful when trying to extract data from volumes where the underlying disk is failing, or the volume data is corrupted. Data may be missing from files in the volume in such cases (replaced by NUL bytes), but at least some data may be extracted.</p> </dd> 
<dt><b>-verbose</b></dt> 
<dd>Asks for a verbose trace of the dump process. This trace information will be sent to standard error.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command dumps the volume 1936964939 on the <i>/vicepb</i> partition to the file <i>/tmp/volume.dump</i>:</p>

<pre>    % voldump -part /vicepb -volumeid 1936964939 -file /tmp/volume.dump
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have read access to the file server data stored in the specified partition. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>bos_shutdown</b>(8), <b>restorevol</b>(1), <b>volserver</b>(8), <b>vos_dump</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Russ Allbery &lt;rra@stanford.edu&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Russ Allbery for OpenAFS.</p>
