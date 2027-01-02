---
title: "plugin-runner.conf(5)"
name: "plugin-runner-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-plugin-runner-conf/"
description: "plugin-runner – Run Mandos plugins, pass data from first to succeed."
---

<p>plugin-runner – Run Mandos plugins, pass data from first to succeed.</p> <h2>SYNOPSIS</h2>
<p>plugin-runner [--global-env=ENV=value | -G ENV=value ...] [--env-for=PLUGIN:ENV=value | -E PLUGIN:ENV=value ...] [--global-options=OPTIONS | -g OPTIONS ...] [--options-for=PLUGIN:OPTIONS | -o PLUGIN:OPTIONS ...] [--disable=PLUGIN | -d PLUGIN ...] [--enable=PLUGIN | -e PLUGIN ...] [--groupid=ID] [--userid=ID] [--plugin-dir=DIRECTORY] [--plugin-helper-dir=DIRECTORY] [--config-file=FILE] [--debug]</p><p>plugin-runner {--help | -?}</p><p>plugin-runner --usage</p><p>plugin-runner {--version | -V}</p><h2>DESCRIPTION</h2>
<p><b>plugin-runner</b> is a program which is meant to be specified as a “keyscript” for the root disk in <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5). The aim of this program is therefore to output a password, which then <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) will use to unlock the root disk.</p>
<p>This program is not meant to be invoked directly, but can be in order to test it. Note that any password obtained will simply be output on standard output.</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p><b>--global-env </b><b></b><i>ENV</i><b>=</b><b></b><i>value</i>, <b>-G </b><b></b><i>ENV</i><b>=</b><b></b><i>value</i></p>
<p>This option will add an environment variable setting to all plugins. This will override any inherited environment variable.</p>
<p><b>--env-for </b><b></b><i>PLUGIN</i><b>:</b><b></b><i>ENV</i><b>=</b><b></b><i>value</i>, <b>-E </b><b></b><i>PLUGIN</i><b>:</b><b></b><i>ENV</i><b>=</b><b></b><i>value</i></p>
<p>This option will add an environment variable setting to the <i>PLUGIN</i> plugin. This will override any inherited environment variables or environment variables specified using <b>--global-env</b>.</p>
<p><b>--global-options </b><b></b><i>OPTIONS</i>, <b>-g </b><b></b><i>OPTIONS</i></p>
<p>Pass some options to <i>all</i> plugins. <i>OPTIONS</i> is a comma separated list of options. This is not a very useful option, except for specifying the “<b>--debug</b>” option to all plugins.</p>
<p><b>--options-for </b><b></b><i>PLUGIN</i><b>:</b><b></b><i>OPTION</i>, <b>-o </b><b></b><i>PLUGIN</i><b>:</b><b></b><i>OPTION</i></p>
<p>Pass some options to a specific plugin. <i>PLUGIN</i> is the name (file basename) of a plugin, and <i>OPTIONS</i> is a comma separated list of options.</p><p>Note that since options are not split on whitespace, the way to pass, to the plugin “foo”, the option <b>--bar</b> with the option argument “baz” is either <b>--options-for=foo:--bar=baz</b> or <b>--options-for=foo:--bar,baz</b>. Using <b>--options-for=&quot;foo:--bar baz&quot;</b>. will <i>not</i> work.</p> <p><b>--disable </b><b></b><i>PLUGIN</i>, <b>-d </b><b></b><i>PLUGIN</i></p>
<p>Disable the plugin named <i>PLUGIN</i>. The plugin will not be started.</p>
<p><b>--enable </b><b></b><i>PLUGIN</i>, <b>-e </b><b></b><i>PLUGIN</i></p>
<p>Re-enable the plugin named <i>PLUGIN</i>. This is only useful to undo a previous <b>--disable</b> option, maybe from the configuration file.</p>
<p><b>--groupid </b><b></b><i>ID</i></p>
<p>Change to group ID <i>ID</i> on startup. The default is 65534. All plugins will be started using this group ID. <i>Note:</i> This must be a number, not a name.</p>
<p><b>--userid </b><b></b><i>ID</i></p>
<p>Change to user ID <i>ID</i> on startup. The default is 65534. All plugins will be started using this user ID. <i>Note:</i> This must be a number, not a name.</p>
<p><b>--plugin-dir </b><b></b><i>DIRECTORY</i></p>
<p>Specify a different plugin directory. The default is /lib/mandos/plugins.d, which will exist in the initial RAM disk environment.</p>
<p><b>--plugin-helper-dir </b><b></b><i>DIRECTORY</i></p>
<p>Specify a different plugin helper directory. The default is /lib/mandos/plugin-helpers, which will exist in the initial RAM disk environment. (This will simply be passed to all plugins via the <b>MANDOSPLUGINHELPERDIR</b> environment variable. See the section called “WRITING PLUGINS”)</p>
<p><b>--config-file </b><b></b><i>FILE</i></p>
<p>Specify a different file to read additional options from. See the section called “FILES”. Other command line options will override options specified in the file.</p>
<p><b>--debug</b></p>
<p>Enable debug mode. This will enable a lot of output to standard error about what the program is doing. The program will still perform all other functions normally. The default is to <i>not</i> run in debug mode.</p><p>The plugins will <i>not</i> be affected by this option. Use <b></b><b>--global-options=--debug</b> if complete debugging eruption is desired.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Gives a help message about options and their meanings.</p>
<p><b>--usage</b></p>
<p>Gives a short usage message.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Prints the program version.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program will run on the client side in the initial RAM disk environment, and is responsible for getting a password. It does this by running plugins, one of which will normally be the actual client program communicating with the server.</p> <h2>PLUGINS</h2>
<p>This program will get a password by running a number of plugins, which are executable programs in a directory in the initial RAM disk environment. The default directory is /lib/mandos/plugins.d, but this can be changed with the <b>--plugin-dir</b> option. The plugins are started in parallel, and the first plugin to output a password <i>and</i> exit with a successful exit code will make this plugin-runner output the password from that plugin, stop any other plugins, and exit.</p> <h3>WRITING PLUGINS</h3>
<p>A plugin is an executable program which prints a password to its standard output and then exits with a successful (zero) exit status. If the exit status is not zero, any output on standard output will be ignored by the plugin runner. Any output on its standard error channel will simply be passed to the standard error of the plugin runner, usually the system console.</p>
<p>If the password is a single-line, manually entered passprase, a final trailing newline character should <i>not</i> be printed.</p>
<p>The plugin will run in the initial RAM disk environment, so care must be taken not to depend on any files or running services not available there. Any helper executables required by the plugin (which are not in the <b>PATH</b>) can be placed in the plugin helper directory, the name of which will be made available to the plugin via the <b>MANDOSPLUGINHELPERDIR</b> environment variable.</p>
<p>The plugin must exit cleanly and free all allocated resources upon getting the TERM signal, since this is what the plugin runner uses to stop all other plugins when one plugin has output a password and exited cleanly.</p>
<p>The plugin must not use resources, like for instance reading from the standard input, without knowing that no other plugin is also using it.</p>
<p>It is useful, but not required, for the plugin to take the <b>--debug</b> option.</p> <h2>FALLBACK</h2>
<p>If no plugins succeed, this program will, as a fallback, ask for a password on the console using <b><a href="/docs/linux/man/3-getpass/">getpass</a></b>(3), and output it. This is not meant to be the normal mode of operation, as there is a separate plugin for getting a password from the console.</p> <h2>EXIT STATUS</h2>
<p>Exit status of this program is zero if no errors were encountered, and otherwise not. The fallback (see the section called “FALLBACK”) may or may not have succeeded in either case.</p> <h2>ENVIRONMENT</h2>
<p>This program does not use any environment variables itself, it only passes on its environment to all the plugins. The environment passed to plugins can be modified using the <b>--global-env</b> and <b>--env-for</b> options. Also, the <b>--plugin-helper-dir</b> option will affect the environment variable <b>MANDOSPLUGINHELPERDIR</b> for the plugins.</p> <h2>FILES</h2>
<p>/conf/conf.d/mandos/plugin-runner.conf</p>
<p>Since this program will be run as a keyscript, there is little to no opportunity to pass command line arguments to it. Therefore, it will <i>also</i> read this file and use its contents as whitespace-separated command line options. Also, everything from a “#” character to the end of a line is ignored.</p><p>This program is meant to run in the initial RAM disk environment, so that is where this file is assumed to exist. The file does not need to exist in the normal file system.</p>
<p>This file will be processed <i>before</i> the normal command line options, so the latter can override the former, if need be.</p>
<p>This file name is the default; the file to read for arguments can be changed using the <b>--config-file</b> option.</p> <p>/lib/mandos/plugins.d</p>
<p>The default plugin directory; can be changed by the <b>--plugin-dir</b> option.</p>
<p>/lib/mandos/plugin-helpers</p>
<p>The default plugin helper directory; can be changed by the <b>--plugin-helper-dir</b> option.</p> <h2>BUGS</h2>
<p>The <b>--config-file</b> option is ignored when specified from within a configuration file.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Normal invocation needs no options:</p>
<p><b>plugin-runner</b></p>
<p>Run the program, but not the plugins, in debug mode:</p>
<p><b>plugin-runner --debug</b></p>
<p>Run all plugins, but run the “foo” plugin in debug mode:</p>
<p><b>plugin-runner --options-for=foo:--debug</b></p>
<p>Run all plugins, but not the program, in debug mode:</p>
<p><b>plugin-runner --global-options=--debug</b></p>
<p>Read a different configuration file, run plugins from a different directory, specify an alternate plugin helper directory and add four options to the <b>mandos-client</b>(8mandos) plugin:</p>
<p><b>cd /etc/keys/mandos; plugin-runner --config-file=/etc/mandos/plugin-runner.conf --plugin-dir /usr/lib/x86_64-linux-gnu/mandos/plugins.d --plugin-helper-dir /usr/lib/x86_64-linux-gnu/mandos/plugin-helpers --options-for=mandos-client:--pubkey=pubkey.txt,--seckey=seckey.txt,--tls-pubkey=tls-pubkey.pem,--tls-privkey=tls-privkey.pem</b></p> <h2>SECURITY</h2>
<p>This program will, when starting, try to switch to another user. If it is started as root, it will succeed, and will by default switch to user and group 65534, which are assumed to be non-privileged. This user and group is then what all plugins will be started as. Therefore, the only way to run a plugin as a privileged user is to have the set-user-ID or set-group-ID bit set on the plugin executable file (see <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)).</p>
<p>If this program is used as a keyscript in <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5), there is a slight risk that if this program fails to work, there might be no way to boot the system except for booting from another media and editing the initial RAM disk image to not run this program. This is, however, unlikely, since the <b>password-prompt</b>(8mandos) plugin will read a password from the console in case of failure of the other plugins, and this plugin runner will also, in case of catastrophic failure, itself fall back to asking and outputting a password on the console (see the section called “FALLBACK”).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b>mandos</b>(8), <b>password-prompt</b>(8mandos), <b>mandos-client</b>(8mandos)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2024 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
