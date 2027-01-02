---
title: "innetgr(1)"
name: "innetgr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-innetgr/"
description: "innetgr – Check netgroup membership"
---

<p>innetgr – Check netgroup membership</p>
 <h2>SYNTAX</h2>
<p>innetgr [-d <i>domain</i>] [-h <i>host</i>] [-u <i>user</i>] [-v] &lt;<i>netgroup</i>&gt;</p> <h2>DESCRIPTION</h2>
<p>innetgr checks if the specified user, host or domain is a member of the given netgroup. The program does not produce any output unless the verbose ( -v ) flag is given.</p>
<p>The exit status is 0 if the user/host/doman combination is a member of the given netgroup. Exit status is 1 if the combination is not found in the group, and 2 if one of the arguments are invalid.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--domain &lt;</b><i>domain</i><b>&gt; | -d</b> &lt;<i>domain</i>&gt;</dt> 
<dd>Search in the given domain.</dd> 
<dt><b>--host &lt;</b><i>host name</i><b>&gt; | -h</b> &lt;<i>host name</i>&gt;</dt> 
<dd>Search for the given host name.</dd> 
<dt><b>--user &lt;</b><i>user name</i><b>&gt; | -u</b> &lt;<i>user name</i>&gt;</dt> 
<dd>Search for the given user name.</dd> 
<dt><b>--verbose | -v</b></dt> 
<dd>Enable verbose mode</dd> 
<dt><b>--version | -V</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To check if the current host is listed in the netgroup allhosts, use this command line:</p>
<p>if innetgr -h `uname -n` allhosts ; then echo &quot;Found&quot;; fi</p>
 <h2>CONFORMING TO</h2>
<p>A innetgr program first appeared in NetBSD 1.4.</p> <h2>AUTHORS</h2>
<p>Petter Reinholdtsen &lt;pere@hungry.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-getent/">getent</a>(1) netgroup(1) <a href="/docs/linux/man/3-innetgr/">innetgr</a>(3) <a href="/docs/linux/man/5-netgroup/">netgroup</a>(5) <a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a>(5)</p>
