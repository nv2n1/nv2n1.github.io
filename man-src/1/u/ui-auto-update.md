---
title: "ui-auto-update(1)"
name: "ui-auto-update"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-update/"
description: "ui-auto-update – a tool from the ui-auto tool box."
---

<p>ui-auto-update – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-update -H&quot;. This is just a copy for convenience: Update ui-auto enabled projects.</p>
<p>Usage: ui-auto-update [-h|-H] -d -D -c -u -t -T -a -A ID</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -d : Also run for the project's dependencies. <br/> -D : Only run for the project's dependencies. <br/> -c : Also clean project(s). <br/> -u : Also update vc working directories. <br/> -t : Test: Also run the 'check' target. <br/> -T : Test: Also run the 'distcheck' target. <br/> -a : 'All project updates' shortcut. (implies c u) <br/> -A : 'All project updates w/ dependencies' shortcut. (implies d c u)</p>
<p>Positionals: <br/> ID : A project id as configured in '~/.ui-auto.conf'.</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>
