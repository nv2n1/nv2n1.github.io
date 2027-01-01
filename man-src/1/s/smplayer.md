---

title: "smplayer(1)"
name: "smplayer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smplayer/"
description: "SMPlayer – The best GUI frontend for MPlayer"
---

<p>SMPlayer – The best GUI frontend for MPlayer</p> <h2>SYNOPSIS</h2>
<pre><code>smplayer [-minigui] [-mpcgui] [-defaultgui] [-config-path &lt;directory&gt;] [-send-action &lt;action_name&gt;] [-actions &lt;action_list&gt;] [[-no]-close-at-end] [[-no]-fullscreen] [-sub &lt;subtitle_file&gt;] [-pos &lt;x&gt; &lt;y&gt;] [-size &lt;width&gt; &lt;height&gt;] [-add-to-playlist] [-disable-server] [-help|--help|-h|-?] [&lt;media1&gt;] [&lt;media2&gt;]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>SMPlayer is a GUI media player based on Qt, using <b><a href="/docs/linux/man/1-mplayer/">mplayer</a></b>(1) as its backend.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-minigui</b></dt> 
<dd>Open the mini GUI instead of the default one.</dd> 
<dt><b>-mpcgui</b></dt> 
<dd>Open the mpc GUI instead of the default one.</dd> 
<dt><b>-defaultgui</b></dt> 
<dd>Open the default gui.</dd> 
<dt><b>-config-path &lt;directory&gt;</b></dt> 
<dd>Specify the directory for the configuration files (smplayer.ini, smplayer_files.ini...).</dd> 
<dt><b>-send-action &lt;action_name&gt;</b></dt> 
<dd>Try to make a connection to another running instance and send to it the specified action.</dd>
<dd><i>Example</i>: smplayer -send-action pause</dd> 
 
<dd>The rest of options (if any) will be ignored and the application will exit. It will return 0 on success or -1 on failure.</dd></dl>
<dl> 
<dt><b>-actions &lt;action_list&gt;</b></dt> 
<dd>&lt;action_list&gt; is a list of actions separated by spaces. The actions will be executed just after loading the file (if any) in the same order as input. For switchable actions you can pass true or false as parameter.</dd>
<dd><i>Example</i>: smplayer -actions.br &quot;fullscreen compact true&quot;</dd> 
 
<dd>Quotes are necessary in case you pass more than one action.</dd></dl>
<dl> 
<dt><b>-close-at-end</b></dt> 
<dd>Close the main window when the file/playlist finishes.</dd> 
<dt><b>-no-close-at-end</b></dt> 
<dd>Do not close the main window when the file/playlist finishes.</dd> 
<dt><b>-fullscreen</b></dt> 
<dd>Play the video in fullscreen mode.</dd> 
<dt><b>-no-fullscreen</b></dt> 
<dd>Play the video in windowed mode.</dd> 
<dt><b>-sub</b></dt> 
<dd>Specify the subtitle file to be loaded (for the first video only).</dd> 
<dt><b>-pos &lt;x&gt; &lt;y&gt;</b></dt> 
<dd>Specify the coordinates where the main window will be displayed.</dd> 
<dt><b>-size &lt;width&gt; &lt;height&gt;</b></dt> 
<dd>Specify the size of the main window.</dd> 
<dt><b>-h, -help, --help, -?</b></dt> 
<dd>Show the help message and then exit.</dd> 
<dt><b>-add-to-playlist</b></dt> 
<dd>If there is another instance running, the media will be added to that instance's playlist. If there is no other instance, this option will be ignored and the files will be opened in a new instance.</dd> 
<dt><b>-disable-server</b></dt> 
<dd>Disables the server used to communicate with other instances. This also disables the possibility to use a single instance.</dd> 
<dt><b>&lt;media1&gt; &lt;media2&gt; ...</b></dt> 
<dd>Any kind of file that SMPlayer can open. It can be a local file, a DVD (e.g. dvd://1), an Internet stream (e.g. mms://....) or a local playlist in format m3u or pls.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mplayer/">mplayer</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The author of SMPlayer is Ricardo Villalba &lt;ricardo@smplayer.info&gt;.</p>
<p>This manual page was written by Matvey Kozhev &lt;sikon@lucidfox.org&gt; for the Ubuntu project (but may be used by others). Has been updated by greengreat &lt;gmeildeno@gmail.com&gt; for the SMPlayer project (July 2009).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation. On Debian systems, the complete text of the GNU General Public License can be found in <b>/usr/share/common-licenses/GPL</b>. 				</p> <h2>BUGS</h2>
<p>Please submit bugs to <b>http://sourceforge.net/projects/smplayer</b>.</p>
