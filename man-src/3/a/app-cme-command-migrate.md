---
title: "App::Cme::Command::migrate(3)"
name: "app-cme-command-migrate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-migrate/"
description: "App::Cme::Command::migrate – Migrate the configuration of an application"
---

<p>App::Cme::Command::migrate – Migrate the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # check dpkg files, update deprecated parameters and save
  cme migrate dpkg</code></pre><h2>DESCRIPTION</h2>
<p>Checks the content of the configuration file of an application (and show warnings if needed), update deprecated parameters (old value are saved to new parameters) and save the new configuration. See App::Cme::Command::migrate.</p>
<p>This command is equivalent to &quot;cme modify xxx -save&quot;.</p>
<p>For more details, see &quot;Upgrade&quot; in Config::Model::Value</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
