---
title: "rctl_remove_rule(2)"
name: "rctl_remove_rule"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rctl_remove_rule/"
description: "rctl_add_rule, rctl_get_limits, rctl_get_racct, rctl_get_rules, rctl_remove_rule – manipulate and query the resource limits database"
---

<p><code>rctl_add_rule</code>, <code>rctl_get_limits</code>, <code>rctl_get_racct</code>, <code>rctl_get_rules</code>, <code>rctl_remove_rule</code> – manipulate and query the resource limits database</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/rctl.h&gt;
int
rctl_add_rule(const char *inbufp, size_t inbuflen, char *outbufp, size_t outbuflen);
int
rctl_get_limits(const char *inbufp, size_t inbuflen, char *outbufp, size_t outbuflen);
int
rctl_get_racct(const char *inbufp, size_t inbuflen, char *outbufp, size_t outbuflen);
int
rctl_get_rules(const char *inbufp, size_t inbuflen, char *outbufp, size_t outbuflen);
int
rctl_remove_rule(const char *inbufp, size_t inbuflen, char *outbufp, size_t outbuflen);</code></pre><h2>DESCRIPTION</h2>
<p>These system calls are used to manipulate and query the resource limits database. For all functions, <var>inbuflen</var> refers to the length of the buffer pointed to by <var>inbufp</var> and <var>outbuflen</var> refers to the length of the buffer pointed to by <var>outbufp</var>.</p>
<p>The <code>rctl_add_rule</code>() function adds the rule pointed to by <var>inbufp</var> to the resource limits database. The <var>outbufp</var> and <var>outbuflen</var> arguments are unused. Rule format is as described in rctl(8), with exceptions noted in the RULES AND FILTERS section.</p>
<p>The <code>rctl_get_limits</code>() function returns in <var>outbufp</var> a comma-separated list of rules that apply to the process that matches the filter specified in <var>inbufp</var>. This includes rules with a subject of the process itself as well as rules with a different subject (such as user or loginclass) that apply to the process.</p>
<p>The <code>rctl_get_racct</code>() function returns resource usage information for a given subject. The subject is specified by passing a filter in <var>inbufp</var>. Filter syntax is as described in rctl(8), with exceptions noted in the RULES AND FILTERS section. A comma-separated list of resources and the amount used of each by the specified subject is returned in <var>outbufp</var>. The resource and amount is formatted as &quot;resource=amount&quot;.</p>
<p>The <code>rctl_get_rules</code>() function returns in <var>outbufp</var> a comma-separated list of rules from the resource limits database that match the filter passed in <var>inbufp</var>. Filter syntax is as described in rctl(8), with exceptions noted in the RULES AND FILTERS section. A filter of <var>::</var> may be passed to return all rules.</p>
<p>The <code>rctl_remove_rule</code>() function removes all rules matching the filter passed in <var>inbufp</var> from the resource limits database. Filter syntax is as described in rctl(8), with exceptions noted in the RULES AND FILTERS section. <var>outbufp</var> and <var>outbuflen</var> are unused.</p> <h2>RULES AND FILTERS</h2>
<p>This section explains how the rule and filter format described in rctl(8) differs from the format passed to the system calls themselves. The rctl tool provides several conveniences that the system calls do not. When using the system call:</p>
<ul> <li>The subject must be fully specified. For example, abbreviating ‘<code>user</code>’ to ‘<code>u</code>’ is not acceptable.</li> <li>User and group IDs must be numeric. For example, ‘<code>root</code>’ must be expressed as ‘<code>0</code>’.</li> <li>Units are not permitted on resource amounts. For example, a quantity of 1024 bytes must be expressed as ‘<code>1024</code>’ and not ‘<code>1k</code>’.</li>
</ul> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The rctl system calls may fail if:</p>
<dl> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>RACCT/RCTL support is not present in the kernel or the <var>kern.racct.enable</var> sysctl is 0.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The rule or filter passed in <var>inbufp</var> is invalid.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>User has insufficient privileges to carry out the requested operation.</dd> 
<dt>[<code>E2BIG</code>]</dt> 
<dd><var>inbufp</var> or <var>outbufp</var> are too large.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>No process matched the provided rule or filter.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The loginclass or jail name specified is too long.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The rule amount is outside of the allowable range or <var>outbufp</var> is too small.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>The requested operation is not supported for the given rule or filter.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd><var>inbufp</var> or <var>outbufp</var> refer to invalid addresses.</dd>
</dl> <h2>SEE ALSO</h2>
<p>rctl(8)</p> <h2>HISTORY</h2>
<p>The rctl family of system calls appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The rctl system calls were developed by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from the FreeBSD Foundation. This manual page was written by Eric Badger &lt;<a href="mailto:badger@FreeBSD.org">badger@FreeBSD.org</a>&gt;.</p>
