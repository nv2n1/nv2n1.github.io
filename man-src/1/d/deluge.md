---

title: "deluge(1)"
name: "deluge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deluge/"
description: "deluge – A BitTorrent client"
---

<p>deluge – A BitTorrent client</p>
 <h2>SYNOPSIS</h2>
<pre><code>deluge [options] [torrent-file]</code></pre><h2>DESCRIPTION</h2>
<p>Deluge utilizes a client/server model, with <b>deluged</b> being the daemon process and <b>deluge</b> being used to launch a user-interface.</p>
<p>By default, Deluge will run in <i>Standalone</i> mode where the daemon functionality will be hidden. You can switch to <i>Thinclient</i> mode in the Preferences dialog.</p>
 <h2>OPTIONS</h2> <h3>Config Options</h3>
<dl> 
<dt><b>-c </b><i>path</i><b>, <b>--config=</b></b><i><b>path</b></i></dt> 
<dd>Set the config directory location.  </dd>
</dl> <h3>UI Options</h3>
<p>See <b>deluge -h</b> for available user interfaces.</p>
<dl> 
<dt><i>user_interface [<i>ui-args</i>] Alternative UI to launch, with optional ui args</i></dt> 
 
<dt><b>-s </b><i>default_ui</i><b>, <b>--set-default-ui=</b></b><i><b>default_ui</b></i></dt> 
<dd>Sets the default UI to be run when no UI is specified  </dd>
</dl> <h3>Logging Options</h3>
<dl> 
<dt><b>-l </b><i>file</i><b>, <b>--logfile=</b></b><i><b>file</b></i></dt> 
<dd>Output to specified logfile instead of stdout</dd> 
<dt><b>-L </b><i>loglevel</i><b>, <b>--loglevel=</b></b><i><b>loglevel</b></i></dt> 
<dd>Set the log level (default is error): <b>none, info, warning, error, debug</b></dd> 
<dt><b>-q, <b>--quiet</b></b></dt> 
<dd>Sets the log level to <b>none</b>, same as <b>-L none</b></dd> 
<dt><b>--logrotate[<b>=</b><i>max-size</i>]</b></dt> 
<dd>Enable logfile rotation, with optional maximum logfile size, default: 2M (Logfile rotation count is 5)</dd> 
<dt><b>--profile[<b>=</b><i>file</i>]</b></dt> 
<dd>Profile with cProfile. Outputs to stdout unless a filename is specified  </dd>
</dl> <h3>Help Options</h3>
<dl> 
<dt><b>-V, <b>--version</b></b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h, <b>--help</b></b></dt> 
<dd>Show help message and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-deluged/">deluged</a></b>(1), <b><a href="/docs/linux/man/1-deluge-web/">deluge-web</a></b>(1) <b><a href="/docs/linux/man/1-deluge-console/">deluge-console</a></b>(1),</p>
 <h2>AUTHORS</h2>
<p><b>Deluge Team: http://www.deluge-torrent.org</b></p>
