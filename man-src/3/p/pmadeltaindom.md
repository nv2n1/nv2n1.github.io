---
title: "pmaDeltaInDom(3)"
name: "pmadeltaindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmadeltaindom/"
description: "pmaDeltaInDom – generate a ``delta indom'' if two observations of an instance domain are different"
---

<p><b>pmaDeltaInDom</b> - generate a ``delta indom'' if two observations of an instance domain are different</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>int pmaDeltaInDom(__pmLogInDom *<i>old</i>, <br/> __pmLogInDom *<i>new</i>, __pmLogInDom *<i>new_delta</i>); <br/>
</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Checks if two observations of the same instance domain are identical, and if they are <b>not</b>, tries to generate a ``delta indom'' to describe the differences.</p>
<p>The code assumes (a) <i>old</i>-&gt;<i>indom</i> == <i>new</i>-&gt;<i>indom</i> and (b) both the instance domains are sorted in ascending internal instance identifier sequence; see <b>pmaSortInDom</b>(3) to see how to make the second condition true.</p>
<p>The ``delta indom'' format is only supported for Version 3 archives and it is the caller's responsibility to determine if calling <b>pmaDeltaInDom</b> is appropriate, rather than calling <b>pmaSameInDom</b>(3) which is the preferred method for V2 archives.</p>
<p><b>pmaDeltaInDom</b> returns 0 if the <i>old</i> and <i>new</i> instance domains are the same.</p>
<p>A return value of 1 indicates that the instance domains are different and the ``delta indom'' format is <b>not</b> more efficient; in this case <i>new_delta</i> is not modified.</p>
<p>A return value of 2 indicates that the instance domains are different and <i>new_delta</i> has been set up to describe the ``delta indom'' encoding of the differences; in this case the caller is responsible for freeing <i>new_delta</i>-&gt;<i>instlist</i> and <i>new_delta</i>-&gt;<i>namelist.</i></p>
<p>The instance domains are considered different if any of the following hold:</p>
<dl> 
<dt>1.</dt> 
<dd><i>old</i>-&gt;<i>numinst</i> != <i>new</i>-&gt;<i>numinst</i></dd> 
<dt>2.</dt> 
<dd>For some i, <i>old</i>-&gt;<i>instlist</i>[<i>i</i>]<i> != </i>new<i>-&gt;</i>instlist<i>[</i>i<i>]</i></dd> 
<dt>3.</dt> 
<dd>For some i, the strings pointed to by <i>old</i>-&gt;<i>namelist</i>[<i>i</i>] and <i>new</i>-&gt;<i>instlist</i>[<i>i</i>] are not identical</dd>
</dl> <h2>DELTA INDOM FORMAT</h2>
<p>As for a regular instance domain, <i>new_delta</i>-&gt;<i>numinst</i> defines the number of instance specifications.</p>
<p>If <i>new_delta</i>-&gt;<i>namelist</i>[<i>i</i>] == NULL then the instance identified by <i>new_delta</i>-&gt;<i>instlist</i>[<i>i</i>] has been <b>deleted</b> from the instance domain.</p>
<p>If <i>new_delta</i>-&gt;<i>namelist</i>[<i>i</i>] != NULL then the instance identified by <i>new_delta</i>-&gt;<i>instlist</i>[<i>i</i>] has been <b>added</b> to the instance domain.</p>
<p>Because the ``delta indom'' is only likely to have short-term relevance to the caller, the <i>new_delta</i>-&gt;<i>namelist</i>[<i>i</i>] entries that are not NULL will point back into <i>old</i>-&gt;<i>namelist</i>[<i>j</i>] or <i>new</i>-&gt;<i>namelist</i>[<i>k</i>] and so <i>old</i> and <i>new</i> should not be freed until the caller has finished with <i>new_delta</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmaSortInDom</b>(3) and <b>pmaSameInDom</b>(3).</p>
