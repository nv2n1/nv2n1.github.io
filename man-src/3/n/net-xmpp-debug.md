---
title: "Net::XMPP::Debug(3)"
name: "net-xmpp-debug"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-debug/"
description: "Net::XMPP::Debug – XMPP Debug Module"
---

<p>Net::XMPP::Debug – XMPP Debug Module</p> <h2>SYNOPSIS</h2>
<pre><code>Net::XMPP::Debug is a module that provides a developer easy access to logging debug information.</code></pre><h2>DESCRIPTION</h2>
<p>Debug is a helper module for the Net::XMPP modules. It provides the Net::XMPP modules with an object to control where, how, and what is logged.</p> <h3>Basic Functions</h3>
<pre>    $Debug = Net::XMPP::Debug-&gt;new();
    $Debug-&gt;Init(
           level  =&gt; 2,
           file   =&gt; &quot;stdout&quot;,
           header =&gt;&quot;MyScript&quot;);
    $Debug-&gt;Log0(&quot;Connection established&quot;);
</pre> <h2>METHODS</h2> <h3>Basic Functions</h3>
<dl> 
<dt>new</dt> 
<dd> <pre>    new(hash)
    </pre> <p>creates the Debug object. The hash argument is passed to the Init function. See that function description below for the valid settings.</p> </dd> 
<dt>Init</dt> 
<dd> <pre>    Init(
         level      =&gt; integer,
         file       =&gt; string,
         header     =&gt; string,
         setdefault =&gt; 0|1,
         usedefault =&gt; 0|1,
         time       =&gt; 0|1)
    </pre> <p>initializes the debug object.</p> <p>The <b>level</b> determines the maximum level of debug messages to log:</p>  <pre>  0 - Base level Output (default)
  1 - High level API calls
  2 - Low level API calls
  ...
  N - Whatever you want....
    </pre> <p>The <b>file</b> determines where the debug log goes. You can either specify a path to a file, or &quot;stdout&quot; (the default). &quot;stdout&quot; tells Debug to send all of the debug info sent to this object to go to stdout.</p> <p><b>header</b> is a string that will preappended to the beginning of all log entries. This makes it easier to see what generated the log entry (default is &quot;Debug&quot;).</p> <p><b>setdefault</b> saves the current filehandle and makes it available for other Debug objects to use. To use the default set <b>usedefault</b> to 1.</p> <p>The <b>time</b> parameter specifies whether or not to add a timestamp to the beginning of each logged line.</p> </dd> 
<dt>LogN</dt> 
<dd> <pre>  LogN(array)
    </pre> <p>Logs the elements of the array at the corresponding debug level N. If you pass in a reference to an array or hash then they are printed in a readable way. (ie... Log0, Log2, Log100, etc...)</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>  $Debug = Net::XMPP:Debug-&gt;new(level=&gt;2,
                               header=&gt;&quot;Example&quot;);
  $Debug-&gt;Log0(&quot;test&quot;);
  $Debug-&gt;Log2(&quot;level 2 test&quot;);
  $hash{a} = &quot;atest&quot;;
  $hash{b} = &quot;btest&quot;;
  $Debug-&gt;Log1(&quot;hashtest&quot;, \%hash);
</pre>
<p>You would get the following log:</p>

<pre>    Example: test
    Example: level 2 test
    Example: hashtest { a=&gt;&quot;atest&quot; b=&gt;&quot;btest&quot; }
</pre>
<p>If you had set the level to 1 instead of 2 you would get:</p>

<pre>    Example: test
    Example: hashtest { a=&gt;&quot;atest&quot; b=&gt;&quot;btest&quot; }
</pre> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
