---
title: "globus-k5(8)"
name: "globus-k5"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-k5/"
description: "globus-k5 – Acquire Kerberos Credentials for use with Grid Services"
---

<p>globus-k5 – Acquire Kerberos Credentials for use with Grid Services</p> <h2>SYNOPSIS</h2>
<pre><code>globus-k5 SERVICE-COMMAND SERVICE-ARGS...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-k5</b> program is an authorization module used by the globus-gatekeeper program to acquire Kerberos 5 Credentials prior to executing a Grid Service. This may be accomplished by running <b>kinit</b> with a password stored in the globuskmap file, using the NCSA <b>krb525</b> command, or the <b>sslk5</b> command to use the X509 user proxy.</p>
<p>The arguments passed to <b>globus-k5</b> will not be used by it, but will be passed onto the job manager. The first parameter must be the path to the Grid Service.</p>
<p>It is expected that the environment will contain the variables GLOBUSID and USER for the Grid and local POSIX user identities. This program is normally run as root, and will call seteuid() prior to executing the Grid Service.</p>
<p>The parameters to use and the mapping for the globus to K5 user are located in the globuskmap file.</p> <h3>Format of the globuskmap file</h3>
<p>The globuskmap file is a line-oriented file which each line containing a command to run to acquire Kerberos 5 credentials for a Grid identity. Each line consists of an optionally-quoted <i>GLOBUSID</i> value followed by a command-line for running a process to acquire a Kerberos credential. For example:</p>
 <pre>&quot;/O=Example/OU=Grid/CN=Joe User&quot; /usr/afsws/bin/klog -principal juser -password mypasswd -cell infn.it</pre> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globus-k5</b>:</p>
<p><b>GLOBUSKMAP</b></p>
<p>Path to the globuskmap file.</p>
<p><b>USER</b></p>
<p>POSIX username that the service will run as.</p>
<p><b>KRB5CCNAME</b></p>
<p>Path to a Kerberos credential cache.</p>
<p><b>GLOBUS_ID</b></p>
<p>Grid identity to generate Kerberos credentials for.</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>globus-k5</b>:</p>
<p><b>/etc/globuskmap</b></p>
<p>Default file mapping Grid identities to Kerberos 5 principals.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-globus-k5/">globus-k5</a></b>(8), <b><a href="/docs/linux/man/8-globus-job-manager/">globus-job-manager</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
