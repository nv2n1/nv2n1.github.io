---
title: "uts_namespaces(7)"
name: "uts_namespaces"
section: "7"
letter: "u"
url: "/docs/linux/man/7-uts_namespaces/"
description: "uts_namespaces – overview of Linux UTS namespaces"
---

<p>uts_namespaces – overview of Linux UTS namespaces</p> <h2>DESCRIPTION</h2>
<p>UTS namespaces provide isolation of two system identifiers: the hostname and the NIS domain name. These identifiers are set using <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2) and <b><a href="/docs/linux/man/2-setdomainname/">setdomainname</a></b>(2), and can be retrieved using <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), and <b><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></b>(2). Changes made to these identifiers are visible to all other processes in the same UTS namespace, but are not visible to processes in other UTS namespaces.</p>
<p>When a process creates a new UTS namespace using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) or <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) with the <b>CLONE_NEWUTS</b> flag, the hostname and domain name of the new UTS namespace are copied from the corresponding values in the caller's UTS namespace.</p>
<p>Use of UTS namespaces requires a kernel that is configured with the <b>CONFIG_UTS_NS</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1), <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></b>(2), <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)</p>
