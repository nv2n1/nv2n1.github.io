---
title: "gh-alias-import(1)"
name: "gh-alias-import"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-alias-import/"
description: "gh-alias-import – Import aliases from a YAML file"
---

<p>gh-alias-import – Import aliases from a YAML file</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh alias import [&lt;filename&gt; | -] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Import aliases from the contents of a YAML file.</p>

<p>Aliases should be defined as a map in YAML, where the keys represent aliases and the values represent the corresponding expansions. An example file should look like the following:</p>

<pre>bugs: issue list --label=bug
igrep: '!gh issue list --label=&quot;$1&quot; | grep &quot;$2&quot;'
features: |-
    issue list
    --label=enhancement
</pre>

<p>Use <b>-</b> to read aliases (in YAML format) from standard input.</p>

<p>The output from <b>gh alias list</b> can be used to produce a YAML file containing your aliases, which you can use to import them from one machine to another. Run <b>gh help alias list</b> to learn more.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--clobber</b></dt> 
<dd>Overwrite existing aliases of the same name   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Import aliases from a file
$ gh alias import aliases.yml
# Import aliases from standard input
$ gh alias import -
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-alias(1)</b></p>
