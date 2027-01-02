---
title: "App::Cme::Command::fix(3)"
name: "app-cme-command-fix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-fix/"
description: "App::Cme::Command::fix – Fix the configuration of an application"
---

<p>App::Cme::Command::fix – Fix the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # fix dpkg (this example requires Config::Model::Dpkg)
  cme fix dpkg</code></pre><h2>DESCRIPTION</h2>
<p>Checks the content of the configuration file of an application (and show warnings if needed), update deprecated parameters (old value are saved to new parameters) and fix warnings are fixed. The configuration is saved if anything was changed. If no changes are done, the file is not saved.</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>from</dt> 
<dd>Use option &quot;-from&quot; to fix only a subset of a configuration tree. Example:  <pre> cme fix dpkg -from 'control binary:foo Depends'
    </pre> <p>This option can be repeated:</p>  <pre> cme fix dpkg -from 'control binary:foo Depends' -from 'control source Build-Depends'
    </pre> </dd> 
<dt>filter</dt> 
<dd>Filter the leaf according to a pattern. The pattern is applied to the element name to be fixed Example:  <pre> cme fix dpkg -from control -filter Build # will fix all Build-Depends and Build-Depend-Indep
    </pre> <p>or</p>  <pre> cme fix dpkg -filter Depend
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>cme, App::Cme::Command::migrate</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
