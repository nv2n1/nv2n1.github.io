---
title: "gpgme-tool(1)"
name: "gpgme-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgme-tool/"
description: "gpgme-tool – Assuan server exposing GnuPG Made Easy operations"
---

<p>gpgme-tool – Assuan server exposing GnuPG Made Easy operations</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpgme-tool [--server|-s] [--gpgme-binary=FILE] [--lib-version] [--usage] [--version|-V] [--help|-?]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgme-tool</b> is a test interface that can exercise the library functionality of <i>GPGME</i>. It is not currently intended for production use, but it can be a useful way to dynamically understand and experiment with the functionality available from the library.</p>
<p>Running this tool in Server mode (the default mode) results in a text-based, command-driven session. When the tool produces (on its standard output) a line beginning with <b>OK</b> or <b>ERR</b>, you can provide it with a command on its standard input. Try the command <b>HELP</b> to see a list of available commands. Commands are case-insensitive.</p>
<p>Status lines begin with an <b>S</b>, and data lines begin with a <b>D</b>.</p>
 <h2>OPTIONS</h2>
<p><b>gpgme-tool</b> accepts the following options on the command line:</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>,<b>--server</b></dt> 
<dd>Server mode (default)</dd> 
<dt><b>--gpg-binary</b>=FILE</dt> 
<dd>Use FILE for the GPG backend</dd> 
<dt><b>--lib-version</b></dt> 
<dd>Show library version and terminate</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Print the currently installed version of <i>GPGME</i> to standard output.</dd> 
<dt><b>-?</b>,<b>--help</b></dt> 
<dd>Print a list of command-line options.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a synopsis of <b>gpgme-tool</b>'s command line.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Below is an example interaction from a POSIX shell, with user-typed lines in <i>italics</i>, and data returned by <b>gpgme-tool</b> in <b>bold</b>:</p>

<pre>user@host:~$ <i>gpgme-tool</i>
<b>OK GPGME-Tool 1.7.0 ready</b>
<i>strerror 20</i>
<b>D Unknown compression algorithm &lt;Unspecified source&gt;</b>
<b>OK</b>
<i>version</i>
<b>D 1.7.0</b>
<b>OK</b>
<i>armor</i>
<b>S ARMOR false</b>
<b>OK</b>
<i>armor true</i>
<b>OK</b>
<i>armor</i>
<b>S ARMOR true</b>
<b>OK</b>
<i>bye</i>
<b>OK closing connection</b>
user@host:~$
</pre> <h2>AUTHORS</h2>
<p>The <i>GPGME</i> library is written by many contributors, including Werner Koch, Marcus Brinkmann, Andre Heinecke, Justus Winter, and Karl-Heinz Zimmer.</p>
<p>This manual page page was written by Daniel Kahn Gillmor for the Debian distribution (but may be used by others).</p>
 <h2>BUGS</h2>
<p>Please report bugs to &lt;https://bugs.gnupg.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p><b>gpgme-tool</b> is Copyright © 2015-2016 g10 Code GmbH License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>gpgme-config</b>(1), <b>/usr/include/gpgme.h</b>, <b>info gpgme</b></p>
