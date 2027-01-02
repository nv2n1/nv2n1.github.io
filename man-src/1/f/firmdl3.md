---
title: "firmdl3(1)"
name: "firmdl3"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firmdl3/"
description: "firmdl3 – A firmware downloader for the RCX. Version 3.0."
---

<p>firmdl3 – A firmware downloader for the RCX. Version 3.0.</p> <h2>SYNOPSIS</h2>
<pre><code>firmdl3 [options] srecfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>firmdl3</b> kernel download command.</p>
<p><b>firmdl3</b> is a program which is used to download the brickOS kernel (firmware). <b>firmdl3</b> Supports single and quad rate downloading (quad-rate is default).</p>
<p>Quad-rate downloading is a feature that significantly reduces firmware download times. It is implemented on top of a fast serial protocol that has a 2x baud rate with no complements or parity bits. The fast protocol is enabled by a short firmware stub that reconfigures some control registers and tweaks some ROM program state. Once the firmware stub is downloaded and executed, the ROM responds to the fast serial protocol, which the downloader then uses to transfer the actual firmware file. Because the initial firmware stub is small, all but the most trivial programs see a download time improvement when using quad-speed downloading.</p>
<p>The caveat to using quad-speed downloading is its sensitivity to lighting conditions. Getting quad-speed downloading to work right might require some trial and error. In addition to avoiding harsh lighting conditions, it is important to place the RCX around 4-12 inches from the IR tower.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). The options supported by <b>firmdl3</b> are:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show built-in help (summery of options)</dd> 
<dt><b>-f, --fast</b></dt> 
<dd>Use 'fast' (4x) download algorithm (default)</dd> 
<dt><b>-s, --slow</b></dt> 
<dd>Use 'slow' (1x) download algorithm (Use if experiencing download problems)</dd> 
<dt><b>--tty={ttydevice}</b></dt> 
<dd>Specify serial serial tty where IR tower is connected. <p>NOTE: The environment variable RCXTTY may be used in place of -tty</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging. (Mostly displays raw bytes).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>firmdl3</b> will respond to the environment variable RCXTTY. This should be set to the serial device to which the IR tower is connected. Use of RCXTTY is equivalent the using the -tty command-line option.</p> <h2>EXAMPLES</h2>
<p><b>firmdl3</b> is a simple command to use. The following examples show most of the uses.</p>
<p><b>Ex1:</b> download the brickOS kernal to ttyS0.</p>

<pre>   $ firmdl3 -tty=/dev/ttyS0 /usr/lib/brickos/brickOS.srec
   Transferring &quot;Fast Download Image&quot; to RCX...
   100%
   Transferring &quot;/usr/lib/brickos/brickOS.srec&quot; to RCX...
   100%
   $</pre>
<p><b>Ex2:</b> download the brickOS kernal to ttyS1 (set env var 1st).</p>

<pre>   $ export RCXTTY=/dev/ttyS1
   $ firmdl3 /usr/lib/brickos/brickOS.srec
   Transferring &quot;Fast Download Image&quot; to RCX...
   100%
   Transferring &quot;/usr/lib/brickos/brickOS.srec&quot; to RCX...
   100%
   $</pre>
<p><b>Ex3:</b> download the brickOS kernal using slow protocol (assumes RCXTTY is already set).</p>

<pre>   $ firmdl3 --slow /usr/lib/brickos/brickOS.srec
   Transferring &quot;/usr/lib/brickos/brickOS.srec&quot; to RCX...
   100%
   $</pre>
<p>NOTE: the missing indication of the &quot;Fast Download Image&quot; being sent.</p>
<p>We'll leave the experiment of running <b>firmdl3</b> with --debug set as an exercise for you our reader... (You really interested in seeing all the bytes fly by? ;-)</p> <h2>ERROR MESSAGES</h2>
<p>(excerpt from brickOS HOWTO)</p>
<dl> 
<dt><b>delete firmware failed</b></dt> 
<dd>Because of a limitation in the Lego firmware, <b>firmdl3</b> cannot delete LegOS. Instead, before downloading the new firmware, you must first stop the old LegOS program, and then hold down the Prgm button while hitting the On/Off switch. This will delete the old LegOS firmware, allowing a new download. Alternately, if you see no green light on the IR box and get this error message, it may indicate you have a dead battery in the IR tower.</dd> 
<dt><b>/dev/ttyS0: Permission denied, com1: Permission denied, or a similar message.</b></dt> 
<dd>The first part of the error message is the output port that <b>firmdl3</b> is trying to use. This can mean two things. Either you have specified the wrong device or you have specified the correct device but do not have permission to access it. If it is an access problem, speak to your sysadmin. If not, you can use the --tty argument to specify another device. For example, to specify the standard device under linux, try &quot;firmdl3 --tty /dev/ttyS0&quot;. Under cygwin, you probably probably want to use &quot;firmdl3 --tty com1&quot;. If you discover that this is the case, you may wish to recompile <b>firmdl3</b> to make your setting the default.</dd> 
<dt><b>/dev/ttyS0: Input/output error or a similar message.</b></dt> 
<dd>You forgot to plug the tower in, most likely.</dd> 
<dt><b>unlock firmware failed</b></dt> 
<dd>This indicates that there was a slight corruption in the download. Clear brickOS and download it again.</dd> 
<dt><b>no response from RCX</b></dt> 
<dd>This error should be called &quot;you forgot to turn on your RCX, moron.&quot; If I hadn't done it about 10 million times, I'd submit the patch to change the error myself.</dd>
</dl>
<p>If <b>firmdl3</b> gives you repeated problems, you may want to try using the --slow argument, which will make your download much slower but can correct for certain errors caused by ambient light.</p> <h2>SEE ALSO</h2>
<p><b>dll(1)</b></p> <h2>AUTHOR</h2>
<p>Laurent Demailly, Allen Martin, Markus Noga, Gavin Smyth, and Luis Villa all contributed something to some version of <b>firmdl3</b>.</p>
<p><b>firmdl3 was written by:</b> Kekoa Proudfoot <br/> &lt;kekoa@graphics.stanford.edu&gt; - 10/13/99</p>
<p>This manual page was written by Stephen M Moraco &lt;stephen@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
