---
title: "bundle-pristine(1)"
name: "bundle-pristine"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-pristine/"
description: "bundle-pristine – Restores installed gems to their pristine condition"
---

<p><b>bundle-pristine</b> - Restores installed gems to their pristine condition</p> <h2>SYNOPSIS</h2>
<pre><code>bundle pristine</code></pre><h2>DESCRIPTION</h2>
<p><b>pristine</b> restores the installed gems in the bundle to their pristine condition using the local gem cache from RubyGems. For git gems, a forced checkout will be performed.</p>
<p>For further explanation, <b>bundle pristine</b> ignores unpacked files on disk. In other words, this command utilizes the local <b>.gem</b> cache or the gem's git repository as if one were installing from scratch.</p>
<p>Note: the Bundler gem cannot be restored to its original state with <b>pristine</b>. One also cannot use <b>bundle pristine</b> on gems with a 'path' option in the Gemfile, because bundler has no original copy it can restore from.</p>
<p>When is it practical to use <b>bundle pristine</b>?</p>
<p>It comes in handy when a developer is debugging a gem. <b>bundle pristine</b> is a great way to get rid of experimental changes to a gem that one may not want.</p>
<p>Why use <b>bundle pristine</b> over <b>gem pristine --all</b>?</p>
<p>Both commands are very similar. For context: <b>bundle pristine</b>, without arguments, cleans all gems from the lockfile. Meanwhile, <b>gem pristine --all</b> cleans all installed gems for that Ruby version.</p>
<p>If a developer forgets which gems in their project they might have been debugging, the Rubygems <b>gem pristine [GEMNAME]</b> command may be inconvenient. One can avoid waiting for <b>gem pristine --all</b>, and instead run <b>bundle pristine</b>.</p>
