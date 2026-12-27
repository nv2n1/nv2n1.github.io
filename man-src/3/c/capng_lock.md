---
title: "capng_lock(3)"
name: "capng_lock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_lock/"
description: "capng_lock – lock the current process capabilities settings"
---

<p>capng_lock – lock the current process capabilities settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_lock(void);</code></pre><h2>DESCRIPTION</h2>
<p>capng_lock will take steps to prevent children of the current process to regain full privileges if the uid is 0. This should be called while possessing the CAP_SETPCAP capability in the kernel. This function will do the following if permitted by the kernel:</p>
<dl> 
<dt>•</dt> 
<dd>Set the NOROOT option on for PR_SET_SECUREBITS.</dd> 
<dt>•</dt> 
<dd>Set the NOROOT_LOCKED option to on for PR_SET_SECUREBITS.</dd> 
<dt>•</dt> 
<dd>Set the PR_NO_SETUID_FIXUP option on for PR_SET_SECUREBITS.</dd> 
<dt>•</dt> 
<dd>Set the PR_NO_SETUID_FIXUP_LOCKED option on for PR_SET_SECUREBITS.</dd>
</dl>
<p>It does not enable PR_SET_KEEPCAPS or the KEEP_CAPS/KEEP_CAPS_LOCKED securebits. Existing securebits set by the caller are preserved, including securebits that were added after this version of libcap-ng was built.</p>

 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and a negative number on failure. -1 means a failure reading or updating the securebits. -2 means failure setting PR_SET_NO_NEW_PRIVS. These are additive meaning -3 is a failure of both.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_apply</b>(3), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
