---
title: "password-prompt(8)"
name: "password-prompt"
section: "8"
letter: "p"
url: "/docs/linux/man/8-password-prompt/"
description: "password-prompt – Prompt for a password and output it."
---

<p>password-prompt – Prompt for a password and output it.</p> <h2>SYNOPSIS</h2>
<p>password-prompt [--prefix PREFIX | -p PREFIX] [--prompt PROMPT] [--debug]</p><p>password-prompt {--help | -?}</p><p>password-prompt --usage</p><p>password-prompt {--version | -V}</p><h2>DESCRIPTION</h2>
<p>All <b>password-prompt</b> does is prompt for a password and output any given password to standard output.</p>
<p>This program is not very useful on its own. This program is really meant to run as a plugin in the Mandos client-side system, where it is used as a fallback and alternative to retrieving passwords from a Mandos server.</p>
<p>This program is little more than a <b><a href="/docs/linux/man/3-getpass/">getpass</a></b>(3) wrapper, although actual use of that function is not guaranteed or implied.</p>
<p>This program tries to detect if a Plymouth daemon (<b><a href="/docs/linux/man/8-plymouthd/">plymouthd</a></b>(8)) is running, by looking for a /run/plymouth/pid file or a process named “plymouthd”. If it is detected, this process will immediately exit without doing anything.</p> <h2>OPTIONS</h2>
<p>This program is commonly not invoked from the command line; it is normally started by the Mandos plugin runner, see <b>plugin-runner</b>(8mandos). Any command line options this program accepts are therefore normally provided by the plugin runner, and not directly.</p>
<p><b>--prefix=</b><b></b><i>PREFIX</i>, <b>-p </b><b></b><i>PREFIX</i></p>
<p>Prefix string shown before the password prompt.</p>
<p><b>--prompt=</b><b></b><i>PROMPT</i></p>
<p>The password prompt. Using this option will make this program ignore the <b>CRYPTTAB_SOURCE</b> and <b>CRYPTTAB_NAME</b> environment variables.</p>
<p><b>--debug</b></p>
<p>Enable debug mode. This will enable a lot of output to standard error about what the program is doing. The program will still perform all other functions normally.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Gives a help message about options and their meanings.</p>
<p><b>--usage</b></p>
<p>Gives a short usage message.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Prints the program version.</p> <h2>EXIT STATUS</h2>
<p>If exit status is 0, the output from the program is the password as it was read. Otherwise, if exit status is other than 0, the program has encountered an error, and any output so far could be corrupt and/or truncated, and should therefore be ignored.</p> <h2>ENVIRONMENT</h2>
<p><b>CRYPTTAB_SOURCE</b>, <b>CRYPTTAB_NAME</b></p>
<p>If set, and if the <b>--prompt</b> option is not used, these environment variables will be assumed to contain the source device name and the target device mapper name, respectively, and will be shown as part of the prompt.</p><p>These variables will normally be inherited from <b>plugin-runner</b>(8mandos), which might have in turn inherited them from its calling process.</p>
<p>This behavior is meant to exactly mirror the behavior of <b>askpass</b>, the default password prompter from initramfs-tools.</p> <h2>BUGS</h2>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Note that normally, command line options will not be given directly, but via options for the Mandos <b>plugin-runner</b>(8mandos).</p>
<p>Normal invocation needs no options:</p>
<p><b>password-prompt</b></p>
<p>Show a prefix before the prompt; in this case, a host name. It might be useful to be reminded of which host needs a password, in case of KVM switches, etc.</p>
<p><b>password-prompt --prefix=host.example.org:</b></p>
<p>Run in debug mode.</p>
<p><b>password-prompt --debug</b></p> <h2>SECURITY</h2>
<p>On its own, this program is very simple, and does not exactly present any security risks. The one thing that could be considered worthy of note is this: This program is meant to be run by <b>plugin-runner</b>(8mandos), and will, when run standalone, outside, in a normal environment, immediately output on its standard output any presumably secret password it just received. Therefore, when running this program standalone (which should never normally be done), take care not to type in any real secret password by force of habit, since it would then immediately be shown as output.</p>
<p>To further alleviate any risk of being locked out of a system, the <b>plugin-runner</b>(8mandos) has a fallback mode which does the same thing as this program, only with less features.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b>mandos-client</b>(8mandos), <b>plugin-runner</b>(8mandos), <b><a href="/docs/linux/man/8-plymouthd/">plymouthd</a></b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2019 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
