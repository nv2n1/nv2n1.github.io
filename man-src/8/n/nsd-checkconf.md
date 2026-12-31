---
title: "nsd-checkconf(8)"
name: "nsd-checkconf"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsd-checkconf/"
description: "nsd-checkconf – NSD configuration file checker."
---

<p><b>nsd-checkconf</b> - NSD configuration file checker.</p> <h2>SYNOPSIS</h2>
<pre><code>nsd-checkconf [-v] [-f] [-h] [-o option] [-z zonename] [-p pattern] [-s keyname] [-t tlsauthname] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>nsd-checkconf</b> reads a configuration file. It prints parse errors to standard error, and performs additional checks on the contents. The configfile format is described in <a href="/docs/linux/man/5-nsd-conf/">nsd.conf</a>(5).</p>
<p>The utility of this program is to check a config file for errors before using it in <a href="/docs/linux/man/8-nsd/">nsd</a>(8). This program can also be used for shell scripts to access the nsd config file, using the -o and -z options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>After reading print the options to standard output in configfile format. Without this option, only success or parse errors are reported.</dd> 
<dt><b>-f</b></dt> 
<dd>Print full pathname when used with files, like with -o pidfile. This includes the chroot in the way it is applied to the pidfile.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage help information and exit.</dd> 
<dt><b>-o<i> option</i></b></dt> 
<dd>Return only this option from the config file. This option can be used in conjunction with the <b>-z</b> and the <b>-p</b> option, or without them to query the server: section. The special value <i>zones</i> prints out a list of configured zones. The special value <i>patterns</i> prints out a list of configured patterns. <p>This option can be used to parse the config file from the shell. If the <b>-z</b> option is given, but the <b>-o</b> option is not given, nothing is printed.</p> </dd> 
<dt><b>-s<i> keyname</i></b></dt> 
<dd>Prints the key secret (base64 blob) configured for this key in the config file. Used to help shell scripts parse the config file.</dd> 
<dt><b>-t<i> tls-auth</i></b></dt> 
<dd>Prints the authentication domain name configured for this tls-auth clause in the config file. Used to help shell scripts parse the config file.</dd> 
<dt><b>-p<i> pattern</i></b></dt> 
<dd>Return the option specified with <b>-o</b> for the given pattern name.</dd> 
<dt><b>-z<i> zonename</i></b></dt> 
<dd>Return the option specified with <b>-o</b> for zone 'zonename'. <p>If this option is not given, the server section of the config file is used.</p> <p>The -o, -s and -z option print configfile options to standard output.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/nsd/nsd.conf</dt> 
<dd>default <b>NSD</b> configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-nsd/">nsd</a></i>(8), <i><a href="/docs/linux/man/5-nsd-conf/">nsd.conf</a></i>(5), <i><a href="/docs/linux/man/8-nsd-control/">nsd-control</a></i>(8)</p> <h2>AUTHORS</h2>
<p><b>NSD</b> was written by NLnet Labs and RIPE NCC joint team. Please see CREDITS file in the distribution for further details.</p>
