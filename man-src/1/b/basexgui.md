---
title: "basexgui(1)"
name: "basexgui"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basexgui/"
description: "basexgui – XML database system and XPath/XQuery processor (graphical mode)"
---

<p><b>basexgui </b>- XML database system and XPath/XQuery processor (graphical mode) <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>basexgui [-d] [file]</code></pre><h2>OPTIONS</h2>
<p>A short description of option can be obtained from</p>

<pre>    $ basexgui -h
</pre><p>or by browsing https://docs.basex.org/main/Command-Line_Options#gui</p><h2>DESCRIPTION</h2>
<p><b>basexgui</b> starts a standalone locally running instance of the BaseX database system.</p>
<p>In addition to the main database functionality of <b>basex</b>(1), the graphical mode offers innovative graphical frontends to visualize XML data. An advanced embedded XQuery Editor is coupled to the visualizations, providing instant result feedback.</p>
<p>XML and XQuery files can be passed on as parameters. If an XML <i>file</i> is passed, a database instance is created from this <i>file</i>. If an XQuery <i>file</i> is passed on, it is opened in the XQuery editor.</p> <h2>SEE ALSO</h2>
<p><b>basex</b>(1), <b>basexserver</b>(1), <b>basexclient</b>(1)</p>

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
