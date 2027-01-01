---
title: "omninames(8)"
name: "omninames"
section: "8"
letter: "o"
url: "/docs/linux/man/8-omninames/"
description: "omniNames – OmniORB Interoperable Naming Service"
---

<p>omniNames – OmniORB Interoperable Naming Service</p> <h2>SYNOPSIS</h2>
<pre><code>omniNames [options] [omniORB-options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>omniNames</b> command.</p>
<p><b>omniNames</b> is omniORBs Interoperable Naming Service for CORBA, an implementation of the OMG's COS Naming Service Specification. To make it easy to use <b>omniNames</b> with <i>corbaname</i> URIs, it starts with the default port of 2809 and an object key of <i>NameService</i> for the root naming context.</p>
<p>When started for the first time <b>omniNames</b> needs to be told which port it should listen on. This is specified with the <i>-start</i> option. Subsequentley <b>omniNames</b> will always determine its port from the log file which it writes.</p>
<p>When omniNames starts up successfully it writes the stringified object reference for its root context on standard error.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the HTML pages included in the omniorb-doc package.</p>
<dl> 
<dt><b>-start [</b><i>port</i><b>]</b></dt> 
<dd>This needs to be used the first time omniNames is run. With no <i>port</i> argument the standard default of 2809 is used.</dd> 
<dt><b>-logdir</b><i> directory_name</i></dt> 
<dd>This specifies the directory where the log/data files are kept. By default <i>/var/lib/omniorb-nameserver/</i> is used.</dd> 
<dt><b>-errlog</b><i> file_name</i></dt> 
<dd>Where to redirect standard error output.</dd> 
<dt><b>-ignoreport</b></dt> 
<dd>Ignore the port specification.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>OMNINAMES_LOGDIR</dt> 
<dd>Alternate way to specify the directory where the log/data files are kept.</dd> 
<dt>OMNINAMES_ITBC</dt> 
<dd>Idle time between checkpoints in seconds. It defaults to 15 minutes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-omnimapper/">omniMapper</a></b>(8). <br/> The programs are documented fully by the HTML documentation in the omniorb-doc package.</p> <h2>AUTHOR</h2>
<p>omniNames was written by Duncan Grisby &lt;duncan@grisby.org&gt;</p>
<p>This manual page was written by Floris Bruynooghe &lt;floris.bruynooghe@gmail.com&gt;, for the Debian project (but may be used by others).</p>
