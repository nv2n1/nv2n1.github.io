---
title: "App::Cme::Command::shell(3)"
name: "app-cme-command-shell"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-shell/"
description: "App::Cme::Command::shell – Edit the configuration of an application with a shell"
---

<p>App::Cme::Command::shell – Edit the configuration of an application with a shell</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # simple shell like interface
  cme shell dpkg-copyright</code></pre><h2>DESCRIPTION</h2>
<p>Edit the configuration with a shell like interface. See Config::Model::TermUI for details. This is a shortcut for &quot;cme edit -ui shell&quot;. See App::Cme::Command::shell.</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-open-item</dt> 
<dd>Open a specific item of the configuration when opening the editor</dd> 
<dt>-bare</dt> 
<dd>Use Term UI without auto-completion or font enhancements.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
