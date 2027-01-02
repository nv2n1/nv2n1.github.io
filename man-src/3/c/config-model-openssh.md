---
title: "Config::Model::OpenSsh(3)"
name: "config-model-openssh"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-openssh/"
description: "Config::Model::OpenSsh – OpenSSH config editor"
---

<p>Config::Model::OpenSsh – OpenSSH config editor</p> <h2>VERSION</h2>
<p>version 2.10.2.1</p> <h2>SYNOPSIS</h2>
<h3>invoke editor</h3><p>The following launches a graphical editor (if Config::Model::TkUI is installed):</p><pre><code> sudo cme edit sshd</code></pre><h3>command line</h3><p>This command adds a "Host Foo" section in "~/.ssh/config":</p><pre><code> cme modify ssh Host:Foo ForwardX11=yes</code></pre><h3>programmatic</h3><p>This code snippet removes the "Host Foo" section added above:</p><pre><code> use Config::Model ;
 my $model = Config::Model-&gt;new() ;
 my $inst = $model-&gt;instance (root_class_name =&gt; 'Ssh');
 $inst -&gt; config_root-&gt;load("Host~Foo") ;
 $inst-&gt;write_back() ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a configuration editor (and models) for the configuration files of OpenSSH. (&quot;/etc/ssh/sshd_config&quot;, &quot;/etc/ssh/ssh_config&quot; and &quot;~/.ssh/config&quot;).</p>
<p>This module can also be used to modify safely the content of these configuration files from a Perl program.</p>
<p>Once this module is installed, you can edit &quot;/etc/ssh/sshd_config&quot; with (as root) :</p>

<pre> # cme edit sshd
</pre>
<p>To edit <i>/etc/ssh/ssh_config</i>, run (as root):</p>

<pre> # cme edit ssh
</pre>
<p>To edit <i>~/.ssh/config</i>, run as a normal user:</p>

<pre> $ cme edit ssh
</pre> <h2>user interfaces</h2>
<p>As mentioned in cme, several user interfaces are available with &quot;edit&quot; subcommand:</p>
<ul> <li>A graphical interface is proposed by default if Config::Model::TkUI is installed.</li> <li>A Curses interface with option &quot;cme edit ssh -ui curses&quot; if Config::Model::CursesUI is installed.</li> <li>A Shell like interface with option &quot;cme edit ssh -ui shell&quot;.</li>
</ul> <h2>SEE ALSO</h2>
<p>cme, Config::Model,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-Model-OpenSsh&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-Model-OpenSsh&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-Model-OpenSsh&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::Model::OpenSsh&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;ddumont at cpan.org&quot;, or through the web interface at &lt;https://github.com/dod38fr/config-model-openssh/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;http://github.com/dod38fr/config-model-openssh.git&gt;</p>

<pre>  git clone git://github.com/dod38fr/config-model-openssh.git
</pre>
