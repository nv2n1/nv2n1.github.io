---
title: "App::Cme::Command::update(3)"
name: "app-cme-command-update"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-update/"
description: "App::Cme::Command::update – Update the configuration of an application"
---

<p>App::Cme::Command::update – Update the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>   cme update &lt;application&gt;
   # example: cme update dpkg-copyright</code></pre><h2>DESCRIPTION</h2>
<p>Update a configuration file. The update is done scanning external resource.</p>
<p>For instance, &quot;cme update dpkg-copyright&quot; command can be used to update a specific Debian package file (&quot;debian/copyright&quot;). This is done by scanning the headers of source files.</p>
<p>Currently, only dpkg-copyright application currently supports updates.</p>
<p>The configuration data (i.e. the content of &quot;debian/copyright&quot; in this example) is mapped to a tree structure inside cme. You can:</p>
<ul> <li>view this structure in YAML format by running &quot;cme dump dpkg-copyright&quot;</li> <li>view this structure in Config::Model's format (aka &quot;cml&quot;) by running &quot;cme dump -format cml dpkg-copyright&quot;. This format is documented in Config::Model::Loader.</li> <li>get a graphical view with &quot;cme edit dpkg-copyright&quot;.</li>
</ul> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-open-item</dt> 
<dd>Open a specific item of the configuration when opening the editor</dd>
</dl> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
