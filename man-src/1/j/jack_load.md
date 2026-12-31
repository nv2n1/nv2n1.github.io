---

title: "jack_load(1)"
name: "jack_load"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_load/"
description: "jack_load – JACK toolkit client for loading in-process clients"
---

<p>jack_load – JACK toolkit client for loading in-process clients</p> <h2>SYNOPSIS</h2>
<pre><code>jack_load [ -i initstring ] [ -s servername ] [-w ] client-name so-name [ initstring ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_load</b> is a JACK toolkit client. It loads the specified plugin and creates an in-process client.</p> <h2>ARGUMENTS</h2>
<p>The client-name must be a currently unused client name.</p>
<p>The so-name is the name of file that client code is stored in (typically, <i>clientname.so</i>)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--init</b> init-string</dt> 
<dd>initialization string passed to the in-process client. Note that this can also be specified as the last argument on the command line.</dd> 
<dt><b>-s</b>, <b>--server</b> servername</dt> 
<dd>Name of JACK server to connect to</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for a signal (eg. from Ctrl-c) and then unload the client.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeremy Hall</p>
