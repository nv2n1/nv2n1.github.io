---
title: "fstrace_lsset(8)"
name: "fstrace_lsset"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_lsset/"
description: "fstrace_lsset – Reports the status of an event set"
---

<p>fstrace_lsset – Reports the status of an event set</p> <h2>SYNOPSIS</h2>
<p>fstrace lsset [-set &lt;set name&gt;+] [-help]</p><p>fstrace lss [-s &lt;set name&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace lsset</b> command displays a list of the available event sets and reports their current status (active, inactive, or dormant).</p>
<p>To change an event set's status, use the <b>fstrace setset</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-set</b> &lt;<i>set name</i>&gt;+</dt> 
<dd>Names the event set for which to display the status. The only acceptable value is &quot;cm&quot;, which is also the default if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output lists the available event sets and the status of each, in the following format:</p>

<pre>   Available sets:
   cm (active | inactive | dormant)
</pre>
<p>where</p>
<dl> 
<dt>active</dt> 
<dd>Indicates that tracing is enabled for the event set, and kernel memory allocated for the corresponding trace log.</dd> 
<dt>inactive</dt> 
<dd>Indicates that tracing is temporarily disabled for the event set, but kernel memory still allocated for the corresponding trace log.</dd> 
<dt>dormant</dt> 
<dd>Indicates that tracing is disabled for the event set, and no kernel memory allocated for the corresponding trace log.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example displays the available event set and its status:</p>

<pre>   # fstrace lsset
   Available sets:
   cm active
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_setset</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
