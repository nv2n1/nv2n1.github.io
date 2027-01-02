---
title: "password-agent(8)"
name: "password-agent"
section: "8"
letter: "p"
url: "/docs/linux/man/8-password-agent/"
description: "password-agent – Run Mandos client as a systemd password agent."
---

<p>password-agent – Run Mandos client as a systemd password agent.</p> <h2>SYNOPSIS</h2>
<p>password-agent [--agent-directory=DIRECTORY] [--helper-directory=DIRECTORY] [--user=USERID] [--group=GROUPID] [--] [MANDOS_CLIENT [OPTIONS...]]</p><p>password-agent --test</p><p>password-agent {--help | -?}</p><p>password-agent --usage</p><p>password-agent {--version | -V}</p><h2>DESCRIPTION</h2>
<p><b>password-agent</b> is a program which is meant to be a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) “Password Agent” (See <b>Password Agents</b>[1]). The aim of this program is therefore to acquire and then send a password to some other program which will use the password to unlock the encrypted root disk.</p>
<p>This program is not meant to be invoked directly, but can be in order to test it.</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p><b>--agent-directory </b><b></b><i>DIRECTORY</i></p>
<p>Specify a different agent directory. The default is “/run/systemd/ask-password” as per the <b>Password Agents</b>[1] specification.</p>
<p><b>--helper-directory </b><b></b><i>DIRECTORY</i></p>
<p>Specify a different helper directory. The default is “/lib/mandos/plugin-helpers”, which will exist in the initial RAM disk environment. (This will simply be passed to the <i>MANDOS_CLIENT</i> program via the <b>MANDOSPLUGINHELPERDIR</b> environment variable. See <b>mandos-client</b>(8mandos).)</p>
<p><b>--user </b><b></b><i>USERID</i></p>
<p>Change real user ID to <i>USERID</i> when running <i>MANDOS_CLIENT</i>. The default is 65534. <i>Note:</i> This must be a number, not a name.</p>
<p><b>--group </b><b></b><i>GROUPID</i></p>
<p>Change real group ID to <i>GROUPID</i> when running <i>MANDOS_CLIENT</i>. The default is 65534. <i>Note:</i> This must be a number, not a name.</p>
<p><i>MANDOS_CLIENT</i></p>
<p>This specifies the file name for <b>mandos-client</b>(8mandos). If the “<b>--</b>” option is given, any following options are passed to the <i>MANDOS_CLIENT</i> program. The default is “/lib/mandos/plugins.d/mandos-client” (which is the correct location for the initial RAM disk environment) without any options.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Gives a help message about options and their meanings.</p>
<p><b>--test</b></p>
<p>Ignore normal operation; instead only run self-tests. Adding the <b>--help</b> option may show more options possible in combination with <b>--test</b>.</p>
<p><b>--usage</b></p>
<p>Gives a short usage message.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Prints the program version.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program, password-agent, will run on the client side in the initial RAM disk environment, and is responsible for getting a password from the Mandos client program itself, and to send that password to whatever is currently asking for a password using the systemd <b>Password Agents</b>[1] mechanism.</p>
<p>To accomplish this, password-agent runs the <b>mandos-client</b> program (which is the actual client program communicating with the Mandos server) or, alternatively, any executable file specified as <i>MANDOS_CLIENT</i>, and, as soon as a password is acquired from the <i>MANDOS_CLIENT</i> program, sends that password (as per the <b>Password Agents</b>[1] specification) to all currently unanswered password questions.</p>
<p>This program should be started (normally as a systemd service, which in turn is normally started by a <b><a href="/docs/linux/man/5-systemd-path/">systemd.path</a></b>(5) file) as a reaction to files named “ask.<i>xxxx</i>” appearing in the agent directory “/run/systemd/ask-password” (or the directory specified by <b>--agent-directory</b>).</p> <h2>EXIT STATUS</h2>
<p>Exit status of this program is zero if no errors were encountered, and otherwise not.</p> <h2>ENVIRONMENT</h2>
<p>This program does not use any environment variables itself, it only passes on its environment to <i>MANDOS_CLIENT</i>. Also, the <b>--helper-directory</b> option will affect the environment variable <b>MANDOSPLUGINHELPERDIR</b> for <i>MANDOS_CLIENT</i>.</p> <h2>FILES</h2>
<p>/run/systemd/ask-password</p>
<p>The default directory to watch for password questions as per the <b>Password Agents</b>[1] specification; can be changed by the <b>--agent-directory</b> option.</p>
<p>/lib/mandos/plugin-helpers</p>
<p>The helper directory as supplied to <i>MANDOS_CLIENT</i> via the <b>MANDOSPLUGINHELPERDIR</b> environment variable; can be changed by the <b>--helper-directory</b> option.</p> <h2>BUGS</h2>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Normal invocation needs no options:</p>
<p><b>password-agent</b></p>
<p>Run an alternative <i>MANDOS_CLIENT</i> program::</p>
<p><b>password-agent /usr/local/sbin/alternate</b></p>
<p>Use alternative locations for the helper directory and the Mandos client, and add extra options suitable for running in the normal file system:</p>
<p><b>password-agent --helper-directory=/usr/lib/x86_64-linux-gnu/mandos/plugin-helpers -- /usr/lib/x86_64-linux-gnu/mandos/plugins.d/mandos-client --pubkey=/etc/keys/mandos/pubkey.txt --seckey=/etc/keys/mandos/seckey.txt --tls-pubkey=/etc/keys/mandos/tls-pubkey.pem --tls-privkey=/etc/keys/mandos/tls-privkey.pem</b></p>
<p>Use the default location for <b>mandos-client</b>(8mandos), but add many options to it:</p>
<p><b>password-agent -- /lib/mandos/plugins.d/mandos-client --pubkey=/etc/mandos/keys/pubkey.txt --seckey=/etc/mandos/keys/seckey.txt --tls-pubkey=/etc/mandos/keys/tls-pubkey.pem --tls-privkey=/etc/mandos/keys/tls-privkey.pem</b></p>
<p>Only run the self-tests:</p>
<p><b>password-agent --test</b></p> <h2>SECURITY</h2>
<p>This program will need to run as the root user in order to read the agent directory and the “ask.<i>xxxx</i>” files there, and will, when starting the Mandos client program, require the ability to set the “real” user and group ids to another user, by default user and group 65534, which are assumed to be non-privileged. This is done in order to match the expectations of <b>mandos-client</b>(8mandos), which assumes that its executable file is owned by the root user and also has the set-user-ID bit set (see <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b>mandos-client</b>(8mandos), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1),</p>
<p><b>Password Agents</b>[1]</p>
<p>The specification for systemd “Password Agent” programs, which <b>password-agent</b> follows.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2020 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Password Agents</dd>
</dl>
<p>https://systemd.io/PASSWORD_AGENTS/</p>
