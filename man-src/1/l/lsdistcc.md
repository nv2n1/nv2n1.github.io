---
title: "lsdistcc(1)"
name: "lsdistcc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsdistcc/"
description: "lsdistcc – simple distcc server discovery"
---

<p>lsdistcc – simple distcc server discovery</p>
 <h2>SYNOPSIS</h2>
<p>lsdistcc [OPTIONS] [FORMAT]</p><p>lsdistcc [OPTIONS] host1 ...</p><h2>DESCRIPTION</h2>
<p><b>lsdistcc</b> autodetects listening distcc servers either by looking in DNS for hosts named according to a given <i>FORMAT</i>, or by checking the host names given on the command line.</p>
<p>Hosts are considered good servers based solely on whether their name fits the format and whether they are listening on the right port (and optionally whether they respond when you send them a compile job).</p>
<p>Scans for hosts named according to <i>FORMAT</i> (default is &quot;distcc%d&quot;; see <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)) and starting from 1, so hosts such as distcc1, distcc2, and so on. Stops after 7 seconds or the first host name that does not resolve. Prints the names of all such servers listening on distcc's port.</p>
<p>If a list of host names is given in the command line, <b>lsdistcc</b> will only check those hosts.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Displays summary instructions  </dd> 
<dt><b>-l</b></dt> 
<dd>Output latency in milliseconds after each hostname (not including DNS latency)  </dd> 
<dt><b>-n</b></dt> 
<dd>Print IP address rather than name  </dd> 
<dt><b>-x</b></dt> 
<dd>Append ,down to down hosts in host list  </dd> 
<dt><b>-t</b><i>TIMEOUT</i></dt> 
<dd>Set number of seconds to stop searching after [7]  </dd> 
<dt><b>-h</b><i>HTIMEOUT</i></dt> 
<dd>Set number of milliseconds before retrying gethostbyname [500]  </dd> 
<dt><b>-c</b><i>CTIMEOUT</i></dt> 
<dd>Set number of milliseconds before giving up on connect [900] (0 to inhibit connect)  </dd> 
<dt><b>-k</b><i>KTIMEOUT</i></dt> 
<dd>Set number of milliseconds before giving up on compile [1500] (0 to inhibit compile)  </dd> 
<dt><b>-m</b><i>BITS</i></dt> 
<dd>Set number of bits of address that must match first host found [0]  </dd> 
<dt><b>-o</b><i>OVERLAP</i></dt> 
<dd>Set number of extra DNS requests to send [1]  </dd> 
<dt><b>-g</b><i>DNSGAP</i></dt> 
<dd>Set number of missing DNS entries to tolerate [0]  </dd> 
<dt><b>-r</b><i>PORT</i></dt> 
<dd>Port to connect to [3632]  </dd> 
<dt><b>-P</b><i>PROTOCOL</i></dt> 
<dd>Protocol version to use (1-3) [1]  </dd> 
<dt><b>-p</b><i>COMPILER</i></dt> 
<dd>Name of compiler to use [none]  </dd> 
<dt><b>-d</b></dt> 
<dd>Append DNS domain name to format  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Scan for servers named distcc1, distcc2, ... that provide a compiler named gcc-4.6 and include their latencies in the output:</p>

<p>$ lsdistcc -l -pgcc-4.6</p>
<p>Scan for a compiler named gcc-4.6 on the servers hosta, somehost, hostx, and hosty:</p>

<p>$ lsdistcc -pgcc-4.6 hosta somehost hostx hosty</p>
<p>To use the program in a build script, add the lines:</p>

<p>DISTCC_HOSTS=`lsdistcc`
<br/>
export DISTCC_HOSTS</p>
<p>before the line that invokes make. Or, in a Makefile, add the line:</p>

<p>export DISTCC_HOSTS = $(shell lsdistcc)</p>
<p>Or use <b><a href="/docs/linux/man/1-pump/">pump</a></b>(1) which automatically invokes lsdistcc if you set DISTCC_POTENTIAL_HOSTS.</p>
 <h2>EXIT STATUS</h2>
<p>The exit status is 0 if any servers were found, and 1 otherwise.</p>
<p>Uses 'for i=1... sprintf(format, i)' to construct names of servers, stops after 7 seconds or at second server that doesn't resolve, prints the names of all such servers listening on distcc's port. Default format is distcc%d.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-distcc/">distcc</a></b>(1), <b><a href="/docs/linux/man/1-distccd/">distccd</a></b>(1), <b><a href="/docs/linux/man/1-pump/">pump</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
<p><i>http://code.google.com/p/distcc/</i></p>
 <h2>AUTHOR</h2>
<p><b>lsdistcc</b> was written by Dan Kegel, Dongmin Zhang, and Manos Renieris.</p>
<p>This manual page was written by Daniel Hartwig for the Debian project.</p>
