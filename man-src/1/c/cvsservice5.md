---
title: "cvsservice5(1)"
name: "cvsservice5"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvsservice5/"
description: "cvsservice – a DCOP service for accessing CVS repositories"
---

<p>cvsservice – a DCOP service for accessing CVS repositories</p> <h2>SYNOPSIS</h2>
<pre><code>cvsservice [ generic-options ]</code></pre><h2>DESCRIPTION</h2>
<p>The CVS service is a DCOP service for accessing and working with remote CVS repositories. Applications may link with this library to access the DCOP service directly from C++. Alternatively, scripts may access the service using the standard <b>dcop</b>(1) command-line tool.</p>
<p>DCOP is the Desktop Communication Protocol used throughout KDE.</p>
<p>The CVS DCOP service consists of the following three parts:</p>
<dl> 
<dt><b>CvsService</b></dt> 
<dd>The main interface to the functionality of the <b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1) command line client. There is one method for each CVS command, e.g., add, checkout, commit, etc. The methods assemble the command line arguments, create a CvsJob and return a DCOPRef object for it to the caller. There is one instance of this service for each application instance.</dd> 
<dt><b>Repository</b></dt> 
<dd>This DCOPObject manages the configuration data of the current CVS repository. The data is automatically updated when other service instances change it.</dd> 
<dt><b>CvsJob</b></dt> 
<dd>This class represents a CVS job. You can execute and cancel it, and you can retrieve the output of the cvs client by either connecting to the proper DCOP signals or by using the output() method. There are two types of jobs. First the non-concurrent job which has to run alone, like cvs update or import. Second the jobs which can run concurrently like cvs log or annotate.</dd>
</dl>
<p>The CVS service is provided with Cervisia, which is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<p>For a full summary of options, run <i>cvsservice --help</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cervisia/">cervisia</a></b>(1), <b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1), <b>cvsaskpass</b>(1), <b>dcop</b>(1).</p>
<p>Details of how to use the CVS service from within a shell script, a C++ program or through the JavaScript bindings can be found in <i>/usr/share/doc/libcvsservice0/DESIGN</i>.</p> <h2>AUTHOR</h2>
<p>The CVS service was written by Christian Loose &lt;christian.loose@kdemail.net&gt;. <br/> Cervisia was written by Bernd Gehrmann &lt;bernd@physik.hu-berlin.de&gt;, Christian Loose &lt;christian.loose@kdemail.net&gt;, Andre Woebbeking &lt;woebbeking@web.de&gt;, Carlos Woelz &lt;carloswoelz@imap-mail.com&gt; and others. <br/> This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
