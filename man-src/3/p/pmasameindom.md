---
title: "pmaSameInDom(3)"
name: "pmasameindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmasameindom/"
description: "pmaSameInDom – check if two observations of an instance domain are the same`"
---

<p><b>pmaSameInDom</b> - check if two observations of an instance domain are the same`</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>int pmaSameInDom(__pmLogInDom *<i>old</i>, __pmLogInDom *<i>new</i>);</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Checks two observations of the same instance domain are identical. The code assumes (a) <i>old</i>-&gt;<i>indom</i> == <i>new</i>-&gt;<i>indom</i> and (b) both the instance domains are sorted in ascending internal instance identifier sequence; see <b>pmaSortInDom</b>(3) to see how to make the second condition true.</p>
<p><b>pmaSameInDom</b> returns 1 if they are the same, returns 0 otherwise.</p>
<p>The instance domains are considered different if any of the following hold:</p>
<dl> 
<dt>1.</dt> 
<dd><i>old</i>-&gt;<i>numinst</i> != <i>new</i>-&gt;<i>numinst</i></dd> 
<dt>2.</dt> 
<dd>For some i, <i>old</i>-&gt;<i>instlist</i>[<i>i</i>]<i> != </i>new<i>-&gt;</i>instlist<i>[</i>i<i>]</i></dd> 
<dt>3.</dt> 
<dd>For some i, the strings pointed to by <i>old</i>-&gt;<i>namelist</i>[<i>i</i>] and <i>new</i>-&gt;<i>instlist</i>[<i>i</i>] are not identical</dd>
</dl>
<p>For Version 3 archives with &quot;delta indom&quot; support, it is more likely that <b>pmaDeltaInDom</b>(3) is more useful than <b>pmaSameInDom</b>, as the former combines the check for two observations of an instance domain being the same with the optional creation of the &quot;delta indom&quot; format if that is the most efficient encoding.</p> <h2>SEE ALSO</h2>
<p><b>pmaDeltaInDom</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmaSortInDom</b>(3).</p>
