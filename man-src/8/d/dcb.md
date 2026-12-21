---
title: "dcb(8)"
name: "dcb"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb/"
description: "dcb – show / manipulate DCB (Data Center Bridging) settings"
---

<p>dcb – show / manipulate DCB (Data Center Bridging) settings</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] { app | buffer | ets | maxrate | pfc } { COMMAND | help }</p><p>dcb [ -force ] -batch filename</p><p>dcb [ OPTIONS ] help</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>,<b> --netns </b>&lt;NETNS&gt;</dt> 
<dd>Switches <b>dcb</b> to the specified network namespace <i>NETNS</i>.  </dd> 
<dt><b>-V</b>,<b> --Version</b></dt> 
<dd>Print the version of the <b>dcb</b> utility and exit.  </dd> 
<dt><b>-b</b>,<b> --batch </b>&lt;FILENAME&gt;</dt> 
<dd>Read commands from provided file or standard input and invoke them. The first failure will cause termination of dcb.  </dd> 
<dt><b>-f</b>,<b> --force</b></dt> 
<dd>Don't terminate dcb on errors in batch mode. If there were any errors during execution of the commands, the application return code will be non zero.  </dd> 
<dt><b>-i</b>,<b> --iec</b></dt> 
<dd>When showing rates, use ISO/IEC 1024-based prefixes (Ki, Mi, Bi) instead of the 1000-based ones (K, M, B).  </dd> 
<dt><b>-j</b>,<b> --json</b></dt> 
<dd>Generate JSON output.  </dd> 
<dt><b>-N</b>,<b> --Numeric</b></dt> 
<dd>If the subtool in question translates numbers to symbolic names in some way, suppress this translation.  </dd> 
<dt><b>-p</b>,<b> --pretty</b></dt> 
<dd>When combined with -j generate a pretty JSON output.  </dd> 
<dt><b>-s</b>,<b> --statistics</b></dt> 
<dd>If the object in question contains any statistical counters, show them as part of the &quot;show&quot; output.  </dd>
</dl> <h2>OBJECTS</h2>
<dl> 
<dt><b>app</b></dt> 
<dd>- Configuration of application priority table  </dd> 
<dt><b>buffer</b></dt> 
<dd>- Configuration of port buffers  </dd> 
<dt><b>ets</b></dt> 
<dd>- Configuration of ETS (Enhanced Transmission Selection)  </dd> 
<dt><b>maxrate</b></dt> 
<dd>- Configuration of per-TC maximum transmit rate  </dd> 
<dt><b>pfc</b></dt> 
<dd>- Configuration of PFC (Priority-based Flow Control)  </dd>
</dl> <h2>COMMANDS</h2>
<p>A <i>COMMAND</i> specifies the action to perform on the object. The set of possible actions depends on the object type. As a rule, it is possible to <b>show</b> objects and to invoke topical <b>help,</b> which prints a list of available commands and argument syntax conventions.</p>
 <h2>ARRAY PARAMETERS</h2>
<p>Like commands, specification of parameters is in the domain of individual objects (and their commands) as well. However, much of the DCB interface revolves around arrays of fixed size that specify one value per some key, such as per traffic class or per priority. There is therefore a single syntax for adjusting elements of these arrays. It consists of a series of <i>KEY</i><b>:</b><i>VALUE</i> pairs, where the meaning of the individual keys and values depends on the parameter.</p>
<p>The elements are evaluated in order from left to right, and the latter ones override the earlier ones. The elements that are not specified on the command line are queried from the kernel and their current value is retained.</p>
<p>As an example, take a made-up parameter tc-juju, which can be set to charm traffic in a given TC with either good luck or bad luck. <i>KEY</i> can therefore be 0..7 (as is usual for TC numbers in DCB), and <i>VALUE</i> either of <b>none</b>, <b>good</b>, and <b>bad</b>. An example of changing a juju value of TCs 0 and 7, while leaving all other intact, would then be:</p>

<p># dcb foo set dev eth0 tc-juju 0:good 7:bad</p>
<p>A special key, <b>all</b>, is recognized which sets the same value to all array elements. This can be combined with the usual single-element syntax. E.g. in the following, the juju of all keys is set to <b>none</b>, except 0 and 7, which have other values:</p>

<p># dcb foo set dev eth0 tc-juju all:none 0:good 7:bad</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb-app/">dcb-app</a></b>(8), <b>dcb-apptrust</b>(8), <b><a href="/docs/linux/man/8-dcb-buffer/">dcb-buffer</a></b>(8), <b><a href="/docs/linux/man/8-dcb-dcbx/">dcb-dcbx</a></b>(8), <b><a href="/docs/linux/man/8-dcb-ets/">dcb-ets</a></b>(8), <b><a href="/docs/linux/man/8-dcb-maxrate/">dcb-maxrate</a></b>(8), <b><a href="/docs/linux/man/8-dcb-pfc/">dcb-pfc</a></b>(8), <b>dcb-rewr</b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
