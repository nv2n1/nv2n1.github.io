---

title: "condor_urlfetch(1)"
name: "condor_urlfetch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_urlfetch/"
description: "condor_urlfetch – HTCondor Manual"
---

<p>condor_urlfetch – HTCondor Manual</p>
<p>fetch configuration given a URL</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_urlfetch [-&lt;daemon&gt; ] url local-url-cache-file</code></pre><h2>DESCRIPTION</h2>
<p>Depending on the command line arguments, <i>condor_urlfetch</i> sends the result of a query from the <i>url</i> to both standard output and to a file specified by <i>local-url-cache-file</i>, or it sends the contents of the file specified by <i>local-url-cache-file</i> to standard output.</p>
<p><i>condor_urlfetch</i> is intended to be used as the program to run when defining configuration, such as in the nonfunctional example:</p> 
<pre>LOCAL_CONFIG_FILE = $(LIBEXEC)/condor_urlfetch -$(SUBSYSTEM) \
  http://www.example.com/htcondor-baseconfig  local.config |
</pre>
<p>The pipe character (|) at the end of this definition of the location of a configuration file changes the use of the definition. It causes the command listed on the right hand side of this assignment statement to be invoked, and standard output becomes the configuration. The value of <b>$(SUBSYSTEM)</b> becomes the daemon that caused this configuration to be read. If <b>$(SUBSYSTEM)</b> evaluates to <b>MASTER</b>, then the URL query always occurs, and the result is sent to standard output as well as written to the file specified by argument <i>local-url-cache-file</i>. When <b>$(SUBSYSTEM)</b> evaluates to a daemon other than <b>MASTER</b>, then the URL query only occurs if the file specified by <i>local-url-cache-file</i> does not exist. If the file specified by <i>local-url-cache-file</i> does exist, then the contents of this file is sent to standard output.</p>
<p>Note that if the configuration kept at the URL site changes, and reconfiguration is requested, the <b>-&lt;daemon&gt;</b> argument needs to be <b>-MASTER</b>. This is the only way to guarantee that there will be a query of the changed URL contents, such that they will make their way into the configuration.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-&lt;daemon&gt;</b></dt> 
<dd>The upper case name of the daemon issuing the request for the configuration output. If <b>-MASTER</b>, then the URL query always occurs. If a daemon other than <b>-MASTER</b>, for example <b>STARTD</b> or <b>SCHEDD</b>, then the URL query only occurs if the file defined by <i>local-url-cache-file</i> does not exist.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_urlfetch</i> will exit with a status value of 0 (zero) upon success and non zero otherwise.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
