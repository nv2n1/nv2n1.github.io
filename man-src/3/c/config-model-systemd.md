---
title: "Config::Model::Systemd(3)"
name: "config-model-systemd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-systemd/"
description: "Config::Model::Systemd – Editor and validator for systemd configuration files"
---

<p>Config::Model::Systemd – Editor and validator for systemd configuration files</p> <h2>VERSION</h2>
<p>version 0.260.1</p> <h2>SYNOPSIS</h2>
<pre><code> # run on one service:
 $ sudo cme &lt;cmd&gt; systemd-service &lt;name&gt;  # run command on name.service
 $ sudo cme &lt;cmd&gt; systemd-socket &lt;name&gt;   # run command on name.socket
 $ sudo cme &lt;cmd&gt; systemd-timer &lt;name&gt;    # run command on name.timer
 # run on several user units:
 # Run on several units:
 $ sudo cme &lt;cmd&gt; systemd *         # run command on all units
 $ sudo cme &lt;cmd&gt; systemd &lt;pattern&gt; # run command on all units matching pattern
 $ sudo cme &lt;cmd&gt; systemd &lt;pattern&gt; # run command on all units matching pattern
 $ cme &lt;cmd&gt; systemd-user &lt;pattern&gt; # run command on all user units matching pattern
 # run on one service file (for unit development):
 $ sudo cme &lt;cmd&gt; systemd-service-file &lt;file-name&gt;
 $ sudo cme &lt;cmd&gt; systemd-socket-file &lt;file-name&gt;
 $ sudo cme &lt;cmd&gt; systemd-timer-file &lt;file-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides (with cme) a configuration editor for the configuration files of systemd, i.e. all files in &quot;~/.config/systemd/user/&quot; or all files in &quot;/etc/systemd/system/&quot;</p>
<p>Ok. I simplified. In more details, this module provides the configuration models of Systemd configuration file that cme, Config::Model and Config::Model::TkUI use to provide a configuration editor (&quot;cme edit&quot;) and checker (&quot;cme check&quot;).</p> <h3>invoke editor</h3>
<p>The following command loads user systemd files (from &quot;~/.config/systemd/user/&quot; and launch a graphical editor:</p>

<pre> cme edit systemd-user foo
</pre>
<p>Likewise, the following command loads system systemd configuration files and launch a graphical editor to updated an override file (like &quot;systemctl edit&quot; command):</p>

<pre> sudo cme edit systemd foo
</pre>
<p>A developer can also edit a systemd file shipped with a software:</p>

<pre> cme edit systemd-service-file software-thing.service
</pre> <h3>Just check systemd configuration</h3>
<p>You can also use cme to run sanity checks on systemd configuration files:</p>

<pre> cme check systemd-user '*'
 cme check systemd '*' # may take time
 cme check systemd-service foo
 cme check systemd-service-file software-thing.service
</pre> <h3>Use in Perl program (experimental)</h3>
<p>As of Config::Model 2.086, a &quot;cme(...)&quot; in cme function is exported to modify configuration in a Perl program. For instance:</p>

<pre> use Config::Model qw/cme/; # also import cme function
 # call cme for systemd-user, modify ans save my-imap-tunnel.socket file.
 cme(
   application =&gt; 'systemd-user',
   backend_arg =&gt; 'my-imap-tunnel'
 )-&gt;modify('socket:my-imap-tunnel Socket Accept=yes') ;
</pre>
<p>Similarly, system Systemd files can be modified using &quot;systemd&quot; application:</p>

<pre> use Config::Model qw/cme/;
 cme(
   application =&gt; 'systemd',
   backend_arg =&gt; 'foo'
 )-&gt;modify(...) ;
</pre>
<p>For more details and parameters, please see cme, modify, load and save documentation.</p> <h2>Command line example</h2>
<p>The examples below require App::Cme</p>
<p>Dump override content of a specific service:</p>

<pre> $ cme dump systemd-service transmission-daemon
 Reading unit 'service' 'transmission-daemon' from '/lib/systemd/system/transmission-daemon.service'.
 ---
 Unit:
   After:
     - network-online.target
     - remote-fs.target
   Before:
     - umount.target
   Conflicts:
     - umount.target
</pre>
<p>Dump the whole service (like &quot;systemctl cat&quot;):</p>

<pre> $ cme dump systemd-service transmission-daemon --dumptype full
 Reading unit 'service' 'transmission-daemon' from '/lib/systemd/system/transmission-daemon.service'.
 ---
 Install:
   WantedBy:
     - multi-user.target
 Service:
   CPUShares: 1024
   CPUWeight: 100
   ExecReload:
     - /bin/kill -s HUP $MAINPID
   ExecStart:
     - /usr/bin/transmission-daemon -f --log-error
 [etc...]
</pre>
<p>Edit the service override with a GUI:</p>

<pre> $ cme edit systemd-service transmission-daemon.service
</pre>
<p>Edit the service override with a Shell UI:</p>

<pre> $ cme shell systemd-service transmission-daemon.service
  &gt;:$ ls
 Service Unit Install
  &gt;:$ cd Unit
  &gt;: Unit $ ll -nz
 name      │ type │ value
 ──────────┼──────┼───────────────────────────────────────
 Conflicts │ list │ umount.target
 Before    │ list │ umount.target
 After     │ list │ network-online.target,remote-fs.target
  &gt;: Unit $ set After:.push(foo.target)
  &gt;: Unit $ ll -nz
 name      │ type │ value
 ──────────┼──────┼──────────────────────────────────────────────────
 Conflicts │ list │ umount.target
 Before    │ list │ umount.target
 After     │ list │ network-online.target,remote-fs.target,foo.target
</pre>
<p>Run command all user units:</p>

<pre> $ cme edit systemd-user '*'
 $ cme check systemd-user '*'
</pre>
<p>Run command all user units that match 'foo':</p>

<pre> $ cme edit systemd-user foo
 $ cme check systemd-user foo
</pre>
<p>Check all root units (can be quite long on small systems):</p>

<pre> # cme check systemd '*'
</pre>
<p>Check all root units that match 'foo':</p>

<pre> # cme check systemd foo
</pre>
<p>Edit override file of &quot;foo.service&quot;:</p>

<pre> # cme edit systemd foo.service
</pre>
<p>Run command on a service file:</p>

<pre> $ cme check systemd-service path/to/file.service
 $ cme edit systemd-service path/to/file.service
</pre>
<p>Timer and socket units are also supported:</p>

<pre> $ cme check systemd-socket path/to/file.socket
 $ cme check systemd-timer path/to/file.timer
</pre> <h3>Perl program (experimental)</h3>
<pre> use Config::Model qw/cme/;
 cme(application =&gt; 'systemd-user' backend_arg =&gt; 'free-imap-tunnel')
    -&gt;modify('socket:free-imap-tunnel Socket Accept=yes') ;
 cme(application =&gt; 'systemd-service', config_file =&gt; 'foo.service')
    -&gt;modify('Unit Description=&quot;a service that does foo things&quot;')
</pre> <h2>BUGS</h2>
<p>The list of supported parameters is extracted from the xml documentation provided by systemd project. This list is expected to be rather complete.</p>
<p>The properties of these parameters are inferred from the description of the parameters and are probably less accurate. In case of errors, please log a bug &lt;https://github.com/dod38fr/config-model-systemd/issues&gt;.</p> <h2>TODO</h2>
<p>For now, only &quot;unit&quot;, &quot;socket&quot; and &quot;service&quot; files are supported. Please log a wishlist bug if you need other unit types to be supported.</p> <h2>SUPPORT</h2>
<p>In case of issue, please log a bug on &lt;https://github.com/dod38fr/config-model-systemd/issues&gt;.</p> <h2>Contributors</h2>
<pre> Mohammad S Anwar
</pre>
<p>Thanks for your contributions</p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model</li> <li>&lt;http://github.com/dod38fr/config-model/wiki/Using-config-model&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-Model-Systemd&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-Model-Systemd&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-Model-Systemd&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::Model::Systemd&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;ddumont at cpan.org&quot;, or through the web interface at &lt;https://github.com/dod38fr/config-model-systemd/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;http://github.com/dod38fr/config-model-systemd&gt;</p>

<pre>  git clone git://github.com/dod38fr/config-model-systemd.git
</pre>
