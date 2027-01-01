---
title: "mymeta-cpanfile(1)"
name: "mymeta-cpanfile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mymeta-cpanfile/"
description: "mymeta-cpanfile – Dump cpanfile out of (MY)META files"
---

<p>mymeta-cpanfile – Dump cpanfile out of (MY)META files</p> <h2>SYNOPSIS</h2>
<pre><code>  perl Makefile.PL # or Build.PL
  mymeta-cpanfile
  # Skip configures phase and suggests type
  mymeta-cpanfile --no-configure --no-suggests
  # Include empty blcok for phases without prereqs
  mymeta-cpanfile --include-empty</code></pre><h2>DESCRIPTION</h2>
<p>This script reads prereqs metadata from MYMETA files in the current directory and prints &quot;cpanfile&quot; that represents the prereqs. Useful when you want to migrate to using cpanfile from existing &quot;Makefile.PL&quot; or &quot;Build.PL&quot; with dependency specification.</p>
<p>This script is distributed with Module::CPANfile since version 0.9021.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--configure, --build, --test, --runtime, --develop</dt> 
<dd>Specify the phase to include/exclude. Defaults to include all phases, but you can exclude some phases by specifying the options with &quot;--no-&quot; prefix, like &quot;--no-configure&quot;.</dd> 
<dt>--requires, --recommends, --suggests, --conflicts</dt> 
<dd>Specify the type to include/exclude. Defaults to include all types, but you can exclude some types by specifying the options with &quot;--no-&quot; prefix, like &quot;--no-conflicts&quot;.</dd> 
<dt>--include-empty</dt> 
<dd>By default, phases without any prereqs are not dumped, By giving this option, cpanfile will have an empty block such as:  <pre>  on test =&gt; sub {
  };
    </pre> <p>Defaults to false.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Module::CPANfile cpanfile App::mymeta_requires</p>
