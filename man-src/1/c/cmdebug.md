---
title: "cmdebug(1)"
name: "cmdebug"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmdebug/"
description: "cmdebug – Reports the status of a host Cache Manager"
---

<p>cmdebug – Reports the status of a host Cache Manager</p> <h2>SYNOPSIS</h2>
<p>cmdebug -servers &lt;machine&gt; [-port &lt;IP port&gt;] [-long] [-refcounts] [-callbacks] [-ctime] [-addrs] [-cache] [-cellservdb] [-help]</p><p>cmdebug -s &lt;machine&gt; [-p &lt;IP port&gt;] [-l] [-r] [-cal] [-ct] [-a] [-cac] -ce] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>cmdebug</b> command displays information about the Cache Manager and client cache status on a local or remote AFS client machine. By default, it displays all locked cache entries, but other information can be requested via various options.</p> <h2>CAUTIONS</h2>
<p>The <b>-ctime</b> option is only available with OpenAFS version 1.4.7 and later or version 1.5.28 or later. This option can be used to gather information from any version of the Unix OpenAFS client, but can only query Windows clients running OpenAFS version 1.5.28 or later.</p>
<p>The <b>-cellservdb</b> option is only available with OpenAFS version 1.4.7 and later or version 1.5.31 or later. This option can be used to gather information from any version of the Unix OpenAFS client, but can only query Windows clients running OpenAFS version 1.5.31 or later.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-servers</b> &lt;<i>machine</i>&gt;</dt> 
<dd>Names the client machine for which to display Cache Manager status. Provide the machine's IP address in dotted decimal format, its fully qualified host name (for example, <b>fs1.example.com</b>), or the shortest abbreviated form of its host name that distinguishes it from other machines. Successful use of an abbreviated form depends on the availability of a name resolution service (such as the Domain Name Service or a local host table) at the time the command is issued.</dd> 
<dt><b>-port</b> &lt;<i>IP port</i>&gt;</dt> 
<dd>Identifies the port on which to contact the Cache Manager. By default, the standard port 7001 is used, so this option is very rarely needed.</dd> 
<dt><b>-long</b></dt> 
<dd>Reports on all lock statuses and all cache entries, rather than only locked cache entries. Do not use this option with <b>-refcounts</b>, <b>-callbacks</b>, <b>-addrs</b>, <b>-cache</b>, or <b>-cellservdb</b>.</dd> 
<dt><b>-refcounts</b></dt> 
<dd>Reports only those cache entries with non-zero reference counts. Do not use this option with <b>-long</b>, <b>-callbacks</b>, <b>-addrs</b>, or <b>-cache</b>.</dd> 
<dt><b>-callbacks</b></dt> 
<dd>Reports only those cache entries with callbacks. Do not use this option with <b>-long</b>, <b>-refcounts</b>, <b>-addrs</b>, or <b>-cache</b>.</dd> 
<dt><b>-ctime</b></dt> 
<dd>Causes entry expiration times to be shown in human-readable format. Do not use this option with <b>-addrs</b> or <b>-cache</b>.</dd> 
<dt><b>-addrs</b></dt> 
<dd>Rather than showing any cache entries, displays the interfaces the Cache Manager answers on, including their netmasks and MTUs. This is useful for analyzing clients that are multihomed and identifying problems with netmasks or MTU settings. Do not use this option with <b>-long</b>, <b>-refcounts</b>, <b>-callbacks</b>, or <b>-cache</b>.</dd> 
<dt><b>-cache</b></dt> 
<dd>Rather than showing any cache entries, displays the cache configuration for the client machine. The information displayed is essentially the information that can be configured via parameters to <b>afsd</b>. Do not use this option with <b>-long</b>, <b>-refcounts</b>, <b>-callbacks</b>, or <b>-addrs</b>.</dd> 
<dt><b>-cellservdb</b></dt> 
<dd>Lists all known volume location database records in a CellServDB-compatible format. This includes all records in memory, including those from the CellServDB file, DNS SRV or AFSDB records, and the <b>fs newcell</b> command. This option could be used to see if a client has the latest copy of the CellServDB file. Do not use this option with <b>-long</b>, <b>-refcounts</b>, <b>-callbacks</b>, or <b>-cache</b>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Displays all of the locked cache entries on &quot;client1&quot;:</p>

<pre>    % cmdebug client1
</pre>
<p>Displays the cache configuration for &quot;client1.example.com&quot;:</p>

<pre>    % cmdebug client1.example.com -cache
</pre>
<p>Displays all cache entries for &quot;client2.example.com&quot;:</p>

<pre>    % cmdebug client2.example.com -long
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>CellServDB</b>(5), <b>fs_newcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Russ Allbery &lt;rra@stanford.edu&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Russ Allbery for OpenAFS.</p>
