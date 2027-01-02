---
title: "cpu(8)"
name: "cpu"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cpu/"
description: "cpu – A tool for user and group administration"
---

<p>cpu – A tool for user and group administration</p> <h2>SYNOPSIS</h2>
<pre><code>cpu [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>CPU is a tool for user administration, that was initially based on FreeBSD's pw(8). This tool will allow you to administer users and groups on several different backends currently including LDAP and flat files. Please see the website http://cpu.sourceforge.net for more information, or help improve the man page.</p> <h2>OPTIONS</h2>
<p>There are two kinds of options; options for CPU and options for CPU modules. There are only four options for CPU, they are as follows:</p>
<dl> 
<dt>-C <i>configfile</i>, --config <i>configfile</i></dt> 
<dd>The configuration file to be used by CPU. The options in this file are used for CPU modules.</dd> 
<dt>-h, --help</dt> 
<dd>Display help for CPU. If specified in conjunction with the -m option the help for that particular module is displayed.</dd> 
<dt>-M <i>method</i>, --method=<i>method</i></dt> 
<dd>This is the method of administration. Current options are ldap or passwd (passwd is not yet working). This can be specified in the configuration file.</dd> 
<dt>-V, --version</dt> 
<dd>Display the version of the software.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cpu.conf(5) cpu-ldap(8)</b></p> <h2>AUTHORS</h2>
<p>Blake Matheny &lt;bmatheny@purdue.edu&gt;</p>
<p>The current version of this software is always available at <i>http://cpu.sourceforge.net</i></p> <h2>BUGS</h2>
<p>To report a bug or problem, please e-mail:</p>
<p>cpu-users@lists.sourceforge.net</p>
 <h2>TODO</h2>
<p>See TODO file that accompanied software. Please e-mail us with any additional suggestions.</p>
