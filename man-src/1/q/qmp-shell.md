---
title: "qmp-shell(1)"
name: "qmp-shell"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmp-shell/"
description: "qmp-shell – An interactive QEMU shell powered by QMP"
---

<p>qmp-shell – An interactive QEMU shell powered by QMP</p> <h2>SYNOPSIS</h2>
<pre><code>qmp-shell [-h] [-H] [-v] [-p] [-l LOGFILE] [-N] qmp_server</code></pre><h2>DESCRIPTION</h2>
<p>qmp-shell offers a simple shell with a convenient shorthand syntax as an alternative to typing JSON by hand. This syntax is not standardized and is not meant to be used as a scriptable interface. This shorthand <i>may</i> change incompatibly in the future, and it is strongly encouraged to use the QMP library to provide API-stable scripting when needed.</p> <dl> 
<dt><b>positional arguments:</b></dt> 
<dd>qmp_server &lt; UNIX socket path | TCP address:port &gt;</dd> 
<dt><b>optional arguments:</b></dt> 

</dl> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-H<b>,</b><b> --hmp</b></b></dt> 
<dd>Use HMP interface</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Verbose (echo commands sent and received)</dd> 
<dt><b>-p<b>,</b><b> --pretty</b></b></dt> 
<dd>Pretty-print JSON</dd> 
<dt><b>-l</b><i> LOGFILE,<b></b></i><b><b> --logfile</b></b><i><b> LOGFILE</b></i></dt> 
<dd>Save log of all QMP messages to PATH</dd> 
<dt><b>-N<b>,</b><b> --skip-negotiation</b></b></dt> 
<dd>Skip negotiate (for qemu-ga)</dd>
</dl>
<h3>Usage</h3>
<p>First, start QEMU with:</p> 
<pre>&gt; qemu [...] -qmp unix:./qmp-sock,server=on[,wait=off]
</pre>
<p>Then run the shell, passing the address of the socket:</p> 
<pre>&gt; qmp-shell ./qmp-sock
</pre>
<h3>Syntax</h3>
<p>Commands have the following format:</p> 
<pre>&lt; command-name &gt; [ arg-name1=arg1 ] ... [ arg-nameN=argN ]
</pre>
<p>For example, to add a network device:</p> 
<pre>(QEMU) device_add driver=e1000 id=net1
{'return': {}}
(QEMU)
</pre>
<p>key=value pairs support either Python or JSON object literal notations, <b>without spaces</b>. Dictionaries/objects <b>{}</b> are supported, as are arrays <b>[]</b>:</p> 
<pre>example-command arg-name1={'key':'value','obj'={'prop':&quot;value&quot;}}
</pre>
<p>Either JSON or Python formatting for compound values works, including both styles of string literal quotes (either single or double quotes). Both paradigms of literal values are accepted, including <b>null/true/false</b> for JSON and <b>None/True/False</b> for Python.</p> <h3>Transactions</h3>
<p>Transactions have the following multi-line format:</p> 
<pre>transaction(
action-name1 [ arg-name1=arg1 ] ... [arg-nameN=argN ]
...
action-nameN [ arg-name1=arg1 ] ... [arg-nameN=argN ]
)
</pre>
<p>One line transactions are also supported:</p> 
<pre>transaction( action-name1 ... )
</pre>
<p>For example:</p> 
<pre>(QEMU) transaction(
TRANS&gt; block-dirty-bitmap-add node=drive0 name=bitmap1
TRANS&gt; block-dirty-bitmap-clear node=drive0 name=bitmap0
TRANS&gt; )
{&quot;return&quot;: {}}
(QEMU)
</pre>
<h3>Commands</h3>
<p>Autocomplete of command names using &lt;tab&gt; is supported. Pressing &lt;tab&gt; at a blank CLI prompt will show you a list of all available commands that the connected QEMU instance supports.</p>
<p>For documentation on QMP commands and their arguments, please see <b>qmp ref</b>.</p> <h3>Events</h3>
<p>qmp-shell will display events received from the server, but this version does not do so asynchronously. To check for new events from the server, press &lt;enter&gt; on a blank line:</p> 
<pre>(QEMU) ⏎
{'timestamp': {'seconds': 1660071944, 'microseconds': 184667},
 'event': 'STOP'}
</pre>
<h3>Display options</h3>
<p>Use the -v and -p options to activate the verbose and pretty-print options, which will echo back the properly formatted JSON-compliant QMP that is being sent to QEMU. This is useful for debugging to see the wire-level QMP data being exchanged, and generating output for use in writing documentation for QEMU.</p> <h2>Author</h2>
<p>The QEMU Project authors</p> <h2>Copyright</h2>
<p>2009-2022, QEMU Project</p>
