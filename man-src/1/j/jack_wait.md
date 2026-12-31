---

title: "jack_wait(1)"
name: "jack_wait"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_wait/"
description: "jack_wait – JACK toolkit client to check and wait for existence/exit of jackd."
---

<p>jack_wait – JACK toolkit client to check and wait for existence/exit of jackd.</p> <h2>SYNOPSIS</h2>
<pre><code>jack_wait [ -s | --server servername ] [ -t | --timeout timeout_seconds [ -cqwhv ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_wait</b> When invoked with <i>-c</i> it only checks for the existence of a jack server. When invoked with <i>-w</i> the program will wait for a jackd to be available. The <i>-q</i> makes it wait for the jackd to exit.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for jackd to be available.</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>Wait for jackd quit.</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Only check for existence of jackd, and exit.</dd> 
<dt><b>-s</b>, <b>--server</b> <i>servername</i></dt> 
<dd>Connect to the jack server named <i>servername</i></dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>timeout_seconds</i></dt> 
<dd>Only wait <i>timeout_seconds</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help/usage message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output version information and exit   </dd>
</dl>
