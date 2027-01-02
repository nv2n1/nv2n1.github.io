---
title: "smcd-seid(8)"
name: "smcd-seid"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcd-seid/"
description: "smcd-seid – Control the system EID"
---

<p>smcd-seid – Control the system EID</p>

 <h2>SYNOPSIS</h2>
<pre><code>smcd [ OPTIONS ] seid { show | enable | disable | help }</code></pre><h2>DESCRIPTION</h2>
<p>Use the <b>smcd seid</b> command to control the system enterprise ID (EID). You can disable the system EID while at least one user defined EID entry exists. A disabled system EID is automatically enabled when the last user defined EID entry is deleted.</p>
 <h3>smcd seid show</h3>
<p>show the system EID</p>
 <h3>smcd seid enable</h3>
<p>enable the system EID</p>
 <h3>smcd seid disable</h3>
<p>disable the system EID</p>

 <h2>EXAMPLES</h2>
<p>1. Disable the system EID <br/> <b># smcd seid disable</b></p>

 <h2>SEE ALSO</h2>
<p><b>smcd</b>(8), <b>smcr</b>(8)</p>
