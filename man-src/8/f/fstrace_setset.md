---
title: "fstrace_setset(8)"
name: "fstrace_setset"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_setset/"
description: "fstrace_setset – Sets the status of an event set"
---

<p>fstrace_setset – Sets the status of an event set</p> <h2>SYNOPSIS</h2>
<p>fstrace setset [-set &lt;set name&gt;+] [-active] [-inactive] [-dormant] [-help]</p><p>fs sets [-s &lt;set name&gt;+] [-a] [-i] [-d] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace setset</b> command sets the status of the &quot;cm&quot; kernel event set on the local machine, which determines whether trace messages are recorded in the log buffer in kernel memory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-set</b> &lt;<i>set name</i>&gt;+</dt> 
<dd>Names the event set for which to set the status. The only acceptable value &quot;cm&quot;, which is also the default if this argument is omitted.</dd> 
<dt><b>-active</b></dt> 
<dd>Enables tracing for the event set and allocates kernel memory for the associated trace log buffer. Provide one of this flag, the <b>-inactive</b> flag, or the <b>-dormant</b> flag.</dd> 
<dt><b>-inactive</b></dt> 
<dd>Temporarily disables tracing for the event set, but does not change the allocation of kernel memory for the associated trace log buffer. Provide one of this flag, the <b>-active</b> flag, or the <b>-dormant</b> flag.</dd> 
<dt><b>-dormant</b></dt> 
<dd>Disables tracing for the event set and frees the kernel memory previously allocated for the associated trace log buffer. Provide one of this flag, the <b>-active</b> flag, or the <b>-inactive</b> flag.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example sets the cm event set's status to inactive:</p>

<pre>   # fstrace setset -set cm -inactive
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_lsset</b>(8), <b>fstrace_setlog</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
