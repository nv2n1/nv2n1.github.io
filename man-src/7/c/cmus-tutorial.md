---
title: "cmus-tutorial(7)"
name: "cmus-tutorial"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmus-tutorial/"
description: "cmus – C* Music Player tutorial"
---

<p>cmus – C* Music Player tutorial</p> <h2>CONTENTS</h2>
<p>Step 1: Starting Cmus</p>
<p>Step 2: Adding Music</p>
<p>Step 3: Playing Tracks From The Library</p>
<p>Step 4: Managing The Queue</p>
<p>Step 5: The Playlists</p>
<p>Step 6: Find that track</p>
<p>Step 7: Customization</p>
<p>Step 8: Quit</p>
<p>Step 9: Further Reading</p> <h2>Step 1: Starting Cmus</h2>
<p>When you first launch cmus (just type <i>cmus</i> in a terminal and press Enter) it will open to the album/artist view, which looks something like this:</p>

<pre>+---------------------------------------------------------------------+
| Library                    Empty (use :add)                         |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                                                                     |
| . 00:00                                       library | 100% | C    |
|                                                                     |
+---------------------------------------------------------------------+</pre>
<p>This is the view where your artists and albums will be displayed.</p> <h2>Step 2: Adding Music</h2>
<p>Press <b>5</b> to switch to the file-browser view so we can add some music. You should see something like this:</p>

<pre>+---------------------------------------------------------------------+
| Browser - /home/jasonwoof                                           |
| ../                                                                 |
| Desktop/                                                            |
| MySqueak/                                                           |
| audio-projects/                                                     |
| audio/                                                              |
| bin/                                                                |
| config/                                                             |
|                                                                     |
| . 00:00                                       library | 100% | C    |
|                                                                     |
+---------------------------------------------------------------------+</pre>
<p>Now, use the arrow keys, Enter and Backspace to navigate to where you have audio files stored. To add music to your cmus library, use the arrow keys to highlight a file or folder, and press <b>a</b>. When you press <b>a</b> cmus will move you to the next line down (so that it is easy to add a bunch of files/folders in a row) and start adding the file/folder you pressed <b>a</b> on to your library. This can take a while if you added a folder with a lot in it. As files are added, you will see the second time in the bottom right go up. This is the total duration of all the music in the cmus library.</p>
<p>Note: cmus does not move, duplicate or change your files. It just remembers where they are and caches the metadata (duration, artist, etc.)</p>
<p>Just to be on the safe side, let's save. Type <b>:save</b> and press Enter.</p>
<p>Note: Cmus automatically saves your settings and library and everything when you quit, so you probably won't use the save command much.</p> <h2>Step 3: Playing Tracks From The Library</h2>
<p>Press <b>2</b> to go to the simple library view. You should see something like this:</p>

<pre>+---------------------------------------------------------------------+
| Library - 31 tracks (1:35:11) sorted by albumartist date album dis… |
| Flying Lizards         . Money (That's What I Want)           02:31 |
| Jason Woofenden        . VoR Theme                       2009 01:20 |
| Keali'i Reichel      06. Wanting Memories                1994 04:28 |
| Molly Lewis            . Tom Cruise Crazy                     03:13 |
| NonMemory              . pista1                          2009 03:18 |
| NonMemory            01. pista1                    2009-04-21 04:13 |
| Ray Charles          06. Halleluja I Love Her So              02:33 |
|                                                                     |
| . 00:00                           artist from library | 100% | C    |
|                                                                     |
+---------------------------------------------------------------------+</pre>
<p>Use the up and down arrow keys to select a track you'd like to hear, and press Enter to play it. Here are some keys to control playback:</p>
<p>Press <b>c</b> to pause/unpause. Press right/left to seek by 10 seconds. Press <b>,</b>/<b>.</b> seek backwards/forwards one minute. Press <b>z</b> to play the previous track and <b>b</b> to play the next track.</p>
<p>cmus has some great options to control what plays next (if anything) when the track ends. The state of these settings is shown in the bottom right corner. The first of these shows what collection of tracks we are playing (shown here as &quot;artist from library&quot;). Press <b>m</b> to cycle through the different options for this setting. To the right of that (past the volume) cmus shows the state of four toggles. Only toggles which are &quot;on&quot; are shown, so now we only see the <b>C</b>. Here are the toggles:</p>
<p>[C]ontinue</p>
<p> <br/> If this is off, cmus will always stop at the end of the track. You can toggle this setting by pressing <b>shift-C</b>.</p>
<p>[F]ollow</p>
<p> <br/> If this is on, cmus will select the currently playing track on track change. Press <b>f</b> to toggle this option.</p>
<p>[R]epeat</p>
<p> <br/> If this is on (and continue is on), when cmus reaches the end of the group of tracks you're playing (selected with the <b>m</b> key) it will start again from the beginning. Press <b>r</b> to toggle this setting.</p>
<p>[S]huffle or [&amp;]lbum shuffle</p>
<p> <br/> If this is 'S', cmus will choose a random order to play all tracks once, while '&amp;' will do the same for whole albums. Press <b>s</b> to toggle this option.</p> <h2>Step 4: Managing The Queue</h2>
<p>Lets say you're listening to a song, and you want to select which song will play next, without interrupting the currently playing song. No problem! Just go to the song you want to hear next (in any of the views) and press <b>e</b>. The queue is FIFO, meaning if you queue up another track, it will play after the one you already had queued up.</p>
<p>Note: The queue is not affected by the &quot;shuffle&quot; option described above.</p>
<p>Press <b>4</b> to view/edit the queue. This view works and looks a lot like the simple library view. The main difference is that you can change the order of the tracks with the <b>p</b> and <b>P</b> keys. You can press <b>shift-D</b> to remove a track from the queue.</p>
<p>When cmus is ready to play another track (it's reached the end of a track and the &quot;continue&quot; setting is on) it will remove the top entry from the queue and start playing it.</p> <h2>Step 5: The Playlists</h2>
<p>The playlists work like another set of libraries (like view <b>2</b>) except that (like the queue) you manually set the order of the tracks. This can be quite useful if you want to create a mix of specific tracks or if you want to listen to an audio book without having the chapters play when you're playing from the library.</p>
<p>The playlists are on view <b>3</b>. But before we go there, let's add some tracks. Press <b>2</b> to go to the simple library view, go to a track you want and press <b>y</b> to add it to a playlist. The only visual feedback you'll get that anything happened is that the highlight will move down one row. Add a few more so you have something to work with.</p>
<p>Now press <b>3</b> to go to the playlist. You should see something like this:</p>

<pre>+---------------------------------------------------------------------+
| Playlist                   Default                            11:32 |
| * Default                | Flying Lizards     . Money (Th...  02:31 |
|                          | Jason Woofenden    . VoR T... 2009 01:20 |
|                          | Keali'i Reichel  06. Wanti... 1994 04:28 |
|                          | Molly Lewis        . Tom Cruis...  03:13 |
|                          |                                          |
|                          |                                          |
|                          |                                          |
|                                                                     |
| . 00:00                                       library | 100% | C    |
|                                                                     |
+---------------------------------------------------------------------+</pre>
<p>Just like the queue, you can use the <b>p</b>, <b>P</b> and <b>D</b> keys to move and delete tracks from the playlist.</p>
<p>Note: Changing the view (e.g. by pressing <b>3</b>) does not affect what cmus will play next. To put cmus into &quot;play from the playlist&quot; mode, press Enter on one of the tracks in the playlist. To switch modes without interrupting the currently-playing song, you can press <b>shift-M</b>.</p> <h2>Step 6: Find that track</h2>
<p>This step shows various ways you can find track(s) you're looking for.</p>
<p>Search: Press <b>2</b> to be sure you're on the simple library view, then press <b>/</b> to start a search. Type a word or two from the track you're looking for. cmus will search for tracks that have all those words in them. Press enter to get the keyboard out of the search command, and <b>n</b> to find the next match.</p>
<p>Tree View: Press <b>1</b> to select the tree view. Scroll to the artist, press <b>space</b> to show their albums, scroll to the album you want, then press tab so the keyboard controls the right column. Press tab again to get back to the left column.</p>
<p>Filters: See the reference manual (see Further Reading below) for a detailed description on how to quickly (and temporarily) hide most of your music.</p> <h2>Step 7: Customization</h2>
<p>Cmus has some very cool settings you can tweak, like changing the way tracks are displayed (e.g. to display disk numbers), enabling replaygain support or changing the keybindings.</p>
<p>Press <b>7</b> for a quick overview of the current keybindings and settings.</p>
<p>To change a setting or keybind, just select it (up/down keys) and press enter. This will put the command for the current setting in the command line (bottom left of your screen), which you can edit to put in a new value/key.</p>
<p>Please see the reference manual (see Further Reading below) for a detailed description of all the commands and settings available.</p> <h2>Step 8: Quit</h2>
<p>When you're done, type <b>:q</b> and press Enter to quit. This will save your settings, library, playlist and queue.</p> <h2>Step 9: Further Reading</h2>
<p>Cmus comes with a great reference manual. Now that you've got the basics down it should be intelligible. Try <b>man cmus</b> in a terminal. If that's not installed, try opening up <i>cmus.txt</i> from the <i>Doc</i> directory, or read the latest version online:</p>
<p><i>https://github.com/cmus/cmus/blob/master/Doc/cmus.txt</i></p>
<p>There are more commands and features not covered here like loading and saving playlists, controlling cmus remotely with <i>cmus-remote</i>, etc.</p>
