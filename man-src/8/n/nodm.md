---
title: "nodm(8)"
name: "nodm"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nodm/"
description: "nodm – X display manager for automatic logins"
---

<p>nodm – X display manager for automatic logins</p> <h2>SYNOPSIS</h2>
<pre><code>nodm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nodm</b> is a minimal display manager that simply logs in as a given user and starts an X session, without asking for username or password.</p>
<p>On a normal computer, using <b>nodm</b> is a big security issue because it would give anyone access to the computer.</p>
<p>However, there are cases where automatic login is needed: for example in an embedded system such as a mobile phone, or in a kiosk setup, or in a control panel for industrial machinery. For those cases, <b>nodm</b> is simple to setup, lightweight, and it should do exactly the right thing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print this help message</dd> 
<dt><b>--version</b></dt> 
<dd>print nodm's version number</dd> 
<dt><b>--verbose</b></dt> 
<dd>verbose outpout or logging</dd> 
<dt><b>--quiet</b></dt> 
<dd>only log warnings and errors</dd> 
<dt><b>--nested</b></dt> 
<dd>run a nested X server, does not require root. The server defaults to &quot;/usr/bin/Xnest :1&quot;, override with NODM_X_OPTIONS</dd> 
<dt><b>--[no-]syslog</b></dt> 
<dd>enable/disable logging to syslog</dd> 
<dt><b>--[no-]stderr</b></dt> 
<dd>enable/disable logging to stderr</dd>
</dl> <h2>AUTHOR</h2>
<p><b>nodm</b> is written and maintained by Enrico Zini &lt;enrico@enricozini.org&gt; and Joachim Breitner &lt;nomeata@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1), <b><a href="/docs/linux/man/1-xdm/">xdm</a></b>(1), <b>gdm</b>(1), <b>kdm</b>(1).</p>
