---
title: "criu-ns(1)"
name: "criu-ns"
section: "1"
letter: "c"
url: "/docs/linux/man/1-criu-ns/"
description: "NAME criu-ns – run criu in different namespaces"
---

<p> <br/> <br/> <b>NAME</b> <br/> criu-ns - run criu in different namespaces</p>
<p> <br/> <br/> <b>SYNOPSIS</b></p>
<p><b>criu-ns</b> <i>dump</i> -t PID [&lt;options&gt;]</p>
<p><b>criu-ns</b> <i>pre-dump</i> -t PID [&lt;options&gt;]</p>
<p><b>criu-ns</b> <i>restore</i> [&lt;options&gt;]</p>
<p><b>criu-ns</b> <i>check</i> [&lt;options&gt;]</p>
<p> <br/> <br/> <b>DESCRIPTION</b></p>
<p>The <b>criu-ns</b> command executes <i>criu</i> in a new PID and mount namespace. The purpose of this wrapper script is to enable restoring a process tree that might require a specific PID that is already used on the system; so called &quot;PID mismatch&quot; problem.</p>
<p> <br/> <br/> <b>SEE ALSO</b></p>
<p><a href="/docs/linux/man/1-nsenter/">nsenter</a>(1) <a href="/docs/linux/man/7-namespaces/">namespaces</a>(7) <a href="/docs/linux/man/8-criu/">criu</a>(8)</p>
<p> <br/> <br/> <b>AUTHOR</b></p>
<p>The CRIU team</p>
