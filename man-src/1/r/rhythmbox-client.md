---

title: "rhythmbox-client(1)"
name: "rhythmbox-client"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhythmbox-client/"
description: "rhythmbox-client – controls a running instance of rhythmbox"
---

<p>rhythmbox-client – controls a running instance of rhythmbox</p> <h2>SYNOPSIS</h2>
<pre><code>rhythmbox-client [option...][file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rhythmbox-client</b> is a tool for controlling an already running instance of <b>rhythmbox.</b> It's useful for remote control scripting, adding specific files to the library from the shell, or printing details of what's playing. It also has an interactive mode, useful for controlling playback remotely via ssh. Any files specified after the option arguments will be added to the library. If the <b>--enqueue</b> option is given, the files will also be added to the play queue.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?,--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>--no-start</b></dt> 
<dd>Do not start a new instance of rhythmbox</dd> 
<dt><b>--quit</b></dt> 
<dd>Quit rhythmbox</dd> 
<dt><b>-i,--interactive</b></dt> 
<dd>Start interactive mode <b>--no-present</b> Don't present an existing rhythmbox window</dd> 
<dt><b>--next</b></dt> 
<dd>Jump to next song</dd> 
<dt><b>--previous</b></dt> 
<dd>Jump to previous song</dd> 
<dt><b>--play</b></dt> 
<dd>Resume playback if currently paused</dd> 
<dt><b>--pause</b></dt> 
<dd>Pause playback if currently playing</dd> 
<dt><b>--play-pause</b></dt> 
<dd>Toggle play/pause mode</dd> 
<dt><b>--stop</b></dt> 
<dd>Stop playback if currently playing</dd> 
<dt><b>--play-uri=</b><i>URI</i></dt> 
<dd>Play a specified URI, importing it if necessary</dd> 
<dt><b>--enqueue</b></dt> 
<dd>Add specified tracks already in the library to the play queue</dd> 
<dt><b>--clear-queue</b></dt> 
<dd>Empty the play queue before adding new tracks</dd> 
<dt><b>--print-playing</b></dt> 
<dd>Print the title and artist of the playing song</dd> 
<dt><b>--print-playing-format=</b><i>format</i></dt> 
<dd>Print formatted details of the song (see <small><b>FORMAT OPTIONS</b></small> below).</dd> 
<dt><b>--set-volume</b></dt> 
<dd>Set the playback volume</dd> 
<dt><b>--volume-up</b></dt> 
<dd>Increase the playback volume</dd> 
<dt><b>--volume-down</b></dt> 
<dd>Decrease the playback volume</dd> 
<dt><b>--print-volume</b></dt> 
<dd>Print the current playback volume</dd> 
<dt><b>--select-source=</b><i>URI</i></dt> 
<dd>Select the source corresponding to a URI (device or mount point)</dd> 
<dt><b>--activate-source=</b><i>URI</i></dt> 
<dd>Select the source corresponding to a URI (device or mount point) and start playing from it if not already playing.</dd> 
<dt><b>--play-source=</b><i>URI</i></dt> 
<dd>Select the source corresponding to a URI (device or mount point) and start playing from it.</dd>
</dl> <h2>FORMAT OPTIONS</h2>
<dl> 
<dt>%at</dt> 
<dd>album title</dd> 
<dt>%aa</dt> 
<dd>album artist</dd> 
<dt>%aA</dt> 
<dd>album artist (lowercase)</dd> 
<dt>%as</dt> 
<dd>album artist sortname</dd> 
<dt>%aS</dt> 
<dd>album artist sortname (lowercase)</dd> 
<dt>%ay</dt> 
<dd>album year</dd> 
<dt>%ag</dt> 
<dd>album genre</dd> 
<dt>%aG</dt> 
<dd>album genre (lowercase)</dd> 
<dt>%an</dt> 
<dd>album disc number</dd> 
<dt>%aN</dt> 
<dd>album disc number, zero padded</dd> 
<dt>%st</dt> 
<dd>stream title</dd> 
<dt>%tn</dt> 
<dd>track number (i.e 8)</dd> 
<dt>%tN</dt> 
<dd>track number, zero padded (i.e 08)</dd> 
<dt>%tt</dt> 
<dd>track title</dd> 
<dt>%ta</dt> 
<dd>track artist</dd> 
<dt>%tA</dt> 
<dd>track artist (lowercase)</dd> 
<dt>%ts</dt> 
<dd>track artist sortname</dd> 
<dt>%tS</dt> 
<dd>track artist sortname (lowercase)</dd> 
<dt>%td</dt> 
<dd>track duration</dd> 
<dt>%te</dt> 
<dd>track elapsed time</dd> 
<dt>Variables can be combined using quotes. For example &quot;%tn %aa %tt&quot;, will print</dt> 
<dd>the track number followed by the artist and the title of the track.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Sven Arvidsson &lt;sa@whiz.se&gt;, for the Debian system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rhythmbox/">rhythmbox</a></b>(1).</p>
