---
title: "basexserver(1)"
name: "basexserver"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basexserver/"
description: "basexserver – XML database system and XPath/XQuery processor (server mode)"
---

<p><b>basexserver </b>- XML database system and XPath/XQuery processor (server mode) <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>basexserver [-cCdnpSz] [stop]</code></pre><h2>DESCRIPTION</h2>
<p><b>basexserver</b> starts the server mode of the native XML database system <b>basex</b>(1) on default port 1984.</p> <h2>OPTIONS</h2>
<p>A short description of option can be obtained from</p>

<pre>    $ basexserver -h
</pre><p>or by browsing https://docs.basex.org/main/Command-Line_Options#server</p><h2>USER MANAGEMENT</h2>
<p>On first startup a user 'admin' with default password 'admin' exists (make sure to change this)!</p>
<p>Admin permissions are needed to execute one of the following processes.</p>
<dl> 
<dt>•</dt> 
<dd>Creating user 'test' with password 'test':</dd>
</dl>

<pre>   &gt; CREATE USER test test
</pre><p>As global permissions valid options are 'none', 'read', 'write', 'create' and 'admin'.</p><dl> 
<dt>•</dt> 
<dd>Revoking all global permissions from user 'test':</dd>
</dl>

<pre>   &gt; GRANT none TO test
</pre><p>Valid local permissions are 'none', 'read' and 'write'.</p><dl> 
<dt>•</dt> 
<dd>Granting write permission on database 'factbook' to user 'test':</dd>
</dl>

<pre>    &gt; GRANT write ON factbook TO test
</pre><p>Note: Local permissions overwrite global permissions. As a consequence, the 'test' user will only be allowed to access (i.e., read and write) the 'factbook' database. If no local permissions are set, the global rights are inherited.</p><dl> 
<dt>•</dt> 
<dd>Showing global permissions:</dd>
</dl>

<pre>    &gt; SHOW USERS
</pre>
<dl> 
<dt>•</dt> 
<dd>Showing local permissions on database 'factbook':</dd>
</dl>

<pre>   &gt; SHOW USERS ON factbook
</pre>
<dl> 
<dt>•</dt> 
<dd>Dropping of user 'test':</dd>
</dl>

<pre>   &gt; DROP USER test
</pre><p>Further details on user management are to be found in the BaseX Documentation Wiki (https://docs.basex.org/main/User_Management).</p><h2>DATABASE COMMANDS</h2>
<p>A list of supported Database commands can be obtained from</p>

<pre>    $ basexserver -ic help
</pre><p>or by browsing https://docs.basex.org/main/Commands</p><h2>SEE ALSO</h2>
<p><b>basexclient</b>(1), <b>basex</b>(1), <b>basexgui</b>(1)</p>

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
