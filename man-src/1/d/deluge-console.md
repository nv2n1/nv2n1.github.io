---

title: "deluge-console(1)"
name: "deluge-console"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deluge-console/"
description: "deluge-console – A BitTorrent client console interface"
---

<p>deluge-console – A BitTorrent client console interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>deluge-console [options]</code></pre><h2>DESCRIPTION</h2>
<p>Deluge utilizes a client/server model, with <b>deluged</b> being the daemon process and <b>deluge-console</b> being used to launch a curses console user-interface.</p> <h3>Console Commands:</h3>
<p>You can pass console commands directly from the command line and use semi-colon (<b>;</b>) separator to run multiple commands. Enclosing the commands with quotes may also be required for example:</p>
<p> <br/> <b>deluge-console 'add &lt;torrent&gt;; info &lt;torrent_id&gt;'</b></p>
<p>The following console commands are available:</p>
<table> <tr> <td><b>add</b></td> <td>Add torrents</td> </tr> <tr> <td><b>cache</b></td> <td>Show information about the disk cache</td> </tr> <tr> <td><b>config</b></td> <td>Show and set configuration values</td> </tr> <tr> <td><b>connect</b></td> <td>Connect to a new deluge server</td> </tr> <tr> <td><b>debug</b></td> <td>Enable and disable debugging</td> </tr> <tr> <td><b>del</b></td> <td>Alias for <b>rm</b></td> </tr> <tr> <td><b>exit</b></td> <td>Alias for <b>quit</b></td> </tr> <tr> <td><b>gui</b></td> <td>Enable interactive mode</td> </tr> <tr> <td><b>halt</b></td> <td>Shutdown the deluge server</td> </tr> <tr> <td><b>help</b></td> <td>Displays help on other commands</td> </tr> <tr> <td><b>info</b></td> <td>Show information about the torrents</td> </tr> <tr> <td><b>manage</b></td> <td>Show and manage per-torrent options</td> </tr> <tr> <td><b>move</b></td> <td>Move torrents' storage location</td> </tr> <tr> <td><b>pause</b></td> <td>Pause torrents</td> </tr> <tr> <td><b>plugin</b></td> <td>Manage plugins</td> </tr> <tr> <td><b>quit</b></td> <td>Exit the client</td> </tr> <tr> <td><b>reannounce</b></td> <td>Alias for <b>update_tracker</b></td> </tr> <tr> <td><b>recheck</b></td> <td>Forces a recheck of the torrent data</td> </tr> <tr> <td><b>resume</b></td> <td>Resume torrents</td> </tr> <tr> <td><b>rm</b></td> <td>Remove a torrent</td> </tr> <tr> <td><b>status</b></td> <td>Shows various status information from the daemon</td> </tr> <tr> <td><b>update_tracker</b></td> <td>Update tracker for torrent(s)</td> </tr>
</table>
 <h2>OPTIONS</h2> <h3>Config Options</h3>
<dl> 
<dt><b>-c </b><i>path</i><b>, <b>--config=</b></b><i><b>path</b></i></dt> 
<dd>Set the config directory location.  </dd>
</dl> <h3>Console Options</h3>
<p>These daemon connect options will be used for commands, or if console ui autoconnect is enabled.</p>
<dl> 
<dt><b>-d </b><i>ip_addr</i><b>, <b>--daemon=</b></b><i><b>ip_addr</b></i></dt> 
<dd>Deluge daemon IP address to connect to (default 127.0.0.1)</dd> 
<dt><b>-p </b><i>port</i><b>, <b>--port=</b></b><i><b>port</b></i></dt> 
<dd>Deluge daemon port to connect to (default 58846)</dd> 
<dt><b>-U </b><i>user</i><b>, <b>--username=</b></b><i><b>user</b></i></dt> 
<dd>Deluge daemon username to use when connecting</dd> 
<dt><b>-P </b><i>pass</i><b>, <b>--password=</b></b><i><b>pass</b></i></dt> 
<dd>Deluge daemon password to use when connecting  </dd>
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
<p><b><a href="/docs/linux/man/1-deluge/">deluge</a></b>(1), <b><a href="/docs/linux/man/1-deluged/">deluged</a></b>(1), <b><a href="/docs/linux/man/1-deluge-web/">deluge-web</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>Deluge Team: http://www.deluge-torrent.org</b></p>
