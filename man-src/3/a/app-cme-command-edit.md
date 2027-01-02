---
title: "App::Cme::Command::edit(3)"
name: "app-cme-command-edit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-edit/"
description: "App::Cme::Command::edit – Edit the configuration of an application"
---

<p>App::Cme::Command::edit – Edit the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # edit dpkg config with GUI (requires Config::Model::Dpkg)
  cme edit dpkg 
  # force usage of simple shell like interface
  cme edit dpkg-copyright --ui shell
  # edit /etc/sshd_config (requires Config::Model::OpenSsh)
  sudo cme edit sshd
  # edit ~/.ssh/config (requires Config::Model::OpenSsh)
  cme edit ssh</code></pre><h2>DESCRIPTION</h2>
<p>Edit a configuration. By default, a Tk GUI will be opened if &quot;Config::Model::TkUI&quot; is installed. You can choose another user interface with the &quot;-ui&quot; option:</p>
<ul> <li>&quot;tk&quot;: provides a Tk graphical interface (If &quot;Config::Model::TkUI&quot; is installed).</li> <li>&quot;curses&quot;: provides a curses user interface (If Config::Model::CursesUI is installed).</li> <li>&quot;shell&quot;: provides a shell like interface. See Config::Model::TermUI for details. This is equivalent to running &quot;cme shell&quot; command.</li>
</ul> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-open-item</dt> 
<dd>Open a specific item of the configuration when opening the editor. Trying to open a non-existing item triggers an error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
