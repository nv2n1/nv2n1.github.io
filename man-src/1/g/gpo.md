---
title: "gpo(1)"
name: "gpo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpo/"
description: "gpo – Text mode interface of gPodder"
---

<p>gpo – Text mode interface of gPodder</p> <h2>SYNOPSIS</h2>
<pre><code>gpo [--verbose|-v|--quiet|-q] [COMMAND] [params...]</code></pre><h2>DESCRIPTION</h2>
<p>gpo is the text mode interface of gPodder. Run it without any arguments to start the interactive shell (see below). Use &quot;gpo help&quot; to get a list of supported commands.</p>
<p>gpo can be used to manage podcasts from the command line without having to start gPodder. It can also be used to automate tasks such as downloading or updating feeds.</p>
<p>The database and files are the same as used by the GUI, <i><a href="/docs/linux/man/1-gpodder/">gpodder</a>(1)</i>.</p>
 <h2>INTERACTIVE SHELL MODE</h2>
<p>If you run &quot;gpo&quot; without <i>COMMAND</i> it will enter its interactive shell mode. From there, you can type commands directly. When readline is available, this shell supports completion using &lt;Tab&gt;. Podcast feed URLs are also completed for commands that take the URL of a podcast as argument.</p>
<p>Some commands (e.g. <i>search</i> and <i>toplist</i>) will provide a query in interactive shell mode (to subscribe to podcasts). These queries will not be shown when started directly from the command line.</p>
 <h2>COMMAND PREFIXES</h2>
<p>For all commands, you can use only the first few characters instead of the full command, as long as the command is unique. If not, gpo will show you all matching commands and the shortest prefix of each.</p>
<p>Please note that future additions to the command set could change the shortest prefix of any given command, so usage of the full command in scripts is recommended (e.g. use &quot;gpo update&quot; and not &quot;gpo up&quot; in scripts and cronjobs). The short command prefixes are mostly useful for interactive usage.</p>
 <h2>EXAMPLES</h2>
<p><b>gpo</b></p>
<p>Enter interactive shell mode</p>
<p><b>gpo update &amp;&amp; gpo download</b></p>
<p>Check for new episodes, then download all new episodes</p>

<p><b>gpo search linux outlaws</b></p>
<p>Search the directory for podcasts named &quot;linux outlaws&quot;</p>

<p><b>gpo youtube http://youtube.com/watch?v=oHg5SJYRHA0</b></p>
<p>Print download URL of a YouTube video to stdout</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gpodder/">gpodder</a>(1)</p>
 <h2>BUGS</h2>
<p>Report bugs at <i>https://github.com/gpodder/gpodder/issues</i></p>
