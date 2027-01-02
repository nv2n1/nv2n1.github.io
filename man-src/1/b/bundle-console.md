---
title: "bundle-console(1)"
name: "bundle-console"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-console/"
description: "bundle-console – Open an IRB session with the bundle pre-loaded"
---

<p><b>bundle-console</b> - Open an IRB session with the bundle pre-loaded</p> <h2>SYNOPSIS</h2>
<pre><code>bundle console [GROUP]</code></pre><h2>DESCRIPTION</h2>
<p>Starts an interactive Ruby console session in the context of the current bundle.</p>
<p>If no <b>GROUP</b> is specified, all gems in the <b>default</b> group in the Gemfile(5) <i>https://guides.rubygems.org/gemfile/</i> are preliminarily loaded.</p>
<p>If <b>GROUP</b> is specified, all gems in the given group in the Gemfile in addition to the gems in <b>default</b> group are loaded. Even if the given group does not exist in the Gemfile, IRB console starts without any warning or error.</p>
<p>The environment variable <b>BUNDLE_CONSOLE</b> or <b>bundle config set console</b> can be used to change the shell from the following:</p>
<ul> <li><b>irb</b> (default)</li> <li><b>pry</b> (https://github.com/pry/pry)</li> <li><b>ripl</b> (https://github.com/cldwalker/ripl)</li>
</ul>
<dl> 
 

</dl>
<p><b>bundle console</b> uses irb by default. An alternative Pry or Ripl can be used with <b>bundle console</b> by adjusting the <b>console</b> Bundler setting. Also make sure that <b>pry</b> or <b>ripl</b> is in your Gemfile.</p> <h2>EXAMPLE</h2>
<pre>$ bundle config set console pry
$ bundle console
Resolving dependencies...
[1] pry(main)&gt;</pre> <h2>SEE ALSO</h2>
<p>Gemfile(5) <i>https://guides.rubygems.org/gemfile/</i></p>
