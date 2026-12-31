---

title: "globus-hostname(1)"
name: "globus-hostname"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-hostname/"
description: "globus-hostname – Print the system host name"
---

<p>globus-hostname – Print the system host name</p> <h2>SYNOPSIS</h2>
<pre><code>globus-hostname [ -help | -h ] [ -version|-versions ]</code></pre><h2>DESCRIPTION</h2>
<p><b>globus-hostname</b> attempts to determine a fully-qualified name for the host it is executing on. It performs the same name checks that the C globus_common library uses, including checking for the GLOBUS_HOSTNAME environment variable, and optionally performing a name server lookup of the local host name.</p>
<p>The full set of options to <b>globus-hostname</b> are</p>
<p><b>-help, -h</b></p>
<p>Show usage information and exit.</p>
<p><b>-version, -versions</b></p>
<p>Show version information and exit.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
