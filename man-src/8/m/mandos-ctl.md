---
title: "mandos-ctl(8)"
name: "mandos-ctl"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandos-ctl/"
description: "mandos-ctl – Control or query the operation of the Mandos server"
---

<p>mandos-ctl – Control or query the operation of the Mandos server</p> <h2>SYNOPSIS</h2>
<p>mandos-ctl [--verbose | -v |--dump-json | -j] [--debug] [CLIENT...]</p><p>mandos-ctl {[--enable | -e |--disable | -d] [--bump-timeout | -b] [--start-checker | --stop-checker] [--checker COMMAND | -c COMMAND] [--timeout TIME | -t TIME] [--extended-timeout TIME] [--interval TIME | -i TIME] [--approve-by-default |--deny-by-default] [--approval-delay TIME] [--approval-duration TIME] [--host STRING | -H STRING] [--secret FILENAME | -s FILENAME] [--approve | -A |--deny | -D]} [--debug] {--all | -a | CLIENT...}</p><p>mandos-ctl [--deny | -D] {--remove | -r} [--debug] {--all | -a | CLIENT...}</p><p>mandos-ctl {--is-enabled | -V} [--debug] CLIENT</p><p>mandos-ctl {--help | -h}</p><p>mandos-ctl {--version | -v}</p><p>mandos-ctl --check</p><h2>DESCRIPTION</h2>
<p><b>mandos-ctl</b> is a program to control or query the operation of the Mandos server <b>mandos</b>(8).</p>
<p>This program can be used to change client settings, approve or deny client requests, and to remove clients from the server.</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Show a help message and exit</p>
<p><b>--enable</b>, <b>-e</b></p>
<p>Enable client(s). An enabled client will be eligble to receive its secret.</p>
<p><b>--disable</b>, <b>-d</b></p>
<p>Disable client(s). A disabled client will not be eligble to receive its secret, and no checkers will be started for it.</p>
<p><b>--bump-timeout</b></p>
<p>Bump the timeout of the specified client(s), just as if a checker had completed successfully for it/them.</p>
<p><b>--start-checker</b></p>
<p>Start a new checker now for the specified client(s).</p>
<p><b>--stop-checker</b></p>
<p>Stop any running checker for the specified client(s).</p>
<p><b>--remove</b>, <b>-r</b></p>
<p>Remove the specified client(s) from the server.</p>
<p><b>--checker </b><b></b><i>COMMAND</i>, <b>-c </b><b></b><i>COMMAND</i></p>
<p>Set the <i>checker</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--timeout </b><b></b><i>TIME</i>, <b>-t </b><b></b><i>TIME</i></p>
<p>Set the <i>timeout</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--extended-timeout </b><b></b><i>TIME</i></p>
<p>Set the <i>extended_timeout</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--interval </b><b></b><i>TIME</i>, <b>-i </b><b></b><i>TIME</i></p>
<p>Set the <i>interval</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--approve-by-default</b>, <b>--deny-by-default</b></p>
<p>Set the <i>approved_by_default</i> option of the specified client(s) to True or False, respectively; see <b>mandos-clients.conf</b>(5).</p>
<p><b>--approval-delay </b><b></b><i>TIME</i></p>
<p>Set the <i>approval_delay</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--approval-duration </b><b></b><i>TIME</i></p>
<p>Set the <i>approval_duration</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--host </b><b></b><i>STRING</i>, <b>-H </b><b></b><i>STRING</i></p>
<p>Set the <i>host</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--secret </b><b></b><i>FILENAME</i>, <b>-s </b><b></b><i>FILENAME</i></p>
<p>Set the <i>secfile</i> option of the specified client(s); see <b>mandos-clients.conf</b>(5).</p>
<p><b>--approve</b>, <b>-A</b></p>
<p>Approve client(s) if currently waiting for approval.</p>
<p><b>--deny</b>, <b>-D</b></p>
<p>Deny client(s) if currently waiting for approval.</p>
<p><b>--all</b>, <b>-a</b></p>
<p>Make the client-modifying options modify <i>all</i> clients.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Show all client settings, not just a subset.</p>
<p><b>--dump-json</b>, <b>-j</b></p>
<p>Dump client settings as JSON to standard output.</p>
<p><b>--is-enabled</b>, <b>-V</b></p>
<p>Check if a single client is enabled or not, and exit with a successful exit status only if the client is enabled.</p>
<p><b>--debug</b></p>
<p>Show debug output; currently, this means show D-Bus calls.</p>
<p><b>--check</b></p>
<p>Run self-tests. This includes any unit tests, etc.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program is a small utility to generate new OpenPGP keys for new Mandos clients, and to generate sections for inclusion in clients.conf on the server.</p> <h2>EXIT STATUS</h2>
<p>If the <b>--is-enabled</b> option is used, the exit status will be 0 only if the specified client is enabled.</p> <h2>BUGS</h2>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>To list all clients:</p>
<p><b>mandos-ctl</b></p>
<p>To list <i>all</i> settings for the clients named “foo1.example.org” and “foo2.example.org”:</p>
<p><b>mandos-ctl --verbose foo1.example.org foo2.example.org</b></p>
<p>To enable all clients:</p>
<p><b>mandos-ctl --enable --all</b></p>
<p>To change timeout and interval value for the clients named “foo1.example.org” and “foo2.example.org”:</p>
<p><b>mandos-ctl --timeout=PT5M --interval=PT1M foo1.example.org foo2.example.org</b></p>
<p>To approve all clients currently waiting for approval:</p>
<p><b>mandos-ctl --approve --all</b></p> <h2>SECURITY</h2>
<p>This program must be permitted to access the Mandos server via the D-Bus interface. This normally requires the root user, but could be configured otherwise by reconfiguring the D-Bus server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b>mandos</b>(8), <b>mandos-clients.conf</b>(5), <b>mandos-monitor</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2019 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
