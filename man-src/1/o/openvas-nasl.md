---
title: "openvas-nasl(1)"
name: "openvas-nasl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvas-nasl/"
description: "openvas-nasl – NASL Attack Scripting Language"
---

<p>openvas-nasl – NASL Attack Scripting Language</p> <h2>SYNOPSIS</h2>
<pre><code>openvas-nasl &lt;[-Vh] [-T tracefile] [-s] [-t target] [-c config_file] [-d] [-sX] &gt; files...</code></pre><h2>DESCRIPTION</h2>
<p><b>openvas-nasl</b> executes a set of NASL scripts against a given target host. It can also be used to determine if a NASL script has any syntax errors by running it in parse (<b>-p</b>) or lint (<b>-L</b>) mode.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-T tracefile</b></dt> 
<dd>Makes nasl write verbosely what the script does in the file <i>tracefile</i> , ala 'set -x' under sh  </dd> 
<dt><b>-t target</b></dt> 
<dd>Apply the NASL script to <i>target</i> which may be a single host (127.0.0.1), a whole subnet (192.168.1.0/24) or several subnets (192.168.1.0/24, 192.168.243.0/24)  </dd> 
<dt><b>-e iface</b></dt> 
<dd>Specifies the network interface to be used as the source for established connections.  </dd> 
<dt><b>-s</b></dt> 
<dd>Sets the return value of safe_checks() to 1. (See the OpenVAS Scanner documentation to know what the safe checks are) Implies -B.  </dd> 
<dt><b>-D</b></dt> 
<dd>Only run the description part of the script.  </dd> 
<dt><b>-B</b></dt> 
<dd>Runs in description mode before running the script.  </dd> 
<dt><b>-L</b></dt> 
<dd><b>Lint</b> the script (run extended checks).  </dd> 
<dt><b>-X</b></dt> 
<dd>Run the script with disabled signature verification.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show help</dd> 
<dt><b>-V</b></dt> 
<dd>Show the version of NASL.</dd> 
<dt><b>-d</b></dt> 
<dd>Output debug information to stderr.  </dd> 
<dt><b>-r port-range</b></dt> 
<dd>This is the default range of ports that the scanner plugins will probe. The syntax of this option is flexible, it can be a single range (&quot;1-1500&quot;), several ports (&quot;21,23,80&quot;), several ranges of ports (&quot;1-1500,32000-33000&quot;). Note that you can specify UDP and TCP ports by prefixing each range by T or U. For instance, the following range will make openvas scan UDP ports 1 to 1024 and TCP ports 1 to 65535 : &quot;T:1-65535,U:1-1024&quot;.  </dd> 
<dt><b>-k key=value</b></dt> 
<dd>Set KB key to value. Can be used multiple times.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>openvas</b>(8), <b>openvas-nasl-lint</b>(1)</p> <h2>HISTORY</h2>
<p>NASL comes from a private project called 'pkt_forge', which was written in late 1998 by Renaud Deraison and which was an interactive shell to forge and send raw IP packets (this pre-dates Perl's Net::RawIP by a couple of weeks). It was then extended to do a wide range of network-related operations and integrated into the scanner as 'NASL'.</p>
<p>The parser was completely hand-written and a pain to work with. In Mid-2002, Michel Arboi wrote a bison parser for NASL, and he and Renaud Deraison re-wrote NASL from scratch. Although the &quot;new&quot; NASL was nearly working as early as August 2002, Michel's laziness made us wait for early 2003 to have it working completely.</p>
<p>After the original authors decided to stop the Open Source development in 2005, most changes and maintenance works were done by Greenbone Networks.</p>
 <h2>AUTHOR</h2>
<p>Most of the engine is (C) 2003 Michel Arboi, most of the built-in functions are (C) 2003 Renaud Deraison. Most new code since 2005 developed by Greenbone AG.</p>
