---
title: "uuxqt(8)"
name: "uuxqt"
section: "8"
letter: "u"
url: "/docs/linux/man/8-uuxqt/"
description: "uuxqt – UUCP execution daemon"
---

<p>uuxqt – UUCP execution daemon</p> <h2>SYNOPSIS</h2>
<pre><code>uuxqt [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>uuxqt</i> daemon executes commands requested by <i>uux</i> (1) from either the local system or from remote systems. It is started automatically by the <i>uucico</i> (8) daemon (unless <i>uucico</i> (8) is given the <b>-q</b> or <b>--nouuxqt</b> option).</p>
<p>There is normally no need to run this command, since it will be invoked by <i>uucico</i> (8). However, it can be used to provide greater control over the processing of the work queue.</p>
<p>Multiple invocations of <i>uuxqt</i> may be run at once, as controlled by the <i>max-uuxqts</i> configuration command.</p> <h2>OPTIONS</h2>
<p>The following options may be given to <i>uuxqt.</i></p>
<dl> 
<dt><b>-c command, --command command</b></dt> 
<dd>Only execute requests for the specified command. For example: <br/> <br/> <pre>uuxqt --command rmail</pre> </dd> 
<dt><b>-s system, --system system</b></dt> 
<dd>Only execute requests originating from the specified system.</dd> 
<dt><b>-x type, --debug type</b></dt> 
<dd>Turn on particular debugging types. The following types are recognized: abnormal, chat, handshake, uucp-proto, proto, port, config, spooldir, execute, incoming, outgoing. Only abnormal, config, spooldir and execute are meaningful for <i>uuxqt.</i> <p>Multiple types may be given, separated by commas, and the <b>--debug</b> option may appear multiple times. A number may also be given, which will turn on that many types from the foregoing list; for example, <b>--debug 2</b> is equivalent to <b>--debug abnormal,chat.</b></p> <p>The debugging output is sent to the debugging file, which may be printed using <i>uulog -D.</i></p> </dd> 
<dt><b>-I file, --config</b></dt> 
<dd>Set configuration file to use. This option may not be available, depending upon how <i>uuxqt</i> was compiled.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Report version information and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-uucp/">uucp</a>(1), <a href="/docs/linux/man/1-uux/">uux</a>(1), <a href="/docs/linux/man/8-uucico/">uucico</a>(8)</p> <h2>AUTHOR</h2>
<p>Ian Lance Taylor (ian@airs.com)</p>
