---
title: "CPAN::Plugin::Specfile(3)"
name: "cpan-plugin-specfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-plugin-specfile/"
description: "CPAN::Plugin::Specfile – Proof of concept implementation of a trivial CPAN::Plugin"
---

<p>CPAN::Plugin::Specfile – Proof of concept implementation of a trivial CPAN::Plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # once in the cpan shell
  o conf plugin_list push CPAN::Plugin::Specfile
  # make permanent
  o conf commit
  # any time in the cpan shell to write a spec file
  test Acme::Meta
  # disable
  # if it is the last in plugin_list:
  o conf plugin_list pop
  # otherwise, determine the index to splice:
  o conf plugin_list
  # and then use splice, e.g. to splice position 3:
  o conf plugin_list splice 3 1</code></pre><h2>DESCRIPTION</h2>
<p>Implemented as a post-test hook, this plugin writes a specfile after every successful test run. The content is also written to the terminal.</p>
<p>As a side effect, the timestamps of the written specfiles reflect the linear order of all dependencies.</p>
<p><b>WARNING:</b> This code is just a small demo how to use the plugin system of the CPAN shell, not a full fledged spec file writer. Do not expect new features in this plugin.</p> <h3>OPTIONS</h3>
<p>The target directory to store the spec files in can be set using &quot;dir&quot; as in</p>

<pre>  o conf plugin_list push CPAN::Plugin::Specfile=dir,/tmp/specfiles-000042
</pre>
<p>The default directory for this is the &quot;plugins/CPAN::Plugin::Specfile&quot; directory in the <i>cpan_home</i> directory.</p> <h2>AUTHOR</h2>
<p>Andreas Koenig &lt;andk@cpan.org&gt;, Branislav Zahradnik &lt;barney@cpan.org&gt;</p>
