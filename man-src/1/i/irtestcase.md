---

title: "irtestcase(1)"
name: "irtestcase"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irtestcase/"
description: "irtestcase – Create or check decoding testcases."
---

<p><b>irtestcas</b>e - Create or check decoding testcases.</p> <h2>SYNOPSIS</h2>
<p>irtestcase [-l lircrc-file -p prog] &lt;socket&gt;</p><p>irtestcase [-l lircrc-file -p prog] -t testdata &lt;socket&gt;</p><p>irtestcase [-v|-h]</p><h2>DESCRIPTION</h2>
<p><b>irtestcase</b> is a tool which can record keypresses from a remote together with the decoded values. Given output from another session, it can also verify that the decoding still works as expected.</p>
<p>In the first form irtestcase will wait for input and create log files for it. Doing so, it also echoes received buttons on stdout. There is no way to stop the program in a clean way, just use ctrl-C when completed.</p>
<p>In the second form it will feed the data from the testdata file to lircd and log the the decoded data as usually. Thus, this makes it possible to test the output from the remote which generated the testdata. In this form lircd must be running with the &quot;file&quot; driver.</p>
<p>The optional socket is the lircd output socket (lircd must be running). It defaults to LIRC_SOCKET_PATH in environment, falling back to a hardcoded default value (/var/run/lirc/lircd).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --lircrc</b> <i>&lt;lircrc config file&gt;</i></dt> 
<dd>Log also applications strings (as <a href="/docs/linux/man/1-ircat/">ircat</a>(1)) using lircrc type config file.  </dd> 
<dt><b>-p, --prog</b> <i>&lt;program id&gt;</i></dt> 
<dd>When using -l/--lircrc, the program name matching the PROG = entries in lircrc  </dd> 
<dt><b>-t, --testdata</b></dt> 
<dd>Use data i file instead of &quot;live&quot; input from the remote. This can be the durations.log file from a previous run, see FILES. It can also be logged output from <a href="/docs/linux/man/1-mode2/">mode2</a>(1).  </dd> 
<dt><b>-v , --version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>-h , --help</b></dt> 
<dd>Print help message.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>irtestcase respects LIRC_SOCKET_PATH which if defined holds the path to the lircd output socket to listen to.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/tmp/irtestcase</b></dt> 
<dd>irtestcase creates files in /tmp/irtestcase (hardcoded, sorry). After a successful run here is:</dd>
</dl> <dl> 
<dt><b>durations.log</b></dt> 
<dd>Printable space/pulse durations in the same format as <a href="/docs/linux/man/1-mode2/">mode2</a>(1). This file is usable as -t/--testdata input.</dd> 
<dt><b>codes.log</b></dt> 
<dd>The decoded buttons, in same format as irw(1).</dd> 
<dt><b>app_strings.log</b></dt> 
<dd>The application strings, as presented by <a href="/docs/linux/man/1-ircat/">ircat</a>(1).</dd>
</dl> <dl> 
<dt><b>~/.cache/irtestcase.log</b></dt> 
<dd>Debug log. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/irtestcase.log. The amount of logging respects the LIRC_LOGLEVEL environment variable, defaulting to the debug value in the [lircd] section of lirc_options.conf.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
