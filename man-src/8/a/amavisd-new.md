---
title: "amavisd-new(8)"
name: "amavisd-new"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amavisd-new/"
description: "amavisd-new – Interface between MTA and virus scanner/content filters"
---

<p>amavisd-new – Interface between MTA and virus scanner/content filters</p> <h2>SYNOPSIS</h2>
<pre><code>amavisd-new [ -u userid ] [ -g groupid ] [ -c config-file ]... [ start | stop | reload | debug | debug-sa | foreground ]</code></pre><h2>DESCRIPTION</h2>
<p><b>amavisd</b> is a high-performance interface between message transfer agent (MTA) and virus scanners and/or spam scanners.</p>
<p>This is the amavisd-new incarnation of amavisd. It is a performance-enhanced and feature-enriched version of the original amavisd program.</p>
<p>Amavisd-new works as a SMTP proxy. Email is fed to it through SMTP, processed, and fed back to the MTA through a new SMTP connection. There is no buffering to disk by amavis, it will report that the transfer was sucessfull only after the forwarding MTA has accepted the message.</p>
<p>It is possible to use the sendmail milter interface instead of the SMTP proxy method, as well.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c configfile</b></dt> 
<dd>Use the specified configuration file instead of using <a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) to find config files in /usr/share/amavis/conf.d and /etc/amavis/conf.d (this is a Debian extension to Amavisd-new). More than one -c option can be specified and the files will be read in the order given.</dd> 
<dt><b>-u userid</b></dt> 
<dd>Try to switch to that user id.</dd> 
<dt><b>-g groupid</b></dt> 
<dd>Try to switch to that group id.</dd> 
<dt><b>start</b></dt> 
<dd>Starts amavisd-new</dd> 
<dt><b>stop</b></dt> 
<dd>Stops a running amavisd-new</dd> 
<dt><b>reload</b></dt> 
<dd>Reloads configuration from config file (may in fact just restart amavisd-new)</dd> 
<dt><b>debug</b></dt> 
<dd>Runs amavisd-new in debug mode</dd> 
<dt><b>debug-sa</b></dt> 
<dd>Runs amavisd-new in spamassassin debug mode</dd> 
<dt><b>foreground</b></dt> 
<dd>Does not fork to background</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/amavis/amavisd.conf,</b> <b>/var/lib/amavis,</b> <b>/var/run/amavis/amavisd.pid</b></p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/amavisd-new/*</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Henrique de Moraes Holschuh &lt;hmh@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
