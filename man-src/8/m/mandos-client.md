---
title: "mandos-client(8)"
name: "mandos-client"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandos-client/"
description: "mandos-client – Client for Mandos"
---

<p>mandos-client – Client for Mandos</p> <h2>SYNOPSIS</h2>
<p>mandos-client [--connect ADDRESS:PORT | -c ADDRESS:PORT] [--interface NAME[,NAME...] | -i NAME[,NAME...]...] [--pubkey FILE | -p FILE] [--seckey FILE | -s FILE] [--tls-privkey FILE | -t FILE] [--tls-pubkey FILE | -T FILE] [--priority STRING] [--dh-bits BITS] [--dh-params FILE] [--delay SECONDS] [--retry SECONDS] [--network-hook-dir DIR] [--debug]</p><p>mandos-client {--help | -?}</p><p>mandos-client --usage</p><p>mandos-client {--version | -V}</p><h2>DESCRIPTION</h2>
<p><b>mandos-client</b> is a client program that communicates with <b>mandos</b>(8) to get a password. In slightly more detail, this client program brings up network interfaces, uses the interfaces’ IPv6 link-local addresses to get network connectivity, uses Zeroconf to find servers on the local network, and communicates with servers using TLS with a raw public key to ensure authenticity and confidentiality. This client program keeps running, trying all servers on the network, until it receives a satisfactory reply or a TERM signal. After all servers have been tried, all servers are periodically retried. If no servers are found it will wait indefinitely for new servers to appear.</p>
<p>The network interfaces are selected like this: If any interfaces are specified using the <b>--interface</b> option, those interface are used. Otherwise, <b>mandos-client</b> will use all interfaces that are not loopback interfaces, are not point-to-point interfaces, are capable of broadcasting and do not have the NOARP flag (see <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7)). (If the <b>--connect</b> option is used, point-to-point interfaces and non-broadcast interfaces are accepted.) If any used interfaces are not up and running, they are first taken up (and later taken down again on program exit).</p>
<p>Before network interfaces are selected, all “network hooks” are run; see the section called “NETWORK HOOKS”.</p>
<p>This program is not meant to be run directly; it is really meant to be run by other programs in the initial RAM disk environment; see the section called “OVERVIEW”.</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p>This program is commonly not invoked from the command line; it is normally started by another program as described in the section called “DESCRIPTION”. Any command line options this program accepts are therefore normally provided by the invoking program, and not directly.</p>
<p><b>--connect=</b><b></b><i>ADDRESS</i><b>:</b><b></b><i>PORT</i>, <b>-c </b><b></b><i>ADDRESS</i><b>:</b><b></b><i>PORT</i></p>
<p>Do not use Zeroconf to locate servers. Connect directly to only one specified Mandos server. Note that an IPv6 address has colon characters in it, so the <i>last</i> colon character is assumed to separate the address from the port number.</p><p>Normally, Zeroconf would be used to locate Mandos servers, in which case this option would only be used when testing and debugging.</p> <p><b>--interface=</b><b></b><i>NAME</i><b>[,</b><i>NAME</i>...], <b>-i </b><b></b><i>NAME</i><b>[,</b><i>NAME</i>...]</p>
<p>Comma separated list of network interfaces that will be brought up and scanned for Mandos servers to connect to. The default is the empty string, which will automatically use all appropriate interfaces.</p><p>If the <b>--connect</b> option is used, and exactly one interface name is specified (except “none”), this specifies the interface to use to connect to the address given.</p>
<p>Note that since this program will normally run in the initial RAM disk environment, the interface must be an interface which exists at that stage. Thus, the interface can normally not be a pseudo-interface such as “br0” or “tun0”; such interfaces will not exist until much later in the boot process, and can not be used by this program, unless created by a “network hook” — see the section called “NETWORK HOOKS”.</p>
<p><i>NAME</i> can be the string “none”; this will make <b>mandos-client</b> only bring up interfaces specified <i>before</i> this string. This is not recommended, and only meant for advanced users.</p> <p><b>--pubkey=</b><b></b><i>FILE</i>, <b>-p </b><b></b><i>FILE</i></p>
<p>OpenPGP public key file name. The default name is “/conf/conf.d/mandos/pubkey.txt”.</p>
<p><b>--seckey=</b><b></b><i>FILE</i>, <b>-s </b><b></b><i>FILE</i></p>
<p>OpenPGP secret key file name. The default name is “/conf/conf.d/mandos/seckey.txt”.</p>
<p><b>--tls-pubkey=</b><b></b><i>FILE</i>, <b>-T </b><b></b><i>FILE</i></p>
<p>TLS raw public key file name. The default name is “/conf/conf.d/mandos/tls-pubkey.pem”.</p>
<p><b>--tls-privkey=</b><b></b><i>FILE</i>, <b>-t </b><b></b><i>FILE</i></p>
<p>TLS secret key file name. The default name is “/conf/conf.d/mandos/tls-privkey.pem”.</p>
<p><b>--priority=</b><b></b><i>STRING</i></p>
<p>GnuTLS priority string for the TLS handshake. The default is</p><p>“SECURE128:!CTYPE-X.509:+CTYPE-RAWPK:!RSA:!VERS-ALL:+VERS-TLS1.3:%PROFILE_ULTRA” when using raw public keys in TLS, and “SECURE256:!CTYPE-X.509:+CTYPE-OPENPGP:!RSA:+SIGN-DSA-SHA256” when using OpenPGP keys in TLS,. See <b><a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a></b>(3) for the syntax. <i>Warning</i>: changing this may make the TLS handshake fail, making server-client communication impossible. Changing this option may also make the network traffic decryptable by an attacker.</p> <p><b>--dh-bits=</b><b></b><i>BITS</i></p>
<p>Sets the number of bits to use for the prime number in the TLS Diffie-Hellman key exchange. The default value is selected automatically based on the GnuTLS security profile set in its priority string. Note that if the <b>--dh-params</b> option is used, the values from that file will be used instead.</p>
<p><b>--dh-params=</b><b></b><i>FILE</i></p>
<p>Specifies a PEM-encoded PKCS#3 file to read the parameters needed by the TLS Diffie-Hellman key exchange from. If this option is not given, or if the file for some reason could not be used, the parameters will be generated on startup, which will take some time and processing power. Those using servers running under time, power or processor constraints may want to generate such a file in advance and use this option.</p>
<p><b>--delay=</b><b></b><i>SECONDS</i></p>
<p>After bringing a network interface up, the program waits for the interface to arrive in a “running” state before proceeding. During this time, the kernel log level will be lowered to reduce clutter on the system console, alleviating any other plugins which might be using the system console. This option sets the upper limit of seconds to wait. The default is 2.5 seconds.</p>
<p><b>--retry=</b><b></b><i>SECONDS</i></p>
<p>All Mandos servers are tried repeatedly until a password is received. This value specifies, in seconds, how long between each successive try <i>for the same server</i>. The default is 10 seconds.</p>
<p><b>--network-hook-dir=</b><b></b><i>DIR</i></p>
<p>Network hook directory. The default directory is “/lib/mandos/network-hooks.d”.</p>
<p><b>--debug</b></p>
<p>Enable debug mode. This will enable a lot of output to standard error about what the program is doing. The program will still perform all other functions normally.</p><p>It will also enable debug mode in the Avahi and GnuTLS libraries, making them print large amounts of debugging output.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Gives a help message about options and their meanings.</p>
<p><b>--usage</b></p>
<p>Gives a short usage message.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Prints the program version.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program is the client part. It is run automatically in an initial RAM disk environment.</p>
<p>In an initial RAM disk environment using <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), this program is started by the Mandos <b>password-agent</b>(8mandos), which in turn is started automatically by the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) “Password Agent” system.</p>
<p>In the case of a non-<b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) environment, this program is started as a plugin of the Mandos <b>plugin-runner</b>(8mandos), which runs in the initial RAM disk environment because it is specified as a “keyscript” in the <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5) file.</p>
<p>This program could, theoretically, be used as a keyscript in /etc/crypttab, but it would then be impossible to enter a password for the encrypted root disk at the console, since this program does not read from the console at all.</p> <h2>EXIT STATUS</h2>
<p>This program will exit with a successful (zero) exit status if a server could be found and the password received from it could be successfully decrypted and output on standard output. The program will exit with a non-zero exit status only if a critical error occurs. Otherwise, it will forever connect to any discovered Mandos servers, trying to get a decryptable password and print it.</p> <h2>ENVIRONMENT</h2>
<p><b>MANDOSPLUGINHELPERDIR</b></p>
<p>This environment variable will be assumed to contain the directory containing any helper executables. The use and nature of these helper executables, if any, is purposely not documented.</p>
<p>This program does not use any other environment variables, not even the ones provided by <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p> <h2>NETWORK HOOKS</h2>
<p>If a network interface like a bridge or tunnel is required to find a Mandos server, this requires the interface to be up and running before <b>mandos-client</b> starts looking for Mandos servers. This can be accomplished by creating a “network hook” program, and placing it in a special directory.</p>
<p>Before the network is used (and again before program exit), any runnable programs found in the network hook directory are run with the argument “start” or “stop”. This should bring up or down, respectively, any network interface which <b>mandos-client</b> should use.</p> <h3>REQUIREMENTS</h3>
<p>A network hook must be an executable file, and its name must consist entirely of upper and lower case letters, digits, underscores, periods, and hyphens.</p>
<p>A network hook will receive one argument, which can be one of the following:</p>
<p>start</p>
<p>This should make the network hook create (if necessary) and bring up a network interface.</p>
<p>stop</p>
<p>This should make the network hook take down a network interface, and delete it if it did not exist previously.</p>
<p>files</p>
<p>This should make the network hook print, <i>one file per line</i>, all the files needed for it to run. (These files will be copied into the initial RAM filesystem.) Typical use is for a network hook which is a shell script to print its needed binaries.</p><p>It is not necessary to print any non-executable files already in the network hook directory, these will be copied implicitly if they otherwise satisfy the name requirements.</p> <p>modules</p>
<p>This should make the network hook print, <i>on separate lines</i>, all the kernel modules needed for it to run. (These modules will be copied into the initial RAM filesystem.) For instance, a tunnel interface needs the “tun” module.</p>
<p>The network hook will be provided with a number of environment variables:</p>
<p><b>MANDOSNETHOOKDIR</b></p>
<p>The network hook directory, specified to <b>mandos-client</b> by the <b>--network-hook-dir</b> option. Note: this should <i>always</i> be used by the network hook to refer to itself or any files in the hook directory it may require.</p>
<p><b>DEVICE</b></p>
<p>The network interfaces, as specified to <b>mandos-client</b> by the <b>--interface</b> option, combined to one string and separated by commas. If this is set, and does not contain the interface a hook will bring up, there is no reason for a hook to continue.</p>
<p><b>MODE</b></p>
<p>This will be the same as the first argument; i.e. “start”, “stop”, “files”, or “modules”.</p>
<p><b>VERBOSITY</b></p>
<p>This will be the “1” if the <b>--debug</b> option is passed to <b>mandos-client</b>, otherwise “0”.</p>
<p><b>DELAY</b></p>
<p>This will be the same as the <b>--delay</b> option passed to <b>mandos-client</b>. Is only set if <b>MODE</b> is “start” or “stop”.</p>
<p><b>CONNECT</b></p>
<p>This will be the same as the <b>--connect</b> option passed to <b>mandos-client</b>. Is only set if <b>--connect</b> is passed and <b>MODE</b> is “start” or “stop”.</p>
<p>A hook may not read from standard input, and should be restrictive in printing to standard output or standard error unless <i>VERBOSITY</i> is “1”.</p> <h2>FILES</h2>
<p>/conf/conf.d/mandos/pubkey.txt, /conf/conf.d/mandos/seckey.txt</p>
<p>OpenPGP public and private key files, in “ASCII Armor” format. These are the default file names, they can be changed with the <b>--pubkey</b> and <b>--seckey</b> options.</p>
<p>/conf/conf.d/mandos/tls-pubkey.pem, /conf/conf.d/mandos/tls-privkey.pem</p>
<p>Public and private raw key files, in “PEM” format. These are the default file names, they can be changed with the <b>--tls-pubkey</b> and <b>--tls-privkey</b> options.</p>
<p>/lib/mandos/network-hooks.d</p>
<p>Directory where network hooks are located. Change this with the <b>--network-hook-dir</b> option. See the section called “NETWORK HOOKS”.</p> <h2>BUGS</h2>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Note that normally, command line options will not be given directly, but passed on via the program responsible for starting this program; see the section called “OVERVIEW”.</p>
<p>Normal invocation needs no options, if the network interfaces can be automatically determined:</p>
<p><b>mandos-client</b></p>
<p>Search for Mandos servers (and connect to them) using one specific interface:</p>
<p><b>mandos-client --interface eth1</b></p>
<p>Run in debug mode, and use custom keys:</p>
<p><b>mandos-client --debug --pubkey keydir/pubkey.txt --seckey keydir/seckey.txt --tls-pubkey keydir/tls-pubkey.pem --tls-privkey keydir/tls-privkey.pem</b></p>
<p>Run in debug mode, with custom keys, and do not use Zeroconf to locate a server; connect directly to the IPv6 link-local address “fe80::aede:48ff:fe71:f6f2”, port 4711, using interface eth2:</p>
<p><b>mandos-client --debug --pubkey keydir/pubkey.txt --seckey keydir/seckey.txt --tls-pubkey keydir/tls-pubkey.pem --tls-privkey keydir/tls-privkey.pem --connect fe80::aede:48ff:fe71:f6f2:4711 --interface eth2</b></p> <h2>SECURITY</h2>
<p>This program assumes that it is set-uid to root, and will switch back to the original (and presumably non-privileged) user and group after bringing up the network interface.</p>
<p>To use this program for its intended purpose (see the section called “PURPOSE”), the password for the root file system will have to be given out to be stored in a server computer, after having been encrypted using an OpenPGP key. This encrypted data which will be stored in a server can only be decrypted by the OpenPGP key, and the data will only be given out to those clients who can prove they actually have that key. This key, however, is stored unencrypted on the client side in its initial RAM disk image file system. This is normally readable by all, but this is normally fixed during installation of this program; file permissions are set so that no-one is able to read that file.</p>
<p>The only remaining weak point is that someone with physical access to the client hard drive might turn off the client computer, read the OpenPGP and TLS keys directly from the hard drive, and communicate with the server. To safeguard against this, the server is supposed to notice the client disappearing and stop giving out the encrypted data. Therefore, it is important to set the timeout and checker interval values tightly on the server. See <b>mandos</b>(8).</p>
<p>It will also help if the checker program on the server is configured to request something from the client which can not be spoofed by someone else on the network, like SSH server key fingerprints, and unlike unencrypted ICMP echo (“ping”) replies.</p>
<p><i>Note</i>: This makes it completely insecure to have Mandos clients which dual-boot to another operating system which is <i>not</i> trusted to keep the initial RAM disk image confidential.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5), <b>mandos</b>(8), <b>password-agent</b>(8mandos), <b>plugin-runner</b>(8mandos)</p>
<p><b>Zeroconf</b>[1]</p>
<p>Zeroconf is the network protocol standard used for finding Mandos servers on the local network.</p>
<p><b>Avahi</b>[2]</p>
<p>Avahi is the library this program calls to find Zeroconf services.</p>
<p><b>GnuTLS</b>[3]</p>
<p>GnuTLS is the library this client uses to implement TLS for communicating securely with the server, and at the same time send the public key to the server.</p>
<p><b>GPGME</b>[4]</p>
<p>GPGME is the library used to decrypt the OpenPGP data sent by the server.</p>
<p>RFC 4291: IP Version 6 Addressing Architecture</p> <p>Section 2.2: Text Representation of Addresses</p>

<p>Section 2.5.5.2: IPv4-Mapped IPv6 Address</p>

<p>Section 2.5.6, Link-Local IPv6 Unicast Addresses</p>
<p>This client uses IPv6 link-local addresses, which are immediately usable since a link-local addresses is automatically assigned to a network interface when it is brought up.</p> <p>RFC 5246: The Transport Layer Security (TLS) Protocol Version 1.2</p>
<p>TLS 1.2 is the protocol implemented by GnuTLS.</p>
<p>RFC 4880: OpenPGP Message Format</p>
<p>The data received from the server is binary encrypted OpenPGP data.</p>
<p>RFC 7250: Using Raw Public Keys in Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS)</p>
<p>This is implemented by GnuTLS in version 3.6.6 and is, if present, used by this program so that raw public keys can be used.</p>
<p>RFC 6091: Using OpenPGP Keys for Transport Layer Security</p>
<p>This is implemented by GnuTLS before version 3.6.0 and is, if present, used by this program so that OpenPGP keys can be used.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2024 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Zeroconf</dd>
</dl>
<p>http://www.zeroconf.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>Avahi</dd>
</dl>
<p>https://www.avahi.org/</p>
<dl> 
<dt> 3.</dt> 
<dd>GnuTLS</dd>
</dl>
<p>https://www.gnutls.org/</p>
<dl> 
<dt> 4.</dt> 
<dd>GPGME</dd>
</dl>
<p>https://www.gnupg.org/related_software/gpgme/</p>
