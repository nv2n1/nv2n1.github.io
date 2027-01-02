---
title: "plpftp(1)"
name: "plpftp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plpftp/"
description: "plpftp – FTP-like program for manipulating files on the Psion."
---

<p>plpftp – FTP-like program for manipulating files on the Psion.</p> <h2>SYNOPSIS</h2>
<pre><code>plpftp [-h] [-V] [-p [host:]port] [long-options] [ FTP-command [parameters]]</code></pre><h2>DESCRIPTION</h2>
<p>plpftp provides an FTP style interface for the psion. It requires the ncpd to be running already to provide access to the serial port.</p>
<p>plpftp has online help. To see the available commands start the program and enter &quot;help&quot;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><b>-p, --port=[</b><i>host</i><b>:]</b><i>port</i></dt> 
<dd>Specify the host and port to connect to (e.g. The port where ncpd is listening on) - by default the host is 127.0.0.1 and the port is looked up in /etc/services. If it is not found there, a builtin value of 7501 is used.</dd> 
<dt><i>FTP-command parameters</i></dt> 
<dd>Allows you to specify an plpftp command on the command line. If specified, plpftp enters non interactive mode and terminates after executing the command.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ncpd(8), plpfuse(8), plpprintd(8), sisinstall(1)</p>
 <h2>AUTHOR</h2>
<p>Fritz Elfert <br/> Heavily based on p3nfsd by Rudolf Koenig (rfkoenig@immd4.informatik.uni-erlangen.de) and plp_1_7 by Philip Proudman (phil@proudman51.freeserve.co.uk) <br/> Man page by John Lines (john+plpman@paladin.demon.co.uk)</p>
