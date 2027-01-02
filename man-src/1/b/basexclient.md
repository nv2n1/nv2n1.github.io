---
title: "basexclient(1)"
name: "basexclient"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basexclient/"
description: "basexclient – XML database system and XPath/XQuery processor (client mode)"
---

<p><b>basexclient </b>- XML database system and XPath/XQuery processor (client mode) <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>basexclient [-bcCdiInoOpPqQrRsUvVwWxz] [input]</code></pre><h2>OPTIONS</h2>
<p>A short description of option can be obtained from</p>

<pre>    $ basexclient -h
</pre><p>or by browsing https://docs.basex.org/main/Command-Line_Options#client</p><h2>DESCRIPTION</h2>
<p><b>basexclient</b> starts a <b>basex</b>(1) XML database client in order to connect to a running instance of <b>basexserver</b>(1).</p>
<p>Per default <b>basexclient</b> tries to connect to a <b>basexserver</b>(1) running on localhost port 1984.</p>
<p>Connecting to a <b>basexserver</b>(1) requires the knowledge of a username and its corresponding credentials. For user management refer to <b>basexserver</b>(1) or the BaseX Documentation Wiki (https://docs.basex.org/main/User_Management)</p> <h2>STARTUP</h2>
<p>For startup options (host, port and user credentials) refer to https://docs.basex.org/main/Startup</p> <h2>SEE ALSO</h2>
<p><b>basexserver</b>(1), <b>basex</b>(1), <b>basexgui</b>(1)</p>

<pre>   .basexhome                can be created by a user to mark a folder as home directory.
   .basex                    BaseX (standalone and server) properties
   .basexgui                 BaseX additional GUI properties 
   .basexhistory             contains commands that have been typed in most recently.
   ${basexhome}/data         Default database directory
   ${basexhome}/data/.logs   Server logs
   ${basexhome}/repo         Package repository
</pre><p>BaseX Documentation Wiki: https://docs.basex.org</p><h2>HISTORY</h2>
<p>BaseX started as a research project of the Database and Information Systems Group (DBIS) at the University of Konstanz in 2005 and soon turned into a feature-rich open source XML database and XPath/XQuery processor.</p> <h2>LICENSE</h2>
<p>New (3-clause) BSD License</p> <h2>AUTHOR</h2>
<p>BaseX is primarily developed by Christian Grün &lt;cg@basex.org&gt; with the help of various contributors &lt;https://basex.org/about/open-source/&gt;</p>
<p>The man page was written by Alexander Holupirek &lt;alex@holupirek.de&gt; while packaging BaseX for Debian GNU/Linux.</p>
