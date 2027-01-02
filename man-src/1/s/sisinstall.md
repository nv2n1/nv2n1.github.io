---
title: "sisinstall(1)"
name: "sisinstall"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sisinstall/"
description: "sisinstall – simple command line program for installing packaged programs or libraries on the Psion."
---

<p>sisinstall – simple command line program for installing packaged programs or libraries on the Psion.</p> <h2>SYNOPSIS</h2>
<pre><code>sisinstall [-h] [-V] [-n] [-v level] [long-options] FILE</code></pre><h2>DESCRIPTION</h2>
<p>sisinstall installs a packaged program or library from a sis file to a Psion machine. It requires the ncpd to be running already to provide access to the Psion machine over the serial port.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><b>-n, --dryryn</b></dt> 
<dd>Just parse the sis file, don't touch the Psion machine.</dd> 
<dt><b>-v, --verbose=</b><i>level</i></dt> 
<dd>Specify the log level. <p>Level 0 is the default, and is pretty quiet.</p> <p>Level 1 provides detailed information on the data that is read.</p> <p>Level 2 is rather verbose, and is mostly meant for debugging.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Ignores dependency records in the sis file.</p>
 <h2>SEE ALSO</h2>
<p>ncpd(8), plpfuse(8), plpprintd(8), plpftp(1)</p>
 <h2>AUTHOR</h2>
<p>Written by Daniel Brahneborg (basic@chello.se). <br/> Psion communication based on plpftp by Fritz Elfert (felfert@to.com).</p>
