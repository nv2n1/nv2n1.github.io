---
title: "bos_getrestricted(8)"
name: "bos_getrestricted"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_getrestricted/"
description: "bos_getrestricted – Displays whether a bos server is restricted or not"
---

<p>bos_getrestricted – Displays whether a bos server is restricted or not</p> <h2>SYNOPSIS</h2>
<pre><code>bos getrestricted -server &lt;machine name&gt; [-cell &lt;cell name&gt;]
[-noauth] [-localauth] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The bos getrestricted command shows whether the server machine named by the <b>-server</b> argument is running in restricted mode.</p>
<p>Restricted mode limits access to certain bos commands. See <b>bos_setrestricted</b>(8) for details of which commands are disabled by restricting a server.</p>
<p>Use the <b>bos setrestricted</b> command to restrict, or un-restrict, a server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine for which to display the restart times. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output consists of a single line</p>

<pre>   Restricted mode is &lt;val&gt;
</pre>
<p>Where &lt;val&gt; is &quot;on&quot; or &quot;off&quot;</p> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>bos</b>(8), <b>bos_setrestricted</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Simon Wilkinson &lt;simon@sxw.org.uk&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Simon Wilkinson for OpenAFS.</p>
