---
title: "hub-sync(1)"
name: "hub-sync"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-sync/"
description: "hub-sync – Fetch git objects from upstream and update local branches."
---

<p>hub-sync – Fetch git objects from upstream and update local branches.</p> <h2>SYNOPSIS</h2>
<p>hub sync [--color]</p><ul> <li>If the local branch is outdated, fast-forward it;  </li> <li>If the local branch contains unpushed work, warn about it;  </li> <li>If the branch seems merged and its upstream branch was deleted, delete it.</li>
</ul><p>If a local branch does not have any upstream configuration, but has a same-named branch on the remote, treat that as its upstream branch.</p><h2>OPTIONS</h2>
<p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-fetch/">git-fetch</a>(1)</p>
