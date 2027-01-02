---
title: "FCGI::ProcManager::Constrained(3)"
name: "fcgi-procmanager-constrained"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-procmanager-constrained/"
description: "FCGI::ProcManager::Constrained – Process manager with constraints"
---

<p>FCGI::ProcManager::Constrained – Process manager with constraints</p> <h2>SYNOPSIS</h2>
<pre><code>    $ENV{PM_MAX_REQUESTS} = 1000;
    $ENV{PM_SIZECHECK_NUM_REQUESTS} = 10;
    $ENV{PM_MAX_SIZE} = 4096;</code></pre><h2>DESCRIPTION</h2>
<p>Subclass of FCGI::ProcManager which adds checks for memory limits like Apache::SizeLimit.</p> <h2>AUTHORS, COPYRIGHT AND LICENSE</h2>
<p>See FCGI::ProcManager.</p>
