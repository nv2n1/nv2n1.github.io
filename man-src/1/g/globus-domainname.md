---

title: "globus-domainname(1)"
name: "globus-domainname"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-domainname/"
description: "globus-domainname – Print the local system's DNS domain name"
---

<p>globus-domainname – Print the local system's DNS domain name</p> <h2>SYNOPSIS</h2>
<pre><code>globus-domainname [ -h | -help ] [ -version -versions ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-domainname</b> program prints the domain name of the host it is running on. It uses the same algorithm as the <b>globus-hostname</b> command. Setting the GLOBUS_HOSTNAME environment variable will override values returned from gethostname() and gethostbyname().</p>
<p>The full set of options to <b>globus-dommainname</b> are</p>
<p><b>-help</b></p>
<p>Show usage information and exit.</p>
<p><b>-version</b></p>
<p>Show version information and exit.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
