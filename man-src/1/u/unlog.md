---
title: "unlog(1)"
name: "unlog"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unlog/"
description: "unlog – Discards all of the issuer's tokens"
---

<p>unlog – Discards all of the issuer's tokens</p> <h2>SYNOPSIS</h2>
<p>unlog [-cell &lt;cell name&gt;+] [-help]</p><p>unlog [-c &lt;cell name&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>unlog</b> command by default discards all tokens that the issuer currently holds. To discard tokens for certain cells only, name them with the <b>-cell</b> argument.</p>
<p>Since a token pertains to one client machine only, destroying tokens on one machine has no effect on tokens on another machine.</p> <h2>CAUTIONS</h2>
<p>Specifying one or more cell names can cause a brief authentication outage during which the issuer has no valid tokens in any cell. This is because the command actually discards all tokens and then restores the ones for cells not named by the <b>-cell</b> argument. The outage can sometimes interrupt the operation of jobs that require authentication.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;+</dt> 
<dd>Specifies each cell for to discard the token. If this argument is omitted, the Cache Manager discards all tokens. Provide the fully qualified domain name, or a shortened form, in which case successful resolution depends on the availability of a name resolution service (such as the Domain Name Service or a local host table) at the time the command is issued.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command discards all tokens.</p>

<pre>   % unlog
</pre>
<p>The following command discards only the tokens for the &quot;prod.example.com&quot; and &quot;testcell.example.org&quot; cells.</p>

<pre>   % unlog -cell prod.example.com testcell
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>klog</b>(1), <b>tokens</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
