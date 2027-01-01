---
title: "gpsh(1)"
name: "gpsh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsh/"
description: "gpsh – select audio files by name and play them"
---

<p>gpsh – select audio files by name and play them</p> <h2>Syntax</h2>
<p><b>gpsh</b> [<b>-F</b> <i>index.m9u</i>] [<b>-OM,</b><i>opt</i>] [<b>-blvxz</b>] <i>patterns</i>...</p> <h2>Description</h2>
<p>gpsh is a utility that will search the current directory for audio/video files by matching their path and filename with regular expression patterns presented on the command line, and feeding them to a multimedia player. gpsh is capable of reading special tracklist files which contain subtrack names and their associated time positions.</p>
<p>When no pattern is given, all entries are selected. By default, all entries which matched a particular pattern are played back in random order, but order between patterns is retained.</p> <h2>Options</h2>
<dl> 
<dt><b>-F</b> <i>index.m9u</i></dt> 
<dd>Give the path to the master index file. It is just a dump of the internal array state in Perl form, so M9U is not exactly a format of its own. This index contains: filename, and title and offset (for subtracks inside mixes).</dd> 
<dt><b>-OM,</b><i>mplayer_opt</i></dt> 
<dd>Pass an extra argument to mplayer.</dd> 
<dt><b>-b</b></dt> 
<dd>Do index rebuild in foreground.</dd> 
<dt><b>-l</b></dt> 
<dd>Only grep the database.</dd> 
<dt><b>-v</b></dt> 
<dd>Do print the playlist (can be very long).</dd> 
<dt><b>-x</b></dt> 
<dd>Ignore subtracks in a mix, and also avoid reindexing of VBR files.</dd> 
<dt><b>-z</b></dt> 
<dd>Do not shuffle the play queue / play back in lexicographic order.</dd> 
<dt><b>--loop</b> <i>n</i></dt> 
<dd>Passes the -loop option to mplayer. Note that the option has <b>two</b> dashes for gpsh.</dd>
</dl> <h2>Index</h2>
<p>gpsh keeps an index cache, and refreshes it in the background when it is older than a day. If there is no index yet, playing files will be delayed until it exists. Directories and files whose name without extension ends in &quot;_noindex&quot; will be skipped.</p> <h2>Tracklists for mixes</h2>
<p>gpsh scans all .tls files for the following pattern used to denote a subtrack in a big mix of the same basename:</p>
<p>/^\[(?:(+):)?(+):(+)\](.*)/</p>
<p>Example: Audio file: &quot;DJ Doboy - Trancequility volume 01.mp3&quot;, Tracklist: &quot;DJ Doboy - Trancequility volume 01.tls&quot;, TL content: &quot;[48:29] Paul van Dyk - For an angel&quot;.</p> <h2>Regex search</h2>
<p>gpsh uses a Perl regular expression search across file name (mix name, if any) and subtrack name.</p>
<p>Example: gpsh 'doboy.*trancequility.*paul.van.dyk'</p>
<p>Would cause gpsh to search for all PVD tracks in Doboy's Trancequility mixes. mplayer will be invoked on &quot;DJ Doboy - Trancequility volume 01.mp3&quot; with automatic seeking to position 48:29, for example.</p> <h2>Extra options</h2>
<p>gpsh -OM,-af-clr chillout</p>
<p>Will invoke mplayer instances with the &quot;-af-clr&quot; option.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
