---

title: "rhythmbox-client(1)"
name: "rhythmbox-client"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhythmbox-client/"
description: "rhythmbox-client – controls a running instance of rhythmbox"
---

<p> rhythmbox-client &#8211; controls a running instance of rhythmbox </p>
<h2>SYNOPSIS</h2>
<p> <code>rhythmbox-client</code> [<i>option&#8230;</i>]<i>[</i>file&#8230;<i>]</i></p>
<h2>DESCRIPTION</h2>
<p> <code>rhythmbox-client</code> is a tool for controlling an already running instance of <code>rhythmbox. </code> It&#8217;s useful for remote control scripting, adding specific files to the library from the shell, or printing details of what&#8217;s playing. It also has an interactive mode, useful for controlling playback remotely via ssh. Any files specified after the option arguments will be added to the library. If the <code>--enqueue</code> option is given, the files will also be added to the play queue.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-?,--help</code></dt>
<dd> Show help options</dd>
<dt><code>--debug</code></dt>
<dd> Enable debug output</dd>
<dt><code>--no-start</code></dt>
<dd> Do not start a new instance of rhythmbox</dd>
<dt><code>--quit</code></dt>
<dd> Quit rhythmbox</dd>
<dt><code>-i,--interactive</code></dt>
<dd> Start interactive mode <code>--no-present</code> Don&#8217;t present an existing rhythmbox window</dd>
<dt><code>--next</code></dt>
<dd> Jump to next song</dd>
<dt><code>--previous</code></dt>
<dd> Jump to previous song</dd>
<dt><code>--play</code></dt>
<dd> Resume playback if currently paused</dd>
<dt><code>--pause</code></dt>
<dd> Pause playback if currently playing</dd>
<dt><code>--play-pause</code></dt>
<dd> Toggle play/pause mode</dd>
<dt><code>--stop</code></dt>
<dd> Stop playback if currently playing</dd>
<dt><code>--play-uri=URI</code></dt>
<dd> Play a specified URI, importing it if necessary</dd>
<dt><code>--enqueue</code></dt>
<dd> Add specified tracks already in the library to the play queue</dd>
<dt><code>--clear-queue</code></dt>
<dd> Empty the play queue before adding new tracks</dd>
<dt><code>--print-playing</code></dt>
<dd> Print the title and artist of the playing song</dd>
<dt><code>--print-playing-format=format</code></dt>
<dd> Print formatted details of the song (see <code>FORMAT OPTIONS</code>  below).</dd>
<dt><code>--set-volume</code></dt>
<dd> Set the playback volume</dd>
<dt><code>--volume-up</code></dt>
<dd> Increase the playback volume</dd>
<dt><code>--volume-down</code></dt>
<dd> Decrease the playback volume</dd>
<dt><code>--print-volume</code></dt>
<dd> Print the current playback volume</dd>
<dt><code>--select-source=URI</code></dt>
<dd> Select the source corresponding to a URI (device or mount point)</dd>
<dt><code>--activate-source=URI</code></dt>
<dd> Select the source corresponding to a URI (device or mount point) and start playing from it if not already playing.</dd>
<dt><code>--play-source=URI</code></dt>
<dd> Select the source corresponding to a URI (device or mount point) and start playing from it.</dd></dl>
<h2>FORMAT OPTIONS</h2>
<dl>
<dt>%at</dt>
<dd> album title</dd>
<dt>%aa</dt>
<dd> album artist</dd>
<dt>%aA</dt>
<dd> album artist (lowercase)</dd>
<dt>%as</dt>
<dd> album artist sortname</dd>
<dt>%aS</dt>
<dd> album artist sortname (lowercase)</dd>
<dt>%ay</dt>
<dd> album year</dd>
<dt>%ag</dt>
<dd> album genre</dd>
<dt>%aG</dt>
<dd> album genre (lowercase)</dd>
<dt>%an</dt>
<dd> album disc number</dd>
<dt>%aN</dt>
<dd> album disc number, zero padded</dd>
<dt>%st</dt>
<dd> stream title</dd>
<dt>%tn</dt>
<dd> track number (i.e 8)</dd>
<dt>%tN</dt>
<dd> track number, zero padded (i.e 08)</dd>
<dt>%tt</dt>
<dd> track title</dd>
<dt>%ta</dt>
<dd> track artist</dd>
<dt>%tA</dt>
<dd> track artist (lowercase)</dd>
<dt>%ts</dt>
<dd> track artist sortname</dd>
<dt>%tS</dt>
<dd> track artist sortname (lowercase)</dd>
<dt>%td</dt>
<dd> track duration</dd>
<dt>%te</dt>
<dd> track elapsed time</dd>
<dt>Variables can be combined using quotes. For example &quot;%tn %aa %tt&quot;, will print the track number followed by the artist and the title of the track.</dt>
</dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Sven Arvidsson &lt;sa [at] whiz.se&gt;, for the Debian system (but may be used by others).</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-rhythmbox/">rhythmbox</a></code>(1). </p>
