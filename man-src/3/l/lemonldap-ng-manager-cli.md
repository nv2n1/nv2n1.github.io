---
title: "Lemonldap::NG::Manager::Cli(3)"
name: "lemonldap-ng-manager-cli"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-manager-cli/"
description: "Lemonldap::NG::Manager::Cli – Command line manager for Lemonldap::NG web SSO system."
---

<p>Lemonldap::NG::Manager::Cli – Command line manager for Lemonldap::NG web SSO system.</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/env perl
  use warnings;
  use strict;
  use Lemonldap::NG::Manager::Cli;
  # Optional: you can specify here some parameters
  my $cli = Lemonldap::NG::Manager::Cli-&gt;new(iniFile=&gt;'t/lemonldap-ng.ini');
  $cli-&gt;run(@ARGV);</code></pre><p>or use llng-manager-cli provides with this package.</p><pre><code>  llng-manager-cli &lt;options&gt; &lt;command&gt; &lt;keys&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Manager provides a web interface to manage Lemonldap::NG Web-SSO system.</p>
<p>Lemonldap::NG Manager::Cli provides a command line client to read or modify configuration.</p> <h2>METHODS</h2> <h3>ACCESSORS</h3>
<p>All accessors can be set using the command line: just set a '-' before their names. Example</p>

<pre>  llng-manager-cli -sep ',' get macros,_whatToTrace
</pre>
<p><b><i>iniFile()</i></b><i></i></p>
<p>The lemonldap-ng.ini file to use is not default value.</p>
<p><b><i>sep()</i></b><i></i></p>
<p>The key separator, default to '/'. For example to read the value of macro _whatToTrace using ',', use:</p>

<pre>  llng-manager-cli -sep ',' get macros,_whatToTrace
</pre>
<p><b><i>cfgNum()</i></b><i></i></p>
<p>The configuration number. If not set, it will use the latest configuration.</p>
<p><b><i>yes()</i></b><i></i></p>
<p>If set to 1, no confirmation is asked to save new values:</p>

<pre>  llng-manager -yes 1 set portal http://somewhere/
</pre>
<p><b><i>force()</i></b><i></i></p>
<p>Set it to 1 to save a configuration earlier than latest</p>
<p><b><i>format()</i></b><i></i></p>
<p>Confirmation array line format. Default to &quot;%-25s | %-25s | %-25s&quot;</p>
<p><b><i>log()</i></b><i></i></p>
<p>String to insert in configuration log field (cfgLog)</p> <h3><b>run()</b></h3>
<p>The main method: it reads option, command and launch the corresponding subroutine.</p>
<p><i>Commands</i></p>
<p>get</p>
<p>Using get, you can read several keys. Example:</p>

<pre>  llng-manager-cli get portal cookieName domain
</pre>
<p>purge</p>
<p>Use purge to delete configurations</p>
<ul> <li>The &quot;<b>&quot;purge --keep-last &lt;N&gt;&quot;</b><b></b>&quot; command keeps only the Nth latest configurations.</li> <li>The &quot;<b>&quot;purge --keep-recent &lt;N&gt;&quot;</b><b></b>&quot; command keeps only the configurations that have been created less than N seconds ago.</li>
</ul> <h2>SEE ALSO</h2>
<p>For other features of llng-cli, see Lemonldap::NG::Common::Cli</p>
<p>Other links: Lemonldap::NG::Manager, &lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Original idea from David Delassus in 2012</dt> 
 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
