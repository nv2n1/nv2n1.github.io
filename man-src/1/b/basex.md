---
title: "basex(1)"
name: "basex"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basex/"
description: "basex – XML database system and XPath/XQuery processor (command line mode)"
---

<p><b>basex </b>- XML database system and XPath/XQuery processor (command line mode) <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>basex [-bcCdiIoOqQrRstuvVwWxz] [input]</code></pre><h2>DESCRIPTION</h2>
<p><b>basex</b> is a fast and powerful, yet light-weight and platform independent XML database system and XPath/XQuery processor.</p> <h2>OPTIONS</h2>
<p>A short description of option can be obtained from</p>

<pre>    $ basex -h
</pre><p>or by browsing https://docs.basex.org/main/Command-Line_Options#standalone</p><h2>DATABASE COMMANDS</h2>
<p>A list of supported Database commands can be obtained from</p>

<pre>    $ basex -c help
</pre><p>or by browsing https://docs.basex.org/main/Commands</p><h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>XQuery evaluation (no database, no interaction, script mode):</dd>
</dl>

<pre>   $ basex 19+23
   42
   $ basex -q &quot;&lt;answer&gt;{ 23+19 }&lt;/answer&gt;&quot;
   &lt;answer&gt;42&lt;/answer&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>Import an XML file into database, output its content (query its root) and be verbose:</dd>
</dl>

<pre>    $ basex -V -c &quot;CREATE DB input /usr/share/doc/basex/examples/input.xml&quot; -c &quot;XQUERY /&quot;
    Database 'input' created in 136.84 ms.
    &lt;html&gt;
      &lt;!-- Header --&gt;
      &lt;head id=&quot;0&quot;&gt;
        &lt;title&gt;XML&lt;/title&gt;
      &lt;/head&gt;
      &lt;!-- Body --&gt;
      &lt;body id=&quot;1&quot; bgcolor=&quot;#FFFFFF&quot; text=&quot;#000000&quot; link=&quot;#0000CC&quot;&gt;
        &lt;h1&gt;Databases &amp;amp; XML&lt;/h1&gt;
        &lt;div align=&quot;right&quot;&gt;
          &lt;b&gt;Assignments&lt;/b&gt;
          &lt;ul&gt;
            &lt;li&gt;Exercise 1&lt;/li&gt;
            &lt;li&gt;Exercise 2&lt;/li&gt;
          &lt;/ul&gt;
        &lt;/div&gt;
      &lt;/body&gt;
      &lt;?pi bogus?&gt;
    &lt;/html&gt;
    Query:
    /
    Optimizing:
    - evaluate context value: . -&gt; db:get-pre(&quot;input&quot;, 0)
    - evaluate util:root(nodes): util:root(db:get-pre(&quot;input&quot;, 0)) -&gt; db:get-pre(&quot;input&quot;, 0)
    Optimized Query:
    db:get-pre(&quot;input&quot;, 0)
    Parsing: 1.94 ms
    Compiling: 0.39 ms
    Optimizing: 0.94 ms
    Evaluating: 0.01 ms
    Printing: 1.30 ms
    Total Time: 4.58 ms
    Hit(s): 1 Item
    Updated: 0 Items
    Printed: 358 b
    Read Locking: input
    Write Locking: (none)
    Query executed in 4.58 ms.
</pre>
<dl> 
<dt>•</dt> 
<dd>XPath evaluation (with existing database):</dd>
</dl>

<pre>    $ basex -c &quot;OPEN input; XQUERY //li[1]&quot;
    &lt;li&gt;Exercise 1&lt;/li&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>Retrieve XML from the web and perform XPath query:</dd>
</dl>

<pre>    $ basex -q &quot;doc('https://raw.githubusercontent.com/BaseXdb/basex/12.4/basex-core/src/test/resources/input.xml')//li&quot;
    &lt;li&gt;Exercise 1&lt;/li&gt;
    &lt;li&gt;Exercise 2&lt;/li&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>W3C XQuery Full-Text (make use of full-text index and perform fuzzy query with a typing error):</dd>
</dl>

<pre>    $ basex
    BaseX 12.4 [Standalone]
    Try &quot;help&quot; to get more information.
    &gt; SET FTINDEX on 
    Full-Text Index: ON
    &gt; CREATE DB input /usr/share/doc/basex/examples/input.xml
    Database 'input' created in 94.42 ms.
    &gt; XQUERY //b[text() contains text 'Asisgnment' using fuzzy] 
    &lt;b&gt;Assignments&lt;/b&gt;
    Query executed in 8.37 ms.
</pre>
<dl> 
<dt>•</dt> 
<dd>Update the database and show result:</dd>
</dl>

<pre>    &gt; XQUERY delete node //ul
    Query executed in 2.79 ms.
    &gt; XQUERY replace value of node //b with 'Debian rules'
    Query executed in 2.94 ms.
    &gt; XQUERY //div
    &lt;div align=&quot;right&quot;&gt;
      &lt;b&gt;Debian rules&lt;/b&gt;
    &lt;/div&gt;
    Query executed in 1.01 ms.
</pre>
<dl> 
<dt>•</dt> 
<dd>Open an <i>input</i> xml file, execute a query and write result into file:</dd>
</dl>

<pre>    $ basex -i /usr/share/doc/basex/examples/input.xml -o out.xml -q //div
    $ cat out.xml
    &lt;div align=&quot;right&quot;&gt;
      &lt;b&gt;Assignments&lt;/b&gt;
      &lt;ul&gt;
        &lt;li&gt;Exercise 1&lt;/li&gt;
        &lt;li&gt;Exercise 2&lt;/li&gt;
      &lt;/ul&gt;
    &lt;/div&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>Query an already existing database called '<i>input</i>'. If a file named '<i>input</i>' exists in current working directory it takes precedence:</dd>
</dl>

<pre>    $ basex -i input -q //div
    &lt;div align=&quot;right&quot;&gt;
      &lt;b&gt;Assignments&lt;/b&gt;
      &lt;ul&gt;
        &lt;li&gt;Exercise 1&lt;/li&gt;
        &lt;li&gt;Exercise 2&lt;/li&gt;
      &lt;/ul&gt;
    &lt;/div&gt; 
</pre>
<dl> 
<dt>•</dt> 
<dd>Let <b>basex</b> process query <i>input</i> from standard in:</dd>
</dl>

<pre>   $ echo '19+23' | basex -q-
   42
</pre>
<dl> 
<dt>•</dt> 
<dd>Execute commands from script file:</dd>
</dl>

<pre>   $ cat commands.txt
   create db debian &lt;debian_db/&gt;
   xquery /
   list
   $ basex -C commands.txt | grep debian
   &lt;debian_db/&gt;
   debian              1          4639       debian.xml
</pre>
<dl> 
<dt>•</dt> 
<dd>Parse non well-formed HTML (needs libtagsoup-java installed):</dd>
</dl>

<pre>   $ cat bad.html         
   &lt;html&gt;
     &lt;ul&gt;
       &lt;li&gt;A
       &lt;li&gt;B
     &lt;/ul&gt;
   &lt;/html&gt;
   $ basex -c &quot;SET PARSER html&quot; -c &quot;CREATE DB htmldb bad.html&quot;
   $ basex -q &quot;doc('htmldb')&quot;
   &lt;html&gt;
     &lt;body&gt;
       &lt;ul&gt;
         &lt;li&gt;A&lt;/li&gt;
         &lt;li&gt;B&lt;/li&gt;
       &lt;/ul&gt;
     &lt;/body&gt;
   &lt;/html&gt;
   Alternative (parse directly in a query, passing parser options):
   $ basex -q 'fetch:doc(&quot;bad.html&quot;, map { &quot;parser&quot;: &quot;html&quot; })'
   &lt;html&gt;
     &lt;body&gt;
       &lt;ul&gt;
         &lt;li&gt;A&lt;/li&gt;
         &lt;li&gt;B&lt;/li&gt;
       &lt;/ul&gt;
     &lt;/body&gt;
   &lt;/html&gt;
   For further documentation on how to configure the HTML Parser refer to 
   https://docs.basex.org/main/Parsers#html_parser
</pre> <h2>SEE ALSO</h2>
<p><b>basexgui</b>(1), <b>basexserver</b>(1), <b>basexclient</b>(1)</p>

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
