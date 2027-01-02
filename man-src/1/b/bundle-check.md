---
title: "bundle-check(1)"
name: "bundle-check"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-check/"
description: "bundle-check – Verifies if dependencies are satisfied by installed gems"
---

<p><b>bundle-check</b> - Verifies if dependencies are satisfied by installed gems</p> <h2>SYNOPSIS</h2>
<pre><code>bundle check [--dry-run] [--gemfile=FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>check</b> searches the local machine for each of the gems requested in the Gemfile. If all gems are found, Bundler prints a success message and exits with a status of 0.</p>
<p>If not, the first missing gem is listed and Bundler exits status 1.</p>
<p>If the lockfile needs to be updated then it will be resolved using the gems installed on the local machine, if they satisfy the requirements.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>Locks the [<b>Gemfile(5)</b>][Gemfile(5)] before running the command.</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified gemfile instead of the [<b>Gemfile(5)</b>][Gemfile(5)].  </dd>
</dl>
