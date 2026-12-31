---
title: "semanage-dontaudit(8)"
name: "semanage-dontaudit"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-dontaudit/"
description: "semanage-dontaudit – SELinux Policy Management dontaudit tool"
---

<p><b>semanage-dontaudit - SELinux Policy Management dontaudit tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage dontaudit [-h] [-S STORE] [-N] {on,off}</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage dontaudit</b> toggles whether or not dontaudit rules will be in the policy. Policy writers use dontaudit rules to cause confined applications to use alternative paths. Dontaudit rules are denied but not reported in the logs. Sometimes dontaudit rules can cause bugs in applications but policy writers will not realize it since the AVC is not audited. Turn off dontaudit rules with this command to see if the kernel is blocking an access.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload the policy after commit  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Turn off dontaudit rules
# semanage dontaudit off
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
