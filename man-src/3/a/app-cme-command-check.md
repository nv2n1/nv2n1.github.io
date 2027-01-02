---
title: "App::Cme::Command::check(3)"
name: "app-cme-command-check"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-check/"
description: "App::Cme::Command::check – Check the configuration of an application"
---

<p>App::Cme::Command::check – Check the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code> # standard usage
 cme check popcon
 # read data from arbitrary file (with Config::Model::Dpkg)
 cme check dpkg-copyright path/to/file</code></pre><h2>DESCRIPTION</h2>
<p>Checks the content of the configuration file of an application. Prints warnings and errors on STDOUT.</p>
<p>Example:</p>

<pre> cme check fstab
</pre>
<p>Some applications allows one to override the default configuration file. For instance, with Debian copyright model, you can run cme on a different file:</p>

<pre>  cme check dpkg-copyright foobar
</pre>
<p>or directly check copyright data on STDIN:</p>

<pre>  curl http://metadata.ftp-master.debian.org/changelogs/main/f/frozen-bubble/unstable_copyright \
  | cme check dpkg-copyright -
</pre> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-strict</dt> 
<dd>When set, cme exits 1 if warnings are found. By default, &quot;cme&quot; exits 0 when warnings are found.</dd>
</dl> <h2>EXIT CODE</h2>
<p>cme exits 0 when no errors are found. Exit 1 otherwise.</p>
<p>If &quot;-strict&quot; option is set, cme exits 1 when warnings are found.</p> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
