---
title: "dll(1)"
name: "dll"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dll/"
description: "dll – A user-program downloader for the RCX."
---

<p>dll – A user-program downloader for the RCX.</p> <h2>SYNOPSIS</h2>
<pre><code>dll [options] command | {file}.lx</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>dll</b> user-program download command.</p>
<p><b>dll</b> is a program which is used to download user programs written for brickOS to the RCX.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). The options supported by <b>dll</b> are:</p>
<dl> 
<dt><b>(run with no parms)</b></dt> 
<dd>Show built-in help (summary of options)</dd> 
<dt><b>-e, --execute</b></dt> 
<dd>Execute program after download.</dd> 
<dt><b>-i{0|1}, --irmode={0|1}</b></dt> 
<dd>Set IR mode (on RCX) to near(0) or far(1)</dd> 
<dt><b>-p{1-8}, --program={1-8}</b></dt> 
<dd>Download program to program-slot-number {1-8} <p>NOTE: LegOS supports 8 program slots where the Mindstorms original firmware only supports 5.</p> </dd> 
<dt><b>-r{hostaddress}, --rcxaddr={hostaddress}</b></dt> 
<dd>Send to RCX LNP at host address {0-15}. Default is 0. See also --node={hostaddress}</dd> 
<dt><b>-s{srcport}, --srcport={srcport}</b></dt> 
<dd>Send to RCX LNP source port {0-15}</dd> 
<dt><b>-t{ttydevice} --tty={ttydevice}</b></dt> 
<dd>Specify serial tty device where IR tower is connected. <p>NOTE: The environment variable RCXTTY may be used in place of -tty</p> </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>-d{1-8}, --delete={1-8}</b></dt> 
<dd>Delete program from program-slot-number {1-8}</dd> 
<dt><b>-n{hostaddress}, --node={hostaddress}</b></dt> 
<dd>Set RCX LNP host address to {0-15}</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>dll</b> will respond to the environment variable RCXTTY. This should be set to the serial device to which the IR tower is connected. Use of RCXTTY is equivalent the using the -tty command-line option.</p> <h2>EXAMPLES</h2>
<p><b>dll</b> is a simple command to use. The following examples show most of the uses.</p>
<p><b>Ex1:</b> download demo/robots.lx to the RCX as program 0.</p>

<pre>   $ dll -tty=/dev/ttyS0 demo/robots.lx
   $</pre>
<p>NOTE: there is no response from dll(1) on a successful download. You can, however watch the RCX display during the download and see activity.</p>
<p><b>Ex2:</b> download the demo/linetrack.lx into program-slot 7. (note we are first setting RCXTTY so we don't have to keep specifying the tty device each download).</p>

<pre>   $ export RCXTTY=/dev/ttyS1
   $ dll -p7 demo/linetrack.lx
   $</pre>
<p><b>Ex3:</b> download demo/rover.lx but we are leaving the RCX powered off (assume RCXTTY is already set).</p>

<pre>   $ dll -p2 demo/rover.lx
   error deleting program
   $</pre>
<p>NOTE: <b>dll</b> first deletes the existing program from the specified program slot and then downloads the new one. This error indicates that the first thing <b>dll</b> tried to do did not succeed.</p>
<p>We'll leave the experiment of running <b>dll</b> with --verbose set as an exercise for you our reader... (This is actually a combination of progress information and debug output.)</p> <h2>ERROR MESSAGES</h2>
<p>Unfortunately, there is basically only one dll error message, and it applies to most possible errors, including a disconnected IR tower, an RCX that is turned off, an RCX that doesn't have brickOS, and an RCX that has brickOS and is already running a program. So, check all those things when dll fails.</p> <h2>SEE ALSO</h2>
<p><b>firmdl3(1)</b></p> <h2>AUTHOR</h2>
<p><b>dll was written by:</b> Markus L. Noga.</p>
<p>Addiitonal Contributor(s): everyone discussing LNP at LUGNET</p>
<p>This manual page was written by Stephen M Moraco &lt;stephen@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
