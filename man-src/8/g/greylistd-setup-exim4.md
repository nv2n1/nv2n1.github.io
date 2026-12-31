---
title: "greylistd-setup-exim4(8)"
name: "greylistd-setup-exim4"
section: "8"
letter: "g"
url: "/docs/linux/man/8-greylistd-setup-exim4/"
description: "greylistd-setup-exim4 – add/remove support for greylistd in Exim 4"
---

<p>greylistd-setup-exim4 – add/remove support for greylistd in Exim 4</p> <h2>SYNOPSIS</h2>
<pre><code>greylistd-setup-exim4 {add|remove|test} [file acl_name] [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p>This utility configures, deconfigures, or tests for greylistd support in the given Exim 4 configuration file and Access Control List (ACL).</p>
<p>If no file or ACL name is supplied, changes are made to the default configuration files and ACLs for your distribution.</p> <h2>USAGE</h2>
<p>The following commands are available:</p>
<dl> 
<dt><b>add</b></dt> 
<dd>Adds greylistd statement(s).</dd> 
<dt><b>remove</b></dt> 
<dd>Removes existing greylistd statement(s).</dd> 
<dt><b>test</b></dt> 
<dd>Tests for the presence of greylistd statement(s), without making any changes. A zero exit status indicates that the statement(s) exist(s).</dd>
</dl>
<p>The following options are available:</p>
<dl> 
<dt><b>-quiet</b></dt> 
<dd>Normally, the result of the operation is printed on standard error; this option inhibits output.</dd> 
<dt><b>-no-fail</b></dt> 
<dd>Always exit with a zero status, even on failure. If this option is given, only the result of successful operations are printed.</dd> 
<dt><b>-no-reload</b></dt> 
<dd>Normally, if any changes were made to the Exim 4 configuration files, <b>greylistd-setup-exim4</b> invokes the Exim 4 init script, telling Exim to reload its configuration files. This option inhibits this behavior.</dd> 
<dt><b>-netmask=</b><i>size</i></dt> 
<dd>In the statement that is inserted in the Exim 4 configuration file, the remote host address is one of the items that is passed on to greylistd. This option causes the host address to be filtered through a netmask of the given size first. Useful values are between 16 and 31 for IPv4.</dd> 
<dt><b>-acltype=</b>{<b>rcpt</b>|<b>data</b>}</dt> 
<dd>Used in conjunction with the <b>add</b> command to insert a statement suitable for use in an ACL used to validate the SMTP <b>RCPT TO:</b> command or the message <b>DATA</b>, respectively. This is implicit when the supplied ACL name contains either of the substrings &quot;<b>rcpt</b>&quot; or &quot;<b>data</b>&quot; (such as Debian's default &quot;<b>acl_check_rcpt</b>&quot; and &quot;<b>acl_check_data</b>&quot; ACLs). Otherwise, this option has to be present for the <b>add</b> command.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>greylistd-setup-exim4 add -netmask=24</b></dt> 
<dd>Adds greylistd statements to any <b>acl_check_rcpt</b> and <b>acl_check_data</b> ACLs found in any of the following files: <p> <br/> - /etc/exim4/exim4.conf.template <br/> - /etc/exim4/conf.d/acl/30_exim4-config_check_rcpt <br/> - /etc/exim4/conf.d/acl/40_exim4-config_check_data</p> <p>In these statements, the data passed to greylistd includes the host address filtered through a 24-bit netmask, rather than the host's unique IP address. This allows for pools of several Mail Sending Agents (MSAs) within a given network to be treated as a single host.</p> <p>If successful, Exim 4 is told to reload its configuration files. If a statement already exists, nothing happens - but the program exits unsuccessfully (non-zero return code).</p> </dd> 
<dt><b>greylistd-setup-exim4 remove -quiet</b></dt> 
<dd>Remove greylisting support from the above configuration files and ACLs. If greylistd statements exist in these files and ACLs, they are removed, and Exim 4 will reload its configuration files. The exit code indicates whether the statements were present and are now successfully removed; but no results are printed.</dd> 
<dt><b>greylistd-setup-exim4 add /etc/exim4/exim4.conf.template acl_check_rcpt -no-reload</b></dt> 
<dd>If no greylistd statements already exists in the <b>acl_check_rcpt</b> ACL in the file <b>/etc/exim4/exim4.conf.template</b>, one is inserted. In this case, the Exim 4 daemon is then NOT told to reload its configuration files.</dd>
</dl> <h2>BUGS</h2>
<p>The statement that is inserted by this utility presumes that the Exim 4 configuration comes from Debian's &quot;<b>exim4-config</b>&quot; package. Specifically, it makes use of the <b>+relay_from_hosts</b> host list, the <b>+local_domains</b> and <b>+relay_to_domains</b> domain lists, and the <b>acl_local_deny_exceptions</b> ACL. A more generalized approach is on my, ahem, to-do list.</p> <h2>AUTHOR</h2>
<p>This python script and manual page is written by Tor Slettnes, originally for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2005 Tor Slettnes.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>On a Debian GNU/Linux system, the full text of the GPL is available in /usr/share/common-licenses/GPL. It is also available at:</p>
<p> <br/> http://www.gnu.org/licenses/gpl.html</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-greylist/">greylist</a></b>(1), <b><a href="/docs/linux/man/8-greylistd/">greylistd</a></b>(8), <b>/usr/share/doc/exim4/spec.txt.gz</b></p>
