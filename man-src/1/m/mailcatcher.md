---
title: "mailcatcher(1)"
name: "mailcatcher"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mailcatcher/"
description: "mailcatcher – catches mail and serves it through a dream"
---

<p>mailcatcher – catches mail and serves it through a dream</p> <h2>SYNOPSIS</h2>
<pre><code>mailcatcher [options]</code></pre><h2>DESCRIPTION</h2>
<p>MailCatcher runs a super simple SMTP server which catches any message sent to it to display in a web interface. Run mailcatcher, set your favourite app to deliver to smtp://127.0.0.1:1025 instead of your default SMTP server, then check out <a href="http://127.0.0.1:1080">http://127.0.0.1:1080</a> to see the mail that's arrived so far.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--browse</b></dt> 
<dd>Open web browser</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Run in the foreground</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help information</dd> 
<dt><b>--http-ip</b> IP</dt> 
<dd>Set the ip address of the http server</dd> 
<dt><b>--http-path</b> PATH</dt> 
<dd>Add a prefix to all HTTP paths</dd> 
<dt><b>--http-port</b> PORT</dt> 
<dd>Set the port address of the http server</dd> 
<dt><b>--ip</b> IP</dt> 
<dd>Set the ip address of both servers</dd> 
<dt><b>--messages-limit</b> COUNT</dt> 
<dd>Only keep up to COUNT most recent messages</dd> 
<dt><b>--no-quit</b></dt> 
<dd>Don't allow quitting the process</dd> 
<dt><b>--smtp-ip</b> IP</dt> 
<dd>Set the ip address of the smtp server</dd> 
<dt><b>--smtp-port</b> PORT</dt> 
<dd>Set the port of the smtp server</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more verbose</dd> 
<dt><b>--version</b></dt> 
<dd>Display the current version</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/default/mailcatcher</i></dt> 
<dd>mailcatcher service configuration file for Debian</dd>
</dl> <h2>NOTES</h2>
<p>On <b>Debian</b> systems, when mailcatcher is run as a service via init/systemd most of these options can be configured in the <i>/etc/default/mailcatcher</i> configuration file.</p> <h2>SEE ALSO</h2>
<p><b>catchmail</b>(1)</p>
