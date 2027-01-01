---

title: "quodlibet(1)"
name: "quodlibet"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quodlibet/"
description: "quodlibet – audio library manager and player"
---

<p>quodlibet – audio library manager and player</p> <h2>SYNOPSIS</h2>
<pre><code>quodlibet [ --print-playing | control ]
exfalso [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p>Quod Libet is a music management program. It provides several different ways to view your audio library, as well as support for Internet radio and audio feeds. It has extremely flexible metadata tag editing and searching capabilities.</p>
<p>This manual page is only a short reference for Quod Libet. Complete documentation is available at <i>https://quodlibet.readthedocs.io/en/latest/guide/index.html</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--add-location<b>=</b></b><i><b>&lt;location&gt;</b></i></dt> 
<dd>Add a file or directory to the library</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information</dd> 
<dt><b>--enqueue<b>=</b></b><i><b>&lt;filename|query&gt;</b></i></dt> 
<dd>Enqueue a filename or query results</dd> 
<dt><b>--enqueue-files<b>=</b></b><i><b>&lt;filename[,filename..]&gt;</b></i></dt> 
<dd>Enqueue comma-separated files</dd> 
<dt><b>--filter</b><i> &lt;tag=value&gt;</i></dt> 
<dd>Filter on a tag value</dd> 
<dt><b>--focus</b></dt> 
<dd>Focus the running player</dd> 
<dt><b>--force-previous</b></dt> 
<dd>Jump to previous song</dd> 
<dt><b>--help</b></dt> 
<dd>Display brief usage information</dd> 
<dt><b>--hide-window</b></dt> 
<dd>Hide main window</dd> 
<dt><b>--list-browsers</b></dt> 
<dd>List available browsers</dd> 
<dt><b>--next</b></dt> 
<dd>Jump to next song</dd> 
<dt><b>--no-plugins</b></dt> 
<dd>Start without plugins</dd> 
<dt><b>--open-browser<b>=</b></b><i><b>BrowserName</b></i></dt> 
<dd>Open a new browser</dd> 
<dt><b>--pause</b></dt> 
<dd>Pause playback</dd> 
<dt><b>--play</b></dt> 
<dd>Start playback</dd> 
<dt><b>--play-file<b>=</b></b><i><b>filename</b></i></dt> 
<dd>Play a file</dd> 
<dt><b>--play-pause</b></dt> 
<dd>Toggle play/pause mode</dd> 
<dt><b>--previous</b></dt> 
<dd>Jump to previous song if near the beginning, otherwise restart</dd> 
<dt><b>--print-playing</b></dt> 
<dd>Print out information about the currently playing song. You may provide in a string like the kind described in the RENAMING FILES section below.</dd> 
<dt><b>--print-playlist</b></dt> 
<dd>Print the current playlist</dd> 
<dt><b>--print-query<b>=</b></b><i><b>&lt;query&gt;</b></i></dt> 
<dd>Print filenames of results of query</dd> 
<dt><b>--print-query-text</b></dt> 
<dd>Print the active text query</dd> 
<dt><b>--print-queue</b></dt> 
<dd>Print the contents of the queue</dd> 
<dt><b>--query<b>=</b></b><i><b>search-string</b></i></dt> 
<dd>Search your audio library</dd> 
<dt><b>--queue<b>=</b></b><i><b>&lt;on|off|t&gt;</b></i></dt> 
<dd>Show or hide the queue</dd> 
<dt><b>--quit</b></dt> 
<dd>Exit Quod Libet</dd> 
<dt><b>--random<b>=</b></b><i><b>tag</b></i></dt> 
<dd>Filter on a random value</dd> 
<dt><b>--rating<b>=</b></b><i><b>&lt;[+|-]0.0..1.0&gt;</b></i></dt> 
<dd>Set rating of playing song</dd> 
<dt><b>--rating-down</b></dt> 
<dd>Decrease rating of playing song by one star</dd> 
<dt><b>--rating-up</b></dt> 
<dd>Increase rating of playing song by one star</dd> 
<dt><b>--refresh</b></dt> 
<dd>Refresh and rescan library</dd> 
<dt><b>--repeat<b>=</b></b><i><b>&lt;off|on|t&gt;</b></i></dt> 
<dd>Turn repeat off, on, or toggle</dd> 
<dt><b>--repeat-type<b>=</b></b><i><b>&lt;current|all|one|off&gt;</b></i></dt> 
<dd>Repeat the currently playing song, the current list, stop after one song, or turn repeat off</dd> 
<dt><b>--run</b></dt> 
<dd>Start Quod Libet if it isn't running</dd> 
<dt><b>--seek<b>=</b></b><i><b>&lt;[+|-][HH:]MM:SS&gt;</b></i></dt> 
<dd>Seek within the playing song</dd> 
<dt><b>--set-browser<b>=</b></b><i><b>BrowserName</b></i></dt> 
<dd>Set the current browser</dd> 
<dt><b>--show-window</b></dt> 
<dd>Show main window</dd> 
<dt><b>--shuffle<b>=</b></b><i><b>&lt;off|on|t&gt;</b></i></dt> 
<dd>Turn shuffle off, on, or toggle</dd> 
<dt><b>--shuffle-type<b>=</b></b><i><b>&lt;random|weighted|off&gt;</b></i></dt> 
<dd>Set the shuffle type to be random, to prefer higher rated songs, or turn shuffle off</dd> 
<dt><b>--start-hidden</b></dt> 
<dd>Don't show any windows on start</dd> 
<dt><b>--start-playing</b></dt> 
<dd>Begin playing immediately</dd> 
<dt><b>--status</b></dt> 
<dd>Print playing status</dd> 
<dt><b>--stop</b></dt> 
<dd>Stop playback</dd> 
<dt><b>--stop-after<b>=</b></b><i><b>&lt;0|1|t&gt;</b></i></dt> 
<dd>Stop after the playing song</dd> 
<dt><b>--toggle-window</b></dt> 
<dd>Toggle main window visibility</dd> 
<dt><b>--unfilter</b></dt> 
<dd>Remove active browser filters</dd> 
<dt><b>--unqueue<b>=</b></b><i><b>&lt;filename|query&gt;</b></i></dt> 
<dd>Unqueue a file or query</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright</dd> 
<dt><b>--volume<b>=</b></b><i><b>&lt;[+|-]0..100&gt;</b></i></dt> 
<dd>Set the volume</dd> 
<dt><b>--volume-down</b></dt> 
<dd>Turn down the volume</dd> 
<dt><b>--volume-up</b></dt> 
<dd>Turn up the volume</dd> 
<dt><b>--with-pattern<b>=</b></b><i><b>&lt;pattern&gt;</b></i></dt> 
<dd>Set the output format of the --print-playing, --print-playlist, --print-query, and --print-queue commands. You may provide in a tag-pattern string like the kind described in the RENAMING FILES section below.</dd>
</dl><h2>ALBUM COVERS</h2>
<p>Album covers should be put in the same directory as the songs they apply to, and have &quot;folder&quot;, &quot;front&quot;, or &quot;cover&quot; in their filenames. If you want to store multiple albums in the same directory but keep distinct cover images, the name of the appropriate image file must contain the labelid tag value, e.g. COCX-32760 cover.jpg.</p> <h2>TIED TAGS</h2>
<p>Many places in Quod Libet allow you to use &quot;tied tags&quot;. Tied tags are two tag names joined together with a &quot;~&quot; like &quot;title~version&quot; or &quot;album~part&quot;. Tied tags result in &quot;nice&quot; displays even when one of the tags is missing; for example, &quot;title~version&quot; will result in Title - Version when a version tag is present, but only Title when one isn't. You can tie any number of tags together.</p> <h2>SEARCH SYNTAX</h2>
<p>All of Quod Libet's search boxes support advanced searches of the following forms:</p>

<pre>tag = value
tag = !value
tag = &quot;value&quot;
tag = /value/
tag = &amp;(value1, value2)
tag = |(value1, value2)
!tag = value
|(tag1 = value1, tag2 = value2)
&amp;(tag1 = value1, tag2 = value2)
#(numerictag &lt; value)
#(numerictag = value)
#(numerictag &gt; value)</pre>

<p>The 'c' postfix on strings or regular expressions makes the search case-sensitive. Numeric values may be given as integers, floating-point numbers, MM:SS format, or simple English, e.g. &quot;3 days&quot;, &quot;2 hours&quot;.</p>
<p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/searching.html</i>.</p>
<p>All internal tags begin with a ~ character. Non-numeric internal tags are ~basename, ~dirname, ~filename, ~format, ~length, ~people, and ~rating. Numeric internal tags are ~#added, ~#bitrate, ~#disc, ~#lastplayed, ~#laststarted, ~#length, ~#mtime, ~#playcount, ~#skipcount, and ~#track.</p>
<p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/tags/internal_tags.html</i>.</p> <h2>RENAMING FILES</h2>
<p>Quod Libet allows you to rename files based on their tags. In some cases you may wish to alter the filename depending on whether some tags are present or missing, in addition to their values. A common pattern might be</p>
<p><b>&lt;tracknumber&gt;. &lt;title~version&gt;</b></p>
<p>You can use a '|' to only text when a tag is present:</p>
<p><b>&lt;tracknumber|&lt;tracknumber&gt;. &gt;&lt;title~version&gt;</b></p>
<p>You can also specify literal text to use if the tag is missing by adding another '|':</p>
<p><b>&lt;album|&lt;album&gt;|No Album&gt; - &lt;title&gt;</b></p>
<p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/renaming_files.html</i>.</p> <h2>AUDIO BACKENDS</h2>
<p>Quod Libet uses GStreamer for audio playback. It tries to read your GConf GStreamer configuration, but if that fails it falls back to osssink. You can change the pipeline option in ~/.quodlibet/config to use a different sink, or pass options to the sink. For example, you might use esdsink or alsasink device=hw:1.</p>
<p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/playback/backends.html</i>.</p> <h2>FILES</h2> <dl> 
<dt><b>~/.quodlibet/songs</b></dt> 
<dd>A pickled Python dict of cached metadata. Deleting this file will remove all songs from your library.</dd> 
<dt><b>~/.quodlibet/config</b></dt> 
<dd>Quod Libet's configuration file. This file is overwritten when Quod Libet exits.</dd> 
<dt><b>~/.quodlibet/current</b></dt> 
<dd>A &quot;key=value&quot; file containing information about the currently playing song.</dd> 
<dt><b>~/.quodlibet/control</b></dt> 
<dd>A FIFO connected to the most-recently-started instance of the program. --next, --previous, etc., use this to control the player.</dd> 
<dt><b>~/.quodlibet/plugins/</b></dt> 
<dd>Put plugins here.</dd> 
<dt><b>~/.quodlibet/browsers/</b></dt> 
<dd>Put custom library browsers here.</dd>
</dl><p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/interacting.html</i>.</p> <h2>BUGS</h2>
<p>See <i>https://github.com/quodlibet/quodlibet/issues</i> for a list of all currently open bugs and feature requests.</p> <h2>AUTHORS</h2>
<p>Joe Wreschnig and Michael Urman are the primary authors of Quod Libet.</p> <h2>SEE ALSO</h2>
<pre><i>https://quodlibet.readthedocs.io/en/latest/guide/</i>,
<i>https://quodlibet.readthedocs.io/en/latest/guide/faq.html</i>,
<b>regex</b>(7), <b>gst-launch</b>(1)</pre>
