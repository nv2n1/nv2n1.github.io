---

title: "mumble(1)"
name: "mumble"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mumble/"
description: "mumble – a low-latency, high quality voice chat program"
---

<p>mumble – a low-latency, high quality voice chat program</p> <h2>SYNOPSIS</h2>
<pre><code>mumble [options] [&lt;url&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Mumble is an open source, low-latency, high quality voice chat software primarily intended for use while gaming.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help text and exit.</dd>
</dl>
<p><b>-m</b>, <b>--multiple</b></p>
<dl> 
 
<dd>Allow multiple instances of the client to be started.</dd>
</dl>
<p><b>-c</b>, <b>--config</b></p>
<dl> 
 
<dd>Specify an alternative configuration file. If you use this to run multiple instances of Mumble at once, make sure to set an alternative <i>database</i> value in the config.</dd>
</dl>
<p><b>-n</b>, <b>--noidentity</b></p>
<dl> 
 
<dd>Suppress loading of identity files (i.e., certificates.)</dd>
</dl>
<p><b>-jn</b>, <b>--jackname</b> <i>&lt;arg&gt;</i></p>
<dl> 
 
<dd>Set custom Jack client name.</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Show the Mumble license.</dd>
</dl>
<p><b>--authors</b></p>
<dl> 
 
<dd>Show the Mumble authors.</dd>
</dl>
<p><b>--third-party-licenses</b></p>
<dl> 
 
<dd>Show licenses for third-party software used by Mumble.</dd>
</dl>
<p><b>--window-title-ext</b> <i>&lt;arg&gt;</i></p>
<dl> 
 
<dd>Sets a custom window title extension.</dd>
</dl>
<p><b>--dump-input-streams</b></p>
<dl> 
 
<dd>Dump PCM streams at various parts of the input chain (useful for debugging purposes).</dd> 
<dt>•</dt> 
<dd>raw microphone input</dd> 
<dt>•</dt> 
<dd>speaker readback for echo cancelling</dd> 
<dt>•</dt> 
<dd>processed microphone input</dd>
</dl>
<p><b>--print-echocancel-queue</b></p>
<dl> 
 
<dd>Print on stdout the echo cancellation queue state (useful for debugging purposes).</dd>
</dl> <h2>URL</h2>
<p><i>&lt;url&gt;</i> specifies a URL to connect to after startup instead of showing the connection window, and has the following form: <br/> mumble://[&lt;username&gt;[:&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;][/&lt;channel&gt;[/&lt;subchannel&gt;...]][?version=&lt;x.y.z&gt;]</p>
<p>The version query parameter has to be set in order to invoke the correct client version. It currently defaults to 1.2.0.</p> <h2>RPC CONTROL</h2>
<p>It is possible to remote control a running instance of Mumble using the following command:</p>
<p><b>mumble rpc</b> [<i>action</i>]</p>
<p>Where <i>action</i> is one of the following:</p> <dl> 
<dt><b>mute</b></dt> 
<dd>Mute self</dd> 
<dt><b>unmute</b></dt> 
<dd>Unmute self</dd> 
<dt><b>deaf</b></dt> 
<dd>Deafen self</dd> 
<dt><b>undeaf</b></dt> 
<dd>Undeafen self</dd> 
<dt><b>toggledeaf</b></dt> 
<dd>Toggle self-deafen status</dd> 
<dt><b>starttalking</b></dt> 
<dd>Start talking</dd> 
<dt><b>stoptalking</b></dt> 
<dd>Stop talking</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mumble-overlay/">mumble-overlay</a></b>(1), <b><a href="/docs/linux/man/1-murmurd/">murmurd</a></b>(1).</p> <h2>AUTHORS</h2>
<p>mumble and murmurd were written by The Mumble Developers.</p>
