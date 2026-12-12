---

title: "transmission-remote(1)"
name: "transmission-remote"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-remote/"
description: "transmission-remote – a remote control utility for transmission-daemon1 and transmission(1)"
---

<p> <code>transmission-remote</code> &#8211; a remote control utility for transmission-daemon1 and <a href="/docs/linux/man/1-transmission/">transmission</a>(1)</p>
<h2>SYNOPSIS</h2>
<p> -words [<i>host:port | host | port</i> ] [-<code>a </code><i>filenames-or-URLs </i>[-<code>as</code> ] ] [-<code>AS</code> ] [-<code>asd </code><i>number</i> ] [-<code>asu </code><i>number</i> ] [-<code>asc</code> ] [-<code>ASC</code> ] [-<code>b</code> ] [-<code>c </code><i>path | &#8211;</i><code>C</code> ] [-<code>d </code><i>number | &#8211;</i><code>D</code> ] [-<code>e </code><i>size</i> ] [-<code>er | ep | et</code> ] [-<code>-exit</code> ] [-<code>f</code> ] [-<code>g </code><i>files</i> ] [-<code>G </code><i>files</i> ] [-<code>gsr </code><i>ratio</i> ] [-<code>GSR</code> ] [-<code>h</code> ] [-<code>i</code> ] [-<code>ic</code> ] [-<code>if</code> ] [-<code>ip</code> ] [-<code>it</code> ] [-<code>l</code> ] [-<code>m | M</code> ] [-<code>n </code><i>user:pass</i> ] [-<code>ne</code> ] [-<code>N </code><i>netrc</i> ] [-<code>o | O</code> ] [-<code>p </code><i>port</i> ] [-<code>Bh </code>[-<code>Bn </code>[-<code></p>
<dl>
<p> </code> ] ] ] [-<code>ph </code><i>files</i> ] [-<code>pl </code><i>files</i> ] [-<code>pn </code><i>files</i> ] [-<code>pr </code><i>peers</i> ] [-<code>r</code> ] [-<code>rad</code> ] [-<code>s | S</code> ] [-<code>sr </code><i>ratio</i> ] [-<code>SR</code> ] [-<code>srd</code> ] [-<code>si</code> ] [-<code>st</code> ] [-<code>t </code><i>all | active | id | hash</i> ] [-<code>hl</code> ] [-<code>HL</code> ] [-<code>u </code><i>number | &#8211;</i><code>U</code> ] [-<code>utp | no-utp</code> ] [-<code>v</code> ] [-<code>V</code> ] [-<code>w </code><i>download-dir</i> ] [-<code>x | X</code> ] [-<code>y | Y</code> ] [-<code>pi</code> ]</dl>
</dl>
<h2>DESCRIPTION</h2>
<p> is a remote control utility for <a href="/docs/linux/man/1-transmission/">transmission</a>(1) and transmission-daemon1. </p>
<p> By default, connects to the transmission session at localhost:9091. Other sessions can be controlled by specifying a different host and/or port.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-a --add </code><i>filenames-or-URLs </i>Add torrents to transmission.</dt>
<dt><code>-b --debug</code></dt>
<dd> Enable debugging mode.</dd>
<dt><code>-as --alt-speed</code></dt>
<dd> Use the alternate Limits.</dd>
<dt><code>-AS --no-alt-speed</code></dt>
<dd> Don&#8217;t use the alternate Limits.</dd>
<dt><code>-asd --alt-speed-downlimit </code><i>limit</i></dt>
<dd> Limit the alternate download speed to <i>limit</i> kilobytes per second.</dd>
<dt><code>-asu --alt-speed-uplimit </code><i>limit</i></dt>
<dd> Limit the alternate upload speed to <i>limit</i> kilobytes per second.</dd>
<dt><code>-asc --alt-speed-scheduler</code></dt>
<dd> Use the scheduled on/off times.</dd>
<dt><code>-ASC --no-alt-speed-scheduler</code></dt>
<dd> Don&#8217;t use the scheduled on/off days and times.</dd>
<dt><code>--alt-speed-time-begin </code><i>time</i></dt>
<dd> <i>Time</i> to start using the alt speed limits (in hhmm).</dd>
<dt><code>--alt-speed-time-end </code><i>time</i></dt>
<dd> <i>Time</i> to stop using the alt speed limits (in hhmm).</dd>
<dt><code>--alt-speed-days </code><i>days</i></dt>
<dd> Set the number of <i>days</i> on which to enable the speed scheduler, using a list such as &quot;2,4-6&quot;.</dd>
<dt><code>--torrent-done-script </code><i>filename</i></dt>
<dd> Specify a <i>file</i> to run each time a torrent finishes</dd>
<dt><code>--no-torrent-done-script</code></dt>
<dd> Don&#8217;t run any script when a torrent finishes</dd>
<dt><code>-c --incomplete-dir </code><i>dir</i></dt>
<dd> When adding new torrents, store their contents in <i>directory</i> until the torrent is done.</dd>
<dt><code>-C --no-incomplete-dir</code></dt>
<dd> Don&#8217;t store incomplete torrents in a different directory.</dd>
<dt><code>-d --downlimit </code><i>limit</i></dt>
<dd> Limit the maximum download speed to <i>limit</i> kB/s. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd>
<dt><code>-D --no-downlimit</code></dt>
<dd> Disable download speed limits. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd>
<dt><code>-e --cache </code><i>size</i></dt>
<dd> Set the session&#8217;s maximum memory cache size in MiB. This cache is used to reduce disk IO.</dd>
<dt><code>-er --encryption-required</code></dt>
<dd> Encrypt all peer connections.</dd>
<dt><code>-ep --encryption-preferred</code></dt>
<dd> Prefer encrypted peer connections.</dd>
<dt><code>-et --encryption-tolerated</code></dt>
<dd> Prefer unencrypted peer connections.</dd>
<dt><code>--exit</code></dt>
<dd> Tell the Transmission to initiate a shutdown.</dd>
<dt><code>-f --files</code></dt>
<dd> Get a file list for the current torrent(s)</dd>
<dt><code>-g --get </code><i>all | file-index | files</i></dt>
<dd> Mark file(s) for download. <i>all</i> marks all all of the torrent&#8217;s files for downloading, <i>file-index</i> adds a single file to the download list, and <i>files</i> adds multiple files to the download list, such as &quot;-g1,3-5&quot; to add files #1, #3, #4, and #5 to the download list.</dd>
<dt><code>-G --no-get </code><i>all | file-index | files</i></dt>
<dd> Mark file(s) for not downloading.</dd>
<dt><code>-gsr --global-seedratio </code><i>ratio</i></dt>
<dd> All torrents, unless overridden by a per-torrent setting, should seed until a specific <i>ratio</i></dd>
<dt><code>-GSR --no-global-seedratio</code></dt>
<dd> All torrents, unless overridden by a per-torrent setting, should seed regardless of ratio</dd>
<dt><code>-h --help</code></dt>
<dd> Print command-line option descriptions.</dd>
<dt><code>-i --info</code></dt>
<dd> Show details of the current torrent(s)</dd>
<dt><code>-if --info-files</code></dt>
<dd> List the specified torrent&#8217;s files</dd>
<dt><code>-ip --info-peers</code></dt>
<dd> List the specified torrent&#8217;s peers</dd>
<dt><code>-ic --info-pieces</code></dt>
<dd> List the specified torrent&#8217;s pieces</dd>
<dt><code>-it --info-trackers</code></dt>
<dd> List the specified torrent&#8217;s trackers</dd>
<dt><code>-si --session-info</code></dt>
<dd> List session information from the server</dd>
<dt><code>-st --session-stats</code></dt>
<dd> List statistical information from the server</dd>
<dt><code>-l --list</code></dt>
<dd> List all torrents</dd>
<dt><code>-m --portmap</code></dt>
<dd> Enable portmapping via NAT-PMP or UPnP</dd>
<dt><code>-M --no-portmap</code></dt>
<dd> Disable portmapping</dd>
<dt><code>-n --auth </code><i>username:password</i></dt>
<dd> Set the <i>username</i> and <i>password</i> for authentication</dd>
<dt><code>-ne --authenv</code></dt>
<dd> Set the authentication information from the <i>TR_AUTH</i> environment variable which must be formatted as <i>username:password.</i></dd>
<dt><code>-N --netrc </code><i>filename</i></dt>
<dd> Set the authentication information from a <i>netrc file.</i> See <a href="/docs/linux/man/5-netrc/">netrc</a>(5) for more information.</dd>
<dt><code>-o --dht</code></dt>
<dd> Enable distributed hash table (DHT).</dd>
<dt><code>-O --no-dht</code></dt>
<dd> Disable distribued hash table (DHT).</dd>
<dt><code>-p --port </code><i>port</i></dt>
<dd> Set the <i>port</i> for use when listening for incoming peer connections</dd>
<dt><code>-Bh </code>&#8211;<code>-bandwidth-high</code></dt>
<dd> Give this torrent first chance at available bandwidth</dd>
<dt><code>-Bn </code>&#8211;<code>-bandwidth-normal</code></dt>
<dd> Give this torrent the bandwidth left over by high priority torrents</dd>
<dt><code>--</dt>
<dl>
<p> </code></p>
<dd> Give this torrent the bandwidth left over by high and normal priority torrents</dd>
<dt><code>-ph --priority-high </code><i>all | file-index | files</i></dt>
<dd> Try to download the specified file(s) first. <i>all</i> marks all of the torrent&#8217;s files as normal priority, <i>file-index</i> sets a single file&#8217;s priority as normal, and <i>files</i> sets multiple files&#8217; priorities as normal, such as &quot;-pn1,3-5&quot; to normalize files #1, #3, #4, and #5.</dd>
<dt><code>-pn --priority-normal </code><i>all | file-index | files</i></dt>
<dd> Try to download the specified files normally.</dd>
<dt><code>-pl --priority-low </code><i>all | file-index | files</i></dt>
<dd> Try to download the specified files last</dd>
<dt><code>-pr --peers </code><i>number</i></dt>
<dd> Set the maximum number of peers. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd>
<dt><code>-r --remove</code></dt>
<dd> Remove the current torrent(s). This does not delete the downloaded data.</dd>
<dt><code>-rad --remove-and-delete</code></dt>
<dd> Remove the current torrent(s) and delete their downloaded data.</dd>
<dt><code>--reannounce</code></dt>
<dd> Reannounce the current torrent(s). This is the same as the GUI&#8217;s &quot;ask tracker for more peers&quot; button.</dd>
<dt><code>--move</code></dt>
<dd> Move the current torrents&#8217; data from their current locations to the specified directory.</dd>
<dt><code>--find</code></dt>
<dd> Tell Transmission where to look for the current torrents&#8217; data.</dd>
<dt><code>-sr --seedratio </code><i>ratio</i></dt>
<dd> Let the current torrent(s) seed until a specific <i>ratio</i></dd>
<dt><code>-SR --no-seedratio</code></dt>
<dd> Let the current torrent(s) seed regardless of ratio</dd>
<dt><code>-srd --seedratio-default</code></dt>
<dd> Let the current torrent(s) use the global seedratio settings</dd>
<dt><code>-td --tracker-add </code><i>tracker</i></dt>
<dd> Add a tracker to a torrent</dd>
<dt><code>-tr --tracker-remove </code><i>trackerId </i>Remove a tracker from a torrent</dt>
<dt><code>-s --start</code></dt>
<dd> Start the current torrent(s)</dd>
<dt><code>-S --stop</code></dt>
<dd> Stop the current torrent(s) from downloading or seeding</dd>
<dt><code>--start-paused</code></dt>
<dd> Start added torrents paused</dd>
<dt><code>--no-start-paused</code></dt>
<dd> Start added torrents unpaused</dd>
<dt><code>-t --torrent </code><i>all | active | id | torrent-hash</i></dt>
<dd> Set the current torrent(s) for use by subsequent options. The literal <i>all</i> will apply following requests to all torrents; the literal <i>active</i> will apply following requests to recently-active torrents; and specific torrents can be chosen by <i>id</i> or <i>hash</i> To set more than one current torrent, join their ids together in a list, such as &quot;-t2,4,6-8&quot; to operate on the torrents whose IDs are 2, 4, 6, 7, and 8.</dd>
<dt><code>--trash-torrent</code></dt>
<dd> Delete torrents after adding</dd>
<dt><code>--no-trash-torrent</code></dt>
<dd> Do not delete torrents after adding</dd>
<dt><code>-hl --honor-session</code></dt>
<dd> Make the current torrent(s) honor the session limits.</dd>
<dt><code>-HL --no-honor-session</code></dt>
<dd> Make the current torrent(s) not honor the session limits.</dd>
<dt><code>-u --uplimit </code><i>limit</i></dt>
<dd> Limit the maximum upload speed to <i>limit</i> kB/s. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd>
<dt><code>-U --no-uplimit</code></dt>
<dd> Disable upload speed limits.</dd>
<dt><code>--utp</code></dt>
<dd> Enable uTP for peer connections.</dd>
<dt><code>--no-utp</code></dt>
<dd> Disable uTP for peer connections. If current torrent(s) are selected this operates on them. Otherwise, it changes the global setting.</dd>
<dt><code>-v --verify</code></dt>
<dd> Verify the current torrent(s)</dd>
<dt><code>-V --version</code></dt>
<dd> Show version number and exit</dd>
<dt><code>-w --download-dir </code><i>directory</i></dt>
<dd> When used in conjunction with &#8211;add, set the new torrent&#8217;s download folder. Otherwise, set the default download folder.</dd>
<dt><code>-x --pex</code></dt>
<dd> Enable peer exchange (PEX).</dd>
<dt><code>-X --no-pex</code></dt>
<dd> Disable peer exchange (PEX).</dd>
<dt><code>-y --lds</code></dt>
<dd> Enable local peer discovery (LPD).</dd>
<dt><code>-Y --no-lds</code></dt>
<dd> Disable local peer discovery (LPD).</dd>
<dt><code>-pi --peer-info</code></dt>
<dd> List the current torrent&#8217;s connected peers. In the `status&#8217; section of the list, the following shorthand is used:</dd>
<dt><code>--blocklist-update</code></dt>
<dd> Update blocklist from URL specified in remote client&#8217;s settings with <i>blocklist-url</i> key.</dd></dl>
</dl>
</dl>
<h2>EXAMPLES</h2>
<p> List all torrents: </p>
<blockquote>
<pre>
$ transmission-remote -l
</pre>
</blockquote>
<p> List all active torrents: </p>
<blockquote>
<pre>
$ transmission-remote -tactive -l
</pre>
</blockquote>
<p> Set download and upload limits to 400 kB/sec and 60 kB/sec: </p>
<blockquote>
<pre>
$ transmission-remote -d400 -u60
$ transmission-remote --downlimit=400 --uplimit=60
</pre>
</blockquote>
<p> Set alternate download and upload limits to 100 kB/sec and 20 kB/sec: </p>
<blockquote>
<pre>
$ transmission-remote -asd100 -asu20
$ transmission-remote --alt-speed-downlimit=100 --alt-speed-uplimit=20
</pre>
</blockquote>
<p> Set the scheduler to use the alternate speed limits on weekdays between 10AM and 11PM </p>
<blockquote>
<pre><code>
$ transmission - remote-- alt - speed - time - begin = 1000 $ transmission - remote-- alt - speed - time - end = 2300 $ transmission - remote-- alt - speed - days = 1 - 5 $ transmission - remote-- alt - speed - scheduler
</code></pre>
</blockquote>
<p> List all torrents&#8217; IDs and states: </p>
<blockquote>
<pre>
$ transmission-remote -l
</pre>
</blockquote>
<p> List all torrents from a remote session that requires authentication: </p>
<blockquote>
<pre>
$ transmission-remote host:9091 --auth=username:password -l
</pre>
</blockquote>
<p> Start all torrents: </p>
<blockquote>
<pre>
$ transmission-remote -tall --start
</pre>
</blockquote>
<p> Add two torrents: </p>
<blockquote>
<pre>
$ transmission-remote -a one.torrent two.torrent
</pre>
</blockquote>
<p> Add all torrents in ~/Desktop: </p>
<blockquote>
<pre>
$ transmission-remote -a ~/Desktop/*torrent
</pre>
</blockquote>
<p> Get detailed information on the torrent whose ID is &#8216;1&#8217;: </p>
<blockquote>
<pre>
$ transmission-remote -t1 -i
</pre>
</blockquote>
<p> Get a list of a torrent&#8217;s files: </p>
<blockquote>
<pre>
$ transmission-remote -t1 -f
</pre>
</blockquote>
<p> Download only its second and fourth files: </p>
<blockquote>
<pre>
$ transmission-remote -t1 -Gall -g2,4
</pre>
</blockquote>
<p> Set all torrents&#8217; first two files&#8217; priorities to high: </p>
<blockquote>
<pre>
$ transmission-remote -tall -ph1,2
</pre>
</blockquote>
<p> Set all torrents&#8217; files&#8217; priorities to normal: </p>
<blockquote>
<pre>
$ transmission-remote -tall -pnall
</pre>
</blockquote>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>http_proxy</code></dt>
<dd> Sets the proxy to use for http tracker announces.</dd></dl>
<h2>AUTHORS</h2>
<p> An -nosplit An Jordan Lee , An Josh Elsasser , An Eric Petit , and An Mitchell Livingston .</p>
<h2>SEE ALSO</h2>
<p> transmission-create1, transmission-daemon1, transmission-edit1, transmission-gtk1, transmission-qt1, transmission-remote1, transmission-show1 </p>
<p> <a rel="nofollow" href="http://www.transmissionbt.com/">http://www.transmissionbt.com/</a> </p>
