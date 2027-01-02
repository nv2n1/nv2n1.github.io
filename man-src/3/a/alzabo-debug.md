---
title: "Alzabo::Debug(3)"
name: "alzabo-debug"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-debug/"
description: "Alzabo::Debug – Creates constants used to turn on debugging"
---

<p>Alzabo::Debug – Creates constants used to turn on debugging</p> <h2>SYNOPSIS</h2>
<pre><code>  export ALZABO_DEBUG='SQL|TRACE'
  ... load and run code using Alzabo ...
  export ALZABO_DEBUG=METHODMAKER
  ... load and run code using Alzabo ...</code></pre><h2>DESCRIPTION</h2>
<p>This module creates constants used by other modules in order to determine what debugging output should be generated.</p>
<p>The interface is currently experimental.</p> <h2>USAGE</h2>
<p>Currently, the only way to turn on debugging is by setting the &quot;ALZABO_DEBUG&quot; environment variable. This variable can contain various flags, each separated by a pipe char (|). Each flag turns on different types of debugging output.</p>
<p>These flags <b>must be set before Alzabo is loaded</b>, as debugging is turned on or off through the use of constants.</p>
<p>The current flags are:</p>
<ul> <li>SQL <p>Generated SQL and its associated bound variables.</p> </li> <li>TRACE <p>A stack trace will be generated any time SQL is generated.</p> </li> <li>METHODMAKER <p>The &quot;Alzabo::MethodMaker&quot; module will generate verbose output describing the methods it is creating.</p> </li> <li>REVERSE_ENGINEER <p>The modules involved in reverse-engineering will generate output describing what it finds during reverse-engineering.</p> </li> <li>ALL <p>Turn on all flags.</p> </li>
</ul>
<p>For now, all debugging output is sent to &quot;STDERR&quot;.</p>
