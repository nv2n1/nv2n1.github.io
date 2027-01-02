---
title: "Munin::Master::LimitsOld(3)"
name: "munin-master-limitsold"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-limitsold/"
description: "Munin::Master::LimitsOld – Abstract base class for workers."
---

<p>Munin::Master::LimitsOld – Abstract base class for workers.</p> <h2>SYNOPSIS</h2>
<p>This is Munin::Master::LimitsOld, a minimal package shell to make munin-limits modular (so it can be loaded persistently in a daemon for example) without making it object oriented yet. The non-'old' module will feature proper object orientation like munin-update and will have to wait until later.</p><p>Get a list of severities, and return a sorted, lower cased, unique and validated list of severities.</p><p>Expects and returns an array reference.</p><p>If none of the severities given are on the allowed_severities list, it will return a reference to an empty array.</p>
