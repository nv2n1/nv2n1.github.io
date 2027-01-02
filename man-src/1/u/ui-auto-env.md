---
title: "ui-auto-env(1)"
name: "ui-auto-env"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-env/"
description: "ui-auto-env – a tool from the ui-auto tool box."
---

<p>ui-auto-env – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-env -H&quot;. This is just a copy for convenience: Produce shell code to taint the environment to use ui-auto enabled projects.</p>
<p>Usage: ui-auto-env [-h|-H] -d -p -D -I -E arg -S arg ID</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -d : Also run for the project's dependencies. <br/> -p : Also set the path of the project as cwd. <br/> -D : Only run for the project's dependencies. <br/> -I : Information on a project's configuration in '~/.ui-auto.conf'. <br/> -E arg: Exports to produce, given as space-separated list. ['PATH LD_LIBRARY_PATH CFLAGS CXXFLAGS LDFLAGS ACLOCAL'] <br/> Supported='PATH LD_LIBRARY_PATH CFLAGS CXXFLAGS LDFLAGS ACLOCAL'. <br/> -S arg: Shell syntax to use. Supported: posix. ['posix']</p>
<p>Positionals: <br/> ID : A project id as configured in '~/.ui-auto.conf'.</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>
