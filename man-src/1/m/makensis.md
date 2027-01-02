---
title: "makensis(1)"
name: "makensis"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makensis/"
description: "makensis – A program to create Windows installers."
---

<p>makensis – A program to create Windows installers.</p> <h2>SYNOPSIS</h2>
<pre><code>makensis [script.nsi] [-CMDHELP item] [-HDRINFO] [-LICENSE] [-VERSION] [-Vx] [-WX] [-Ofile] [-PAUSE] [-NOCONFIG] [-NOCD] [-INPUTCHARSET charset] [-PPO] [-SAFEPPO] [-Ddefine=value] [-Xscriptcmd]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>makensis</b> command.</p>
<p>This manual page was written for the Debian (TM) distribution because the original program does not have a manual page. Instead, it has documentation in the HTML format; see below.</p>
<p><b>makensis</b> is a program that creates installer programs for Windows.</p> <h2>OPTIONS</h2>
<p>Parameters are processed by order (-Ddef ins.nsi != ins.nsi -Ddef) for script file name, you can use - to read from the standard input. For a complete description, see the HTML files.</p>
<p><b>-V</b><b></b><i>x</i></p>
<p>Verbosity where x is 4=all, 3=no script, 2=no info, 1=no warnings, 0=none.</p>
<p><b>-WX</b></p>
<p>Treat warnings as errors</p>
<p><b>-O</b><b></b><i>file</i></p>
<p>Specifies a text file to log compiler output (default is stdout).</p>
<p><b>-PAUSE</b></p>
<p>Pauses after execution.</p>
<p><b>-NOCONFIG</b></p>
<p>Disables inclusion of /etc/nsisconf.nsh.</p>
<p><b>-NOCD</b></p>
<p>Disable changing the current directory to that of the .nsi file.</p>
<p><b>-INPUTCHARSET </b><b></b><i>charset</i></p>
<p>Specifies a specific codepage for files without a BOM. The following choice of charsets is supported: &lt;ACP|OEM|CP#|UTF8|UTF16&lt;LE|BE&gt;&gt;</p>
<p><b>-PPO</b></p>
<p>Run only the preprocessor and print the result to stdout.</p>
<p><b>-SAFEPPO</b></p>
<p>Same as -PPO but instructions like !appendfile or !system are not executed.</p>
<p><b>-D</b><b></b><i>define</i><b>=</b><b></b><i>value</i></p>
<p>Defines the symbol &quot;define&quot; for the script to [value].</p>
<p><b>-X</b><b></b><i>scriptcmd</i></p>
<p>Executes scriptcmd in the script (i.e. &quot;-XOutFile poop.exe&quot;)</p>
<p><b>-CMDHELP </b><b></b><i>item</i></p>
<p>Prints out help for 'item', or lists all commands.</p>
<p><b>-HDRINFO</b></p>
<p>Prints information about what options makensis was compiled with.</p>
<p><b>-LICENSE</b></p>
<p>Prints the makensis software license.</p>
<p><b>-VERSION</b></p>
<p>Prints the makensis version and exits.</p> <h2>FILES</h2>
<p>/etc/nsisconf.nsh</p>
<p>System wide configuration file.</p>
<p>~/.nsisconf.nsh</p>
<p>Per-user configuration file.</p> <h2>SEE ALSO</h2>
<p>NSIS is documented more fully in the HTML files in /usr/share/doc/nsis/Docs.</p> <h2>AUTHORS</h2>
<p><b>Paul Wise</b> &lt;pabs@debian.org&gt;</p>
<p>This manual page was written initially by Paul Wise &lt;pabs@debian.org&gt; for the Debian (TM) system.</p>
<p><b>Thomas Gaugler</b></p>
<p>updated the man page to reflect changes introduced with version 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2016 Paul Wise, Thomas Gaugler</p>
