---

title: "transmission-remote(1)"
name: "transmission-remote"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-remote/"
description: "transmission-remote – a remote control utility for transmission-daemon(1) and transmission(1)"
---

<p><code>transmission-remote</code> – a remote control utility for <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1) and <a href="/docs/linux/man/1-transmission/">transmission</a>(1)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-remote</code></td> <td>[<var>host:port</var> | <var>host</var> | <var>port</var>] [<code>-a</code> <var>filenames-or-URLs</var>] [<code>-as</code>] [<code>-AS</code>] [<code>-asd</code> <var>number</var>] [<code>-asu</code> <var>number</var>] [<code>-asc</code>] [<code>-ASC</code>] [<code>-b</code>] [<code>-c</code> <var>path</var> | <code>-C</code>] [<code>-d</code> <var>number</var> | <code>-D</code>] [<code>-e</code> <var>size</var>] [<code>-er</code> | <code>-ep</code> | <code>-et</code>] [<code>--exit</code>] [<code>-f</code>] [<code>-F</code> <var>filter</var>] [<code>-g</code> <var>files</var>] [<code>-G</code> <var>files</var>] [<code>-gisl</code> <var>number</var>] [<code>-GISL</code> <var>number</var>] [<code>-gsr</code> <var>ratio</var>] [<code>-GSR</code>] [<code>-h</code>] [<code>-i</code>] [<code>-ic</code>] [<code>-ids</code>] [<code>-if</code>] [<code>-ip</code>] [<code>-isl</code> <var>number</var>] [<code>-ISL</code> <var>number</var>] [<code>-isld</code>] [<code>-it</code>] [<code>-j</code>] [<code>-l</code>] [<code>-m</code> | <code>-M</code>] [<code>-n</code> <var>user:pass</var>] [<code>-ne</code>] [<code>-N</code> <var>netrc</var>] [<code>-o</code> | <code>-O</code>] [<code>-p</code> <var>port</var>] [<code>-Bh</code>] [<code>-Bn</code>] [<code>-Bl</code>] [<code>-ph</code> <var>files</var>] [<code>-pl</code> <var>files</var>] [<code>-pn</code> <var>files</var>] [<code>-pr</code> <var>peers</var>] [<code>-r</code>] [<code>-rad</code>] [<code>-s</code> | <code>-S</code>] [<code>-sr</code> <var>ratio</var>] [<code>-SR</code>] [<code>-srd</code>] [<code>-si</code>] [<code>-st</code>] [<code>-t</code> <var>all</var> | <var>active</var> | <var>id</var> | <var>hash</var>] [<code>-hl</code>] [<code>-HL</code>] [<code>-u</code> <var>number</var> | <code>-U</code>] [<code>-utp</code> | <code>-no-utp</code>] [<code>-v</code>] [<code>-V</code>] [<code>-w</code> <var>download-dir</var>] [<code>-x</code> | <code>-X</code>] [<code>-y</code> | <code>-Y</code>] [<code>-pi</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-remote</code> is a remote control utility for <a href="/docs/linux/man/1-transmission/">transmission</a>(1) and <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1).</p>
<p>By default, <code>transmission-remote</code> connects to the transmission session at localhost:9091. Other sessions can be controlled by specifying a different host and/or port.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> <code>--add</code> <var>filenames-or-URLs</var></dt> 
<dd>Add torrents to transmission.</dd> 
<dt><code>-b</code> <code>--debug</code></dt> 
<dd>Enable debugging mode.</dd> 
<dt><code>-as</code> <code>--alt-speed</code></dt> 
<dd>Use the alternate Limits.</dd> 
<dt><code>-AS</code> <code>--no-alt-speed</code></dt> 
<dd>Don't use the alternate Limits.</dd> 
<dt><code>-asd</code> <code>--alt-speed-downlimit</code> <var>limit</var></dt> 
<dd>Limit the alternate download speed to <var>limit</var> kilobytes per second.</dd> 
<dt><code>-asu</code> <code>--alt-speed-uplimit</code> <var>limit</var></dt> 
<dd>Limit the alternate upload speed to <var>limit</var> kilobytes per second.</dd> 
<dt><code>-asc</code> <code>--alt-speed-scheduler</code></dt> 
<dd>Use the scheduled on/off times.</dd> 
<dt><code>-ASC</code> <code>--no-alt-speed-scheduler</code></dt> 
<dd>Don't use the scheduled on/off days and times.</dd> 
<dt><code>--alt-speed-time-begin</code> <var>time</var></dt> 
<dd><var>Time</var> to start using the alt speed limits (in hhmm).</dd> 
<dt><code>--alt-speed-time-end</code> <var>time</var></dt> 
<dd><var>Time</var> to stop using the alt speed limits (in hhmm).</dd> 
<dt><code>--alt-speed-days</code> <var>days</var></dt> 
<dd>Set the number of <var>days</var> on which to enable the speed scheduler, using a list such as &quot;2,4-6&quot;.</dd> 
<dt><code>--torrent-done-script</code> <var>filename</var></dt> 
<dd>Specify a <var>file</var> to run each time a torrent finishes</dd> 
<dt><code>--no-torrent-done-script</code></dt> 
<dd>Don't run any script when a torrent finishes</dd> 
<dt><code>-c</code> <code>--incomplete-dir</code> <var>dir</var></dt> 
<dd>When adding new torrents, store their contents in <var>directory</var> until the torrent is done.</dd> 
<dt><code>-C</code> <code>--no-incomplete-dir</code></dt> 
<dd>Don't store incomplete torrents in a different directory.</dd> 
<dt><code>-d</code> <code>--downlimit</code> <var>limit</var></dt> 
<dd>Limit the maximum download speed to <var>limit</var> kB/s. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd> 
<dt><code>-D</code> <code>--no-downlimit</code></dt> 
<dd>Disable download speed limits. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd> 
<dt><code>-e</code> <code>--cache</code> <var>size</var></dt> 
<dd>Set the session's maximum memory cache size in MiB. This cache is used to reduce disk IO.</dd> 
<dt><code>-er</code> <code>--encryption-required</code></dt> 
<dd>Encrypt all peer connections.</dd> 
<dt><code>-ep</code> <code>--encryption-preferred</code></dt> 
<dd>Prefer encrypted peer connections.</dd> 
<dt><code>-et</code> <code>--encryption-tolerated</code></dt> 
<dd>Prefer unencrypted peer connections.</dd> 
<dt><code>--exit</code></dt> 
<dd>Tell the Transmission to initiate a shutdown.</dd> 
<dt><code>-f</code> <code>--files</code></dt> 
<dd>Get a file list for the current torrent(s)</dd> 
<dt><code>-g</code> <code>--get</code> <var>all</var> | <var>file-index</var> | <var>files</var></dt> 
<dd>Mark file(s) for download. <var>all</var> marks all of the torrent's files for downloading, <var>file-index</var> adds a single file to the download list, and <var>files</var> adds multiple files to the download list, such as &quot;-g1,3-5&quot; to add files #1, #3, #4, and #5 to the download list.</dd> 
<dt><code>-F</code> <code>--filter</code> <var>filter</var></dt> 
<dd>Filter selected torrents. Further commands will use only torrents that satisfy the filter condition. <p>i - currently idle</p> <p>u - currently uploading</p> <p>d - currently downloading</p> <p>n:str - torrent name includes str</p> <p>l:label - has label</p> <p>r:ratio - Minimum upload ratio</p> <p>w - Have some unwanted files</p> Prefixing the filter by &quot;~&quot; negates the filter. -F may be specified more than once, and may be preceded by -t. Only torrents that satisfy all the conditions are selected.</dd> 
<dt><code>-G</code> <code>--no-get</code> <var>all</var> | <var>file-index</var> | <var>files</var></dt> 
<dd>Mark file(s) for not downloading.</dd> 
<dt><code>-gsr</code> <code>--global-seedratio</code> <var>ratio</var></dt> 
<dd>All torrents, unless overridden by a per-torrent setting, should seed until a specific <var>ratio</var></dd> 
<dt><code>-GSR</code> <code>--no-global-seedratio</code></dt> 
<dd>All torrents, unless overridden by a per-torrent setting, should seed regardless of ratio</dd> 
<dt><code>-isl</code> <code>--idle-seeding-limit</code> <var>minutes</var></dt> 
<dd>Let the selected torrent(s) seed until a specific amount of idle time</dd> 
<dt><code>-isld</code> <code>--default-idle-seeding-limit</code></dt> 
<dd>Use the default idle-seeding-limit for the selected torrent</dd> 
<dt><code>-ISL</code> <code>--no-idle-seeding-limit</code></dt> 
<dd>Let the selected torrent(s) seed regardless of idle time</dd> 
<dt><code>-gisl</code> <code>--global-idle-seeding-limit</code> <var>minutes</var></dt> 
<dd>All torrents, unless overridden by a per-torrent, should stop seeding after spending the specified time idling</dd> 
<dt><code>-GISL</code> <code>--no-global-idle-seeding-limit</code></dt> 
<dd>All torrents, unless overridden by a per-torrent, should seed regardless of the time spent idle Let the selected torrent(s) seed regardless of idle time</dd> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Print command-line option descriptions.</dd> 
<dt><code>-i</code> <code>--info</code></dt> 
<dd>Show details of the current torrent(s)</dd> 
<dt><code>-if</code> <code>--info-files</code></dt> 
<dd>List the specified torrent's files</dd> 
<dt><code>-ip</code> <code>--info-peers</code></dt> 
<dd>List the specified torrent's peers</dd> 
<dt><code>-ic</code> <code>--info-pieces</code></dt> 
<dd>List the specified torrent's pieces</dd> 
<dt><code>-it</code> <code>--info-trackers</code></dt> 
<dd>List the specified torrent's trackers</dd> 
<dt><code>-j</code> <code>--json</code></dt> 
<dd>Return the RPC response as JSON</dd> 
<dt><code>-si</code> <code>--session-info</code></dt> 
<dd>List session information from the server</dd> 
<dt><code>-st</code> <code>--session-stats</code></dt> 
<dd>List statistical information from the server</dd> 
<dt><code>-l</code> <code>--list</code></dt> 
<dd>List all torrents</dd> 
<dt><code>-ids</code> <code>--print-ids</code></dt> 
<dd>Print a list of the specified torrent's ids in a format suitable as a parameter for <var>-t</var></dd> 
<dt><code>-L</code> <code>--labels</code> <var>label1[,label2[,...]]</var></dt> 
<dd>Set the specified torrent's labels</dd> 
<dt><code>-m</code> <code>--portmap</code></dt> 
<dd>Enable portmapping via NAT-PMP or UPnP</dd> 
<dt><code>-M</code> <code>--no-portmap</code></dt> 
<dd>Disable portmapping</dd> 
<dt><code>-n</code> <code>--auth</code> <var>username:password</var></dt> 
<dd>Set the <var>username</var> and <var>password</var> for authentication</dd> 
<dt><code>-ne</code> <code>--authenv</code></dt> 
<dd>Set the authentication information from the <var>TR_AUTH</var> environment variable which must be formatted as <var>username:password.</var></dd> 
<dt><code>-N</code> <code>--netrc</code> <var>filename</var></dt> 
<dd>Set the authentication information from a <var>netrc file.</var> See <a href="/docs/linux/man/5-netrc/">netrc</a>(5) for more information.</dd> 
<dt><code>-o</code> <code>--dht</code></dt> 
<dd>Enable distributed hash table (DHT).</dd> 
<dt><code>-O</code> <code>--no-dht</code></dt> 
<dd>Disable distributed hash table (DHT).</dd> 
<dt><code>-p</code> <code>--port</code> <var>port</var></dt> 
<dd>Set the <var>port</var> for use when listening for incoming peer connections</dd> 
<dt><code>-Bh</code> <code>--bandwidth-high</code></dt> 
<dd>Give this torrent first chance at available bandwidth</dd> 
<dt><code>-Bn</code> <code>--bandwidth-normal</code></dt> 
<dd>Give this torrent the bandwidth left over by high priority torrents</dd> 
<dt><code>-Bl</code> <code>--bandwidth-low</code></dt> 
<dd>Give this torrent the bandwidth left over by high and normal priority torrents</dd> 
<dt><code>-ph</code> <code>--priority-high</code> <var>all</var> | <var>file-index</var> | <var>files</var></dt> 
<dd>Try to download the specified file(s) first. <var>all</var> marks all of the torrent's files as normal priority, <var>file-index</var> sets a single file's priority as normal, and <var>files</var> sets multiple files' priorities as normal, such as &quot;-pn1,3-5&quot; to normalize files #1, #3, #4, and #5.</dd> 
<dt><code>-pn</code> <code>--priority-normal</code> <var>all</var> | <var>file-index</var> | <var>files</var></dt> 
<dd>Try to download the specified files normally.</dd> 
<dt><code>-pl</code> <code>--priority-low</code> <var>all</var> | <var>file-index</var> | <var>files</var></dt> 
<dd>Try to download the specified files last</dd> 
<dt><code>-pr</code> <code>--peers</code> <var>number</var></dt> 
<dd>Set the maximum number of peers. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd> 
<dt><code>-r</code> <code>--remove</code></dt> 
<dd>Remove the current torrent(s). This does not delete the downloaded data.</dd> 
<dt><code>-rad</code> <code>--remove-and-delete</code></dt> 
<dd>Remove the current torrent(s) and delete their downloaded data.</dd> 
<dt><code>--reannounce</code></dt> 
<dd>Reannounce the current torrent(s). This is the same as the GUI's &quot;ask tracker for more peers&quot; button.</dd> 
<dt><code>--move</code></dt> 
<dd>Move the current torrents' data from their current locations to the specified directory.</dd> 
<dt><code>--rename</code> <var>newname</var></dt> 
<dd>Rename files or root folder of a torrent</dd> 
<dt><code>--path</code> <var>oldname</var></dt> 
<dd>Provide original path for the rename command</dd> 
<dt><code>--unix-socket</code></dt> 
<dd>Connect using a Unix domain socket.</dd> 
<dt><code>--find</code></dt> 
<dd>Tell Transmission where to look for the current torrents' data.</dd> 
<dt><code>-sr</code> <code>--seedratio</code> <var>ratio</var></dt> 
<dd>Let the current torrent(s) seed until a specific <var>ratio</var></dd> 
<dt><code>-SR</code> <code>--no-seedratio</code></dt> 
<dd>Let the current torrent(s) seed regardless of ratio</dd> 
<dt><code>-srd</code> <code>--seedratio-default</code></dt> 
<dd>Let the current torrent(s) use the global seedratio settings</dd> 
<dt><code>-td</code> <code>--tracker-add</code> <var>tracker</var></dt> 
<dd>Add a tracker to a torrent</dd> 
<dt><code>-tr</code> <code>--tracker-remove</code> <var>trackerId</var></dt> 
<dd>Remove a tracker from a torrent</dd> 
<dt><code>-s</code> <code>--start</code></dt> 
<dd>Start the current torrent(s)</dd> 
<dt><code>-S</code> <code>--stop</code></dt> 
<dd>Stop the current torrent(s) from downloading or seeding</dd> 
<dt><code>--start-paused</code></dt> 
<dd>Start added torrents paused</dd> 
<dt><code>--no-start-paused</code></dt> 
<dd>Start added torrents unpaused</dd> 
<dt><code>-t</code> <code>--torrent</code> <var>all</var> | <var>active</var> | <var>id</var> | <var>torrent-hash</var></dt> 
<dd>Set the current torrent(s) for use by subsequent options. The literal <var>all</var> will apply following requests to all torrents; the literal <var>active</var> will apply following requests to recently-active torrents; and specific torrents can be chosen by <var>id</var> or <var>hash</var>. To set more than one current torrent, join their ids together in a list, such as &quot;-t2,4,6-8&quot; to operate on the torrents whose IDs are 2, 4, 6, 7, and 8.</dd> 
<dt><code>--trash-torrent</code></dt> 
<dd>Delete torrents after adding</dd> 
<dt><code>--no-trash-torrent</code></dt> 
<dd>Do not delete torrents after adding</dd> 
<dt><code>-hl</code> <code>--honor-session</code></dt> 
<dd>Make the current torrent(s) honor the session limits.</dd> 
<dt><code>-HL</code> <code>--no-honor-session</code></dt> 
<dd>Make the current torrent(s) not honor the session limits.</dd> 
<dt><code>-u</code> <code>--uplimit</code> <var>limit</var></dt> 
<dd>Limit the maximum upload speed to <var>limit</var> kB/s. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd> 
<dt><code>-U</code> <code>--no-uplimit</code></dt> 
<dd>Disable upload speed limits.</dd> 
<dt><code>--utp</code></dt> 
<dd>Enable uTP for peer connections.</dd> 
<dt><code>--no-utp</code></dt> 
<dd>Disable uTP for peer connections. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd> 
<dt><code>-v</code> <code>--verify</code></dt> 
<dd>Verify the current torrent(s)</dd> 
<dt><code>-V</code> <code>--version</code></dt> 
<dd>Show version number and exit</dd> 
<dt><code>-w</code> <code>--download-dir</code> <var>directory</var></dt> 
<dd>When used in conjunction with --add, set the new torrent's download folder. Otherwise, set the default download folder.</dd> 
<dt><code>-x</code> <code>--pex</code></dt> 
<dd>Enable peer exchange (PEX).</dd> 
<dt><code>-X</code> <code>--no-pex</code></dt> 
<dd>Disable peer exchange (PEX).</dd> 
<dt><code>-y</code> <code>--lds</code></dt> 
<dd>Enable local peer discovery (LPD).</dd> 
<dt><code>-Y</code> <code>--no-lds</code></dt> 
<dd>Disable local peer discovery (LPD).</dd> 
<dt><code>-pi</code> <code>--peer-info</code></dt> 
<dd>List the current torrent's connected peers. In the `status' section of the list, the following shorthand is used: <p>D: Downloading from this peer</p> <p>d: We would download from this peer if they would let us</p> <p>E: Encrypted connection</p> <p>H: Peer was found through DHT</p> <p>I: Peer is an incoming connection</p> <p>K: Peer has unchoked us, but we're not interested</p> <p>O: Optimistic unchoked</p> <p>T: Peer is connected over uTP</p> <p>U: Uploading to peer</p> <p>u: We would upload to this peer if they asked</p> <p>X: Peer was discovered through Peer Exchange (PEX)</p> <p>?: We unchoked this peer, but they're not interested</p> </dd> 
<dt><code>--blocklist-update</code></dt> 
<dd>Update blocklist from URL specified in remote client's settings with <var>blocklist-url</var> key.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all torrents:</p> <pre>$ transmission-remote -l</pre><p>List all active torrents:</p><pre>$ transmission-remote -tactive -l</pre><p>List all torrents with label &quot;abc&quot;:</p><pre>$ transmission-remote -F l:abc -l</pre><p>List all torrents with name containing &quot;def&quot; or with label &quot;abc&quot;:</p><pre>$ transmission-remote -t $( transmission-remote -F n:def -ids )$( transmission-remote -F l:abc -ids ) -l</pre><p>Rename torrent root folder from &quot;test1/examplefile.txt&quot; to &quot;test2/examplefile.txt&quot;</p><pre>$ transmission-remote -t1 --path test1 --rename test2</pre><p>Set download and upload limits to 400 kB/s and 60 kB/s:</p><pre>$ transmission-remote -d400 -u60
$ transmission-remote --downlimit=400 --uplimit=60</pre><p>Set alternate download and upload limits to 100 kB/s and 20 kB/s:</p><pre>$ transmission-remote -asd100 -asu20
$ transmission-remote --alt-speed-downlimit=100 --alt-speed-uplimit=20</pre><p>Set the scheduler to use the alternate speed limits on weekdays between 10AM and 11PM</p><pre>$ transmission-remote --alt-speed-time-begin=1000
$ transmission-remote --alt-speed-time-end=2300
$ transmission-remote --alt-speed-days=1-5
$ transmission-remote --alt-speed-scheduler</pre><p>List all torrents' IDs and states:</p><pre>$ transmission-remote -l</pre><p>List all torrents from a remote session that requires authentication:</p><pre>$ transmission-remote host:9091 --auth=username:password -l</pre><p>Start all torrents:</p><pre>$ transmission-remote -tall --start</pre><p>Add two torrents:</p><pre>$ transmission-remote -a one.torrent two.torrent</pre><p>Add all torrents in ~/Desktop:</p><pre>$ transmission-remote -a ~/Desktop/*torrent</pre><p>Get detailed information on the torrent whose ID is '1':</p><pre>$ transmission-remote -t1 -i</pre><p>Get a list of a torrent's files:</p><pre>$ transmission-remote -t1 -f</pre><p>Download only its second and fourth files:</p><pre>$ transmission-remote -t1 -Gall -g2,4</pre><p>Set all torrents' first two files' priorities to high:</p><pre>$ transmission-remote -tall -ph1,2</pre><p>Set all torrents' files' priorities to normal:</p><pre>$ transmission-remote -tall -pnall</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>http_proxy</code></dt> 
<dd>Sets the proxy to use for http tracker announces.</dd>
</dl> <h2>AUTHORS</h2>
<p>Charles Kerr, Josh Elsasser, Eric Petit, Mitchell Livingston, and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
