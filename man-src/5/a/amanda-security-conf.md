---
title: "amanda-security.conf(5)"
name: "amanda-security-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-amanda-security-conf/"
description: "amanda-security.conf – Client configuration file for Amanda"
---

<p>amanda-security.conf – Client configuration file for Amanda</p> <h2>DESCRIPTION</h2>
<p><b>amanda-security.conf</b>(5) is the security configuration file for Amanda. This manpage lists the relevant sections and parameters of this file.</p>
<p>The file must be installed at <b>/etc/amanda-security.conf</b> and only root must be able to write to it. Good permission are:</p>
<p>It must be readable by the amanda user and owned by root. Good permissions are:</p>
<pre>$ ls -l /etc/amanda-security.conf
-rw-r--r--. 1 root root 1994 Jan 29 13:45 /etc/amanda-security.conf</pre>
<p>An example file should be installed at <b>/etc/amanda/amanda-security.conf</b>.</p>
<p>All lines with '#' as the first character ar comment line.</p> <h2>SECURE BINARIES</h2>
<p>The list of all executables amanda can execute as root. The format is as follow:</p>

<pre>   AMANDA_PROGRAM:SYMBOLIC_NAME=REALPATH_TO_BINARY</pre>
<p>This file must contains realpath to executable, with all symbolic links resolved. You can use the 'realpath' command to find them.</p>
<p>Multiple line can be added for the same 'AMANDA_PROGRAM:SYMBOLIC_NAME' if you are using multiple binaries.</p>
<p>The 'AMANDA_PROGRAM:SYMBOLIC_NAME' can be any of the following:</p>
<p>runtar:gnutar_path</p>
<p>The gnutar binary runtar is allowed to run. The default is `amgetconf build.gnutar_path`</p>
<p>amgtar:gnutar_path</p>
<p>The gnutar binary amgtar is allowed to run. The default is `amgetconf build.gnutar_path`</p>
<p>amstar:star_path</p>
<p>The star binary amstar is allowed to run. The default is `amgetconf build.star_path`</p>
<p>ambsdtar:bsdtar_path</p>
<p>The bsdtar binary ambsdtar is allowed to run. The default is `amgetconf build.bsdtar_path`</p> <h2>OTHERS SECURITY PARAMETERS</h2>
<p>restore_by_amanda_user=[yes|no]</p>
<p>Default: no. Set to 'yes' if you want the amanda user to restore file as root, required only if you run amgtar, amstar or ambsdtar as the amanda backup for recovery.</p>
<p>tcp_port_range=int,int</p>
<p>Default: no. Must be set to the range of privileged tcp port amanda can use, required for bsdtcp and krb5 auth. The range is inclusive</p><p>You can find the range you are configured to use with:</p>
<pre>  amgetconf CONF reserved-udp-port</pre> <p>udp_port_range=int,int</p>
<p>Default: no. Must be set to the range of privileged udp port amanda can use, required for bsd and bsdudp auth. The range is inclusive</p><p>You can find the range you are configured to use with:</p>
<pre>  amgetconf CONF reserved-udp-port</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
