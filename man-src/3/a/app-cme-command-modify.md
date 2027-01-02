---
title: "App::Cme::Command::modify(3)"
name: "app-cme-command-modify"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-modify/"
description: "App::Cme::Command::modify – Modify the configuration of an application"
---

<p>App::Cme::Command::modify – Modify the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # modify configuration with command line
  cme modify dpkg source 'format="(3.0) quilt"'</code></pre><h2>DESCRIPTION</h2>
<p>Modify a configuration file with the values passed on the command line. These command must follow the syntax defined in Config::Model::Loader (which is similar to the output of cme dump command)</p>
<p>Example:</p>

<pre>   cme modify dpkg 'control source format=&quot;(3.0) quilt&quot;'
   cme modify ssh 'Host:&quot;*.debian.org&quot; User=dod'
</pre>
<p>Finding the right instructions to perform a modification may be difficult when starting from scratch.</p>
<p>To get started, you can run &quot;cme dump --format cml&quot; command to get the content of your configuration in the syntax accepted by &quot;cme modify&quot;:</p>

<pre> $ cme dump ssh -format cml
 Host:&quot;*&quot; -
 Host:&quot;alioth.debian.org&quot;
   User=dod -
 Host:&quot;*.debian.org&quot;
   IdentityFile:=&quot;~/.ssh/id_debian&quot;
   User=dod -
</pre>
<p>Then you can use this output to create instruction for a modification:</p>

<pre> $  cme modify ssh 'Host:&quot;*&quot; User=dod'
 Changes applied to ssh configuration:
 - Host:&quot;*&quot; User has new value: 'dod'
</pre> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>options</h2>
<dl> 
<dt>-save</dt> 
<dd>Force a save even if no change was done by user (although some minor change like migrating deprecated values can be done by cme). Useful to minimize changes and reformat the configuration file. Running &quot;cme modify xxx -save&quot; is equivalent to running &quot;cme migrate xxx&quot;.</dd> 
<dt>-verbose</dt> 
<dd>Show effect of the modify instructions.</dd> 
<dt>-commit</dt> 
<dd>Specify that the change must be committed with the passed commit message. When this option is used, &quot;cme&quot; stashes and restores all modifications if used on a non-clean workspace. This option works only with git. <p>Example:</p>  <pre>  cme modify -commit &quot;set Section parameter&quot; dpkg-control 'source Section=perl'
    </pre> </dd>
</dl> <h2>Examples</h2> <h3>Set identity file for a domain</h3>
<pre> $ cme modify ssh 'Host:&quot;*.work.com&quot; IdentityFile:=&quot;~/.ssh/id_work&quot;'
</pre>
<p>This example requires Config::Model::OpenSsh.</p> <h3>Update Dpkg file</h3>
<p>To set &quot;Architecture&quot; parameter for all binary packages:</p>

<pre> $ cme modify dpkg-control 'binary:~&quot;.*&quot; Architecture=any'
</pre>
<p>This achieves the same result but can be slower since all package files are read:</p>

<pre> $ cme modify dpkg 'control binary:~&quot;.*&quot; Architecture=any'
</pre>
<p>This Debian example requires &quot;libconfig-model-dpkg-perl&quot;</p> <h2>Re-use your one-liners</h2>
<p>These modification instructions can be re-used once they are stored in a run script (See App::Cme::Command::run for details).</p>
<p>The following one-liner:</p>

<pre> $ cme modify dpkg 'control binary:~&quot;.*&quot; Architecture=any'
</pre>
<p>can be stored in &quot;~/.cme/scripts/set-arch-as-any&quot;:</p>

<pre>  app: dpkg-control
  load: binary:~&quot;.*&quot; Architecture=any
</pre>
<p>and then run with:</p>

<pre>  $ cme run set-arch-as-any
</pre> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
