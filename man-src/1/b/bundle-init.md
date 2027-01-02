---
title: "bundle-init(1)"
name: "bundle-init"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-init/"
description: "bundle-init – Generates a Gemfile into the current working directory"
---

<p><b>bundle-init</b> - Generates a Gemfile into the current working directory</p> <h2>SYNOPSIS</h2>
<pre><code>bundle init [--gemspec=FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Init generates a default [<b>Gemfile(5)</b>][Gemfile(5)] in the current working directory. When adding a [<b>Gemfile(5)</b>][Gemfile(5)] to a gem with a gemspec, the <b>--gemspec</b> option will automatically add each dependency listed in the gemspec file to the newly created [<b>Gemfile(5)</b>][Gemfile(5)].</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gemspec=GEMSPEC</b></dt> 
<dd>Use the specified .gemspec to create the [<b>Gemfile(5)</b>][Gemfile(5)]</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified name for the gemfile instead of <b>Gemfile</b></dd>
</dl> <h2>FILES</h2>
<p>Included in the default [<b>Gemfile(5)</b>][Gemfile(5)] generated is the line <b># frozen_string_literal: true</b>. This is a magic comment supported for the first time in Ruby 2.3. The presence of this line results in all string literals in the file being implicitly frozen.</p> <h2>SEE ALSO</h2>
<p>Gemfile(5) <i>https://guides.rubygems.org/gemfile/</i></p>
