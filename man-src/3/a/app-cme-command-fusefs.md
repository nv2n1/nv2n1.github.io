---
title: "App::Cme::Command::fusefs(3)"
name: "app-cme-command-fusefs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-fusefs/"
description: "App::Cme::Command::fusefs – Edit the configuration of an application with fuse"
---

<p>App::Cme::Command::fusefs – Edit the configuration of an application with fuse</p> <h2>VERSION</h2>
<p>version 1.049</p>  <h2>DESCRIPTION</h2>
<p>Map the configuration file content to a FUSE virtual file system on a directory specified with option &quot;-fuse-dir&quot;. Modifications done in the fuse file system are saved to the configuration file when &quot;fusermount -u &lt;mounted_fuse_dir&gt;&quot; is run.</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-fuse-dir</dt> 
<dd>Mandatory. Directory where the virtual file system will be mounted.</dd> 
<dt>-dfuse</dt> 
<dd>Use this option to debug fuse problems.</dd> 
<dt>-dir-char</dt> 
<dd>Fuse fails when an element name or key name contains '/'. You can specify a substitution string to replace '/' in the fused dir. Default is &quot;&lt;slash&gt;&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cme, fusermount</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
