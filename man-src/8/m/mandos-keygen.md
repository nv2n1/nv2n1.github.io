---
title: "mandos-keygen(8)"
name: "mandos-keygen"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandos-keygen/"
description: "mandos-keygen – Generate key and password for Mandos client and server."
---

<p>mandos-keygen – Generate key and password for Mandos client and server.</p> <h2>SYNOPSIS</h2>
<p>mandos-keygen [--dir DIRECTORY | -d DIRECTORY] [--type KEYTYPE | -t KEYTYPE] [--length BITS | -l BITS] [--subtype KEYTYPE | -s KEYTYPE] [--sublength BITS | -L BITS] [--name NAME | -n NAME] [--email ADDRESS | -e ADDRESS] [--comment TEXT | -c TEXT] [--expire TIME | -x TIME] [--tls-keytype KEYTYPE | -T KEYTYPE] [--force | -f]</p><p>mandos-keygen {--password | -p | --passfile FILE | -F FILE} [--dir DIRECTORY | -d DIRECTORY] [--name NAME | -n NAME] [--no-ssh | -S]</p><p>mandos-keygen {--help | -h}</p><p>mandos-keygen {--version | -v}</p><h2>DESCRIPTION</h2>
<p><b>mandos-keygen</b> is a program to generate the TLS and OpenPGP keys used by <b>mandos-client</b>(8mandos). The keys are normally written to /etc/keys/mandos for later installation into the initrd image, but this, and most other things, can be changed with command line options.</p>
<p>This program can also be used with the <b>--password</b> or <b>--passfile</b> options to generate a ready-made section for clients.conf (see <b>mandos-clients.conf</b>(5)).</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Show a help message and exit</p>
<p><b>--dir </b><b></b><i>DIRECTORY</i>, <b>-d </b><b></b><i>DIRECTORY</i></p>
<p>Target directory for key files. Default is /etc/keys/mandos.</p>
<p><b>--type </b><b></b><i>TYPE</i>, <b>-t </b><b></b><i>TYPE</i></p>
<p>OpenPGP key type. Default is “RSA”.</p>
<p><b>--length </b><b></b><i>BITS</i>, <b>-l </b><b></b><i>BITS</i></p>
<p>OpenPGP key length in bits. Default is 4096.</p>
<p><b>--subtype </b><b></b><i>KEYTYPE</i>, <b>-s </b><b></b><i>KEYTYPE</i></p>
<p>OpenPGP subkey type. Default is “RSA”</p>
<p><b>--sublength </b><b></b><i>BITS</i>, <b>-L </b><b></b><i>BITS</i></p>
<p>OpenPGP subkey length in bits. Default is 4096.</p>
<p><b>--email </b><b></b><i>ADDRESS</i>, <b>-e </b><b></b><i>ADDRESS</i></p>
<p>Email address of key. Default is empty.</p>
<p><b>--comment </b><b></b><i>TEXT</i>, <b>-c </b><b></b><i>TEXT</i></p>
<p>Comment field for key. Default is empty.</p>
<p><b>--expire </b><b></b><i>TIME</i>, <b>-x </b><b></b><i>TIME</i></p>
<p>Key expire time. Default is no expiration. See <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) for syntax.</p>
<p><b>--tls-keytype </b><b></b><i>KEYTYPE</i>, <b>-T </b><b></b><i>KEYTYPE</i></p>
<p>TLS key type. Default is “ed25519”</p>
<p><b>--force</b>, <b>-f</b></p>
<p>Force overwriting old key.</p>
<p><b>--password</b>, <b>-p</b></p>
<p>Prompt for a password and encrypt it with the key already present in either /etc/keys/mandos or the directory specified with the <b>--dir</b> option. Outputs, on standard output, a section suitable for inclusion in <b>mandos-clients.conf</b>(8). The host name or the name specified with the <b>--name</b> option is used for the section header. All other options are ignored, and no key is created. Note: white space is stripped from the beginning and from the end of the password; See the section called “BUGS”.</p>
<p><b>--passfile </b><b></b><i>FILE</i>, <b>-F </b><b></b><i>FILE</i></p>
<p>The same as <b>--password</b>, but read from <i>FILE</i>, not the terminal, and white space is not stripped from the password in any way.</p>
<p><b>--no-ssh</b>, <b>-S</b></p>
<p>When <b>--password</b> or <b>--passfile</b> is given, this option will prevent <b>mandos-keygen</b> from calling <b>ssh-keyscan</b> to get an SSH fingerprint for this host and, if successful, output suitable config options to use this fingerprint as a <b>checker</b> option in the output. This is otherwise the default behavior.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program is a small utility to generate new TLS and OpenPGP keys for new Mandos clients, and to generate sections for inclusion in clients.conf on the server.</p> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if a new key (or password, if the <b>--password</b> option was used) was successfully created, otherwise not.</p> <h2>ENVIRONMENT</h2>
<p><b>TMPDIR</b></p>
<p>If set, temporary files will be created here. See <b><a href="/docs/linux/man/1-mktemp/">mktemp</a></b>(1).</p> <h2>FILES</h2>
<p>Use the <b>--dir</b> option to change where <b>mandos-keygen</b> will write the key files. The default file names are shown here.</p>
<p>/etc/keys/mandos/seckey.txt</p>
<p>OpenPGP secret key file which will be created or overwritten.</p>
<p>/etc/keys/mandos/pubkey.txt</p>
<p>OpenPGP public key file which will be created or overwritten.</p>
<p>/etc/keys/mandos/tls-privkey.pem</p>
<p>Private key file which will be created or overwritten.</p>
<p>/etc/keys/mandos/tls-pubkey.pem</p>
<p>Public key file which will be created or overwritten.</p>
<p>/tmp</p>
<p>Temporary files will be written here if <i>TMPDIR</i> is not set.</p> <h2>BUGS</h2>
<p>The <b>--password</b>/<b>-p</b> option strips white space from the start and from the end of the password before using it. If this is a problem, use the <b>--passfile</b> option instead, which does not do this.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Normal invocation needs no options:</p>
<p><b>mandos-keygen</b></p>
<p>Create key in another directory and of another type. Force overwriting old key files:</p>
<p><b>mandos-keygen --dir ~/keydir --type RSA --force</b></p>
<p>Prompt for a password, encrypt it with the keys in /etc/keys/mandos and output a section suitable for clients.conf.</p>
<p><b>mandos-keygen --password</b></p>
<p>Prompt for a password, encrypt it with the keys in the client-key directory and output a section suitable for clients.conf.</p>
<p><b>mandos-keygen --password --dir client-key</b></p> <h2>SECURITY</h2>
<p>The <b>--type</b>, <b>--length</b>, <b>--subtype</b>, and <b>--sublength</b> options can be used to create keys of low security. If in doubt, leave them to the default values.</p>
<p>The key expire time is <i>not</i> guaranteed to be honored by <b>mandos</b>(8).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>mandos-clients.conf</b>(5), <b>mandos</b>(8), <b>mandos-client</b>(8mandos), <b><a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2019 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
