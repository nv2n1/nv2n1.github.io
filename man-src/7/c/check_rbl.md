---
title: "check_rbl(7)"
name: "check_rbl"
section: "7"
letter: "c"
url: "/docs/linux/man/7-check_rbl/"
description: "\"check_rbl\" – Check SMTP black- or white- listing status"
---

<p>&quot;check_rbl&quot; – Check SMTP black- or white- listing status</p> <h2>DESCRIPTION</h2>
<p>check_rbl is a Nagios plugin to check SMTP black- or white- listing status</p> <h2>VERSION</h2>
<p>Version 1.7.0</p> <h2>SYNOPSIS</h2>
<pre><code>check_rbl -H hostname --server servername [options]</code></pre><h2>REQUIRED ARGUMENTS</h2>
<pre>  -H, --host=STRING    SMTP server to check. If hostname is given, it will be resolved to its IP first.
  -s, --server=STRING  RBL server (may be repeated)
</pre> <h2>OPTIONS</h2>
<pre> -?, --usage
   Print usage information
 -h, --help
   Print detailed help screen
 -V, --version
   Print version information
 --extra-opts=[section][@file]
   Read options from an ini file. See https://www.monitoring-plugins.org/doc/extra-opts.html
   for usage and examples.
 -c, --critical=INTEGER
   Number of blacklisting servers for a critical warning
 -w, --warning=INTEGER
   Number of blacklisting servers for a warning
 -d, --debug
   Prints debugging information
 -U, --url=STRING
   URL to check. Will be ignored if host is set.
 -r, --retry=INTEGER
   Number of times to try a DNS query (default is 4) 
 --workers=INTEGER
   Number of parallel checks
 --whitelistings, --wl
   Check whitelistings instead of blacklistings
 --query-timeout=INTEGER
   Timeout of the RBL queries
 -a, --append=STRING
   Append string at the end of the plugin output
 -n, --nameserver=STRING
   Use this nameserver IP as DNS resolver (only one server is supported)
 -t, --timeout=INTEGER
   Seconds before plugin times out (default: 15)
 -v, --verbose
   Show details for command-line debugging (can repeat up to 3 times)
</pre> <h2>EXAMPLE</h2>
<pre>  check_rbl -t 30 -H matteocorti.ch -s zen.spamhaus.org -s bl.spamcop.net
</pre> <h2>DIAGNOSTICS</h2>
<p>You can specify multiple --verbose options to increase the program verbosity. --debug can be used to display the process and internals of the querying mechanism.</p> <h2>EXIT STATUS</h2>
<p>0 if OK, 1 in case of a warning, 2 in case of a critical status and 3 in case of an unknown problem</p> <h2>DEPENDENCIES</h2>
<p>check_updates depends on</p>
<ul> <li>Capture::Tiny</li> <li>Data::Validate::Domain</li> <li>Data::Validate::IP</li> <li>Getopt::Long</li> <li>IO::Select</li> <li>Monitoring::Plugin</li> <li>Monitoring::Plugin::Threshold</li> <li>Net::DNS</li> <li>Readonly</li>
</ul> <h2>CONFIGURATION</h2>
<p>Options can be specified in an ini file. See https://www.monitoring-plugins.org/doc/extra-opts.html</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Nagios documentation</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests through the web interface at https://github.com/matteocorti/check_rbl/issues</p> <h2>AUTHOR</h2>
<p>Matteo Corti &lt;matteo@corti.li&gt; See AUTHORS for the complete list</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2022 Matteo Corti &lt;matteo@corti.li&gt;</p>
<p>Copyright (c) 2009 ETH Zurich.</p>
<p>Copyright (c) 2010 Elan Ruusamae &lt;glen@delfi.ee&gt;.</p>
<p>Copyright (c) 2022 Claudio Kuenzler &lt;ck@claudiokuenzler.com&gt;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of GNU general public license (gpl) version 3. See the LICENSE file for details.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Elan Ruusamäe for the improved parallel support and several fixes</p>
<p>Victor V Kudlak for parallel support</p>
<p>Jan Kantert for whitelistings support</p>
