---
title: "mp3blaster(1)"
name: "mp3blaster"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3blaster/"
description: "mp3blaster – An interactive text-console based mp3 player."
---

<p>mp3blaster – An interactive text-console based mp3 player.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>mp3blaster</b> [<b>options</b>]</dt> 
 
<dt><b>mp3blaster</b> [<b>options</b>] [<b>file ...</b>]</dt> 
<dd>Play one or more audio files from the command-line</dd> 
<dt><b>mp3blaster</b> [<b>options</b>] <b>--list</b><i>|</i><b>-l playlist.lst</b></dt> 
<dd>Load a playlist at startup but don't start playing.</dd> 
<dt><b>mp3blaster</b> [<b>options</b>] <b>--autolist</b><i>|</i><b>-a playlist.lst</b></dt> 
<dd>Load a playlist at startup and start playing.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>Mp3blaster</i> is an interactive audio player for the text-console with unique playlist abilities no other programs offer. Its interface is at least equally powerful as those featured in GUI players, without requiring bulky graphical environments.</p>
<p>The most important feature of mp3blaster however is the playlist, which structure is comparable to that of a filesystem: Songs (files) can be grouped together in `groups' (directories). With one function, you can load all your albums as groups into mp3blaster's playlist, so that you can shuffle your albums instead of your songs. Of course, you can also load all files into the playlist and shuffle them, just like regular players.</p>
<p>The interface is described in the <b>INTERFACE ELEMENTS</b> section.</p>
<p>The configuration file is described in the <b>MP3BLASTERRC</b> section.</p>
<p>The different program modes are described in the <b>PROGRAM MODES</b> section.</p>
<p>The playlist playback modes are described in the <b>PLAYMODES</b> section.</p>
<p>Who coded this program? How to report bugs? It's in the <b>AUTHORS</b> and <b>BUGS</b> section at the end of this manual.</p>
 <h2>COMMAND-LINE PARAMETERS</h2>
<dl> 
<dt><b>--downsample,-2</b></dt> 
<dd>Downsample audio to 22Khz (necessary on some ancient soundcards, but it can also be used to use less CPU time)</dd> 
<dt><b>--8bits,-8</b></dt> 
<dd>Convert audio to 8bits (necessary on 8bit soundcards, but it can also be used to use less CPU time)</dd> 
<dt><b>--chroot=rootdir, -o=rootdir</b></dt> 
<dd>Set &lt;rootdir&gt; as mp3blaster's root dir. This affects <b>ALL</b> file operations in mp3blaster!! (including reading and writing of playlists). Note that only users with uid 0 (i.e. root) can use this option (yet). This feature should be changed so it won't require root privileges. <b>Only install it suid root if you trust all local users!!!!</b>.</dd> 
<dt><b>--config-file,-c=&lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as config-file instead of ~/.mp3blasterrc</dd> 
<dt><b>--debug, -d</b></dt> 
<dd>Log debug-info in $HOME/.mp3blaster (use this when sending bugreports!)</dd> 
<dt><b>--status-file, -f</b></dt> 
<dd>Write info on the mp3's being played to the specified file.</dd> 
<dt><b>--help,-h</b></dt> 
<dd>Gets you this nice list of command-line parameters.</dd> 
<dt><b>--mixer-device/-m=&lt;devicename&gt;</b></dt> 
<dd>Set the mixer device to use (default = /dev/mixer). For NAS audio mixing, use 'NAS'. (NOTE: NAS support doesn't work in version 3.0 or above yet)</dd> 
<dt><b>--no-mixer, -n</b></dt> 
<dd>Don't start the built-in mixer.</dd> 
<dt><b>--playmode/-p=(onegroup,allgroups,allrandom}</b></dt> 
<dd>Default playing mode is resp. Play first group only, Play all groups, Play all songs in random order.</dd> 
<dt><b>--dont-quit,-q</b></dt> 
<dd>Don't quit after playing all command-line supplied mp3's (only makes sense in combination with --autolist or files from command-line)</dd> 
<dt><b>--repeat/-R</b></dt> 
<dd>Repeat the playlist indefinitely.</dd> 
<dt><b>--runframes/-r=&lt;number&gt;</b></dt> 
<dd>Number or frames to decode in one loop. Range: 1 to 10 (default=5). On slow machines, a lower number might improve reaction time of the interface, but it's quite unlikely this will have any effect from version 3.0 on)</dd> 
<dt><b>--sound-device/-s=&lt;devicename&gt;</b></dt> 
<dd>Select the audio device you wish to use for sound playback (default /dev/dsp or /dev/audio for OpenBSD). If you want to play over NAS (Network Audio System), give the audioserver's address here (usually $DISPLAY, e.g. a host name followed by a colon and a server number, like bla.foo.com:0). (NOTE: NAS support doesn't work in version 3.0 or above yet)</dd> 
<dt><b>--threads/-t=&lt;amount&gt;</b></dt> 
<dd>Numbers of threads to use for buffering. Range is 0..500 in increments of 50. 0 threads means no buffering (thus no hiccup prevention).</dd> 
<dt><b>--version,-v</b></dt> 
<dd>Displays mp3blaster's version number.  </dd>
</dl> <h2>INTERFACE ELEMENTS</h2>
<p>Since version 3.0, mp3blaster's interface has changed drastically to make it easier to use, without losing functionality. Press '?' to get a description of all the commands within mp3blaster. You can scroll up and down this helpfile using the cursor keys and pageup/pagedown. To leave the help, press '?' again.</p>
<p>All keybindings mentioned from here on are the default keybindings. Most of them can be altered in mp3blaster's config file (see section MP3BLASTERRC)</p>
<dl> 
<dt><b>Keybindings window</b></dt> 
<dd>In the top of the screen is the keybindings window. In it you will find all keybindings that you can use in the mode mp3blaster is in at that time. If you change modes, the keybindings are dynamically updated. To scroll through this window, use '-' and '+'.  </dd> 
<dt><b>Info window</b></dt> 
<dd>This window is located directly beneath the keybindings window. It displays the global playmode (see section PLAYMODES), and the next song to be played (if appropriate). Next to it is a small window which displays technical information about the current song.  </dd> 
<dt><b>Main window</b></dt> 
<dd>This window is located directly underneath the info window. Its content is usually determined by the mode mp3blaster is in (see section PROGRAM MODES). If you're editing the playlist, the playlist is shown. In file manager mode, you will see the directory you're currently in. In help mode, the help text is being displayed.  </dd> 
<dt><b>CD-style window</b></dt> 
<dd>This is the window next to the main window. Here you will find the cd-style controls, as well as checkboxes for shuffle/repeat mode. When a song is being played, you can see the elapsed/total time here as well.  </dd> 
<dt><b>Status window</b></dt> 
<dd>It's underneath the main window, and displays status information like song title, hints, etc. In the top-left, a CD-player style symbol is shown to indicate what mp3blaster is doing during playback.  </dd> 
<dt><b>Mixer window</b></dt> 
<dd>The mixer is right next to the status window. Although very compact, it's a full sound mixer. Press 't' to toggle between all available mixer devices. Press '&lt;' and '&gt;' to decrease/increase the volume of the currently selected mixer device.  </dd>
</dl> <h2>PROGRAM MODES</h2>
<dl> 
<dt><b>Playlist Editor</b></dt> 
<dd>By default, mp3blaster starts with the playlist editor. All keybindings specific to playlist editing are listed in the keybindings window. The playlist consists of one or more <b>groups</b>. Each group can have its own <b>groupname</b> and can contain supported audio files. You can toggle shuffle mode for each group independently. Many users will simply use the single (root) group that mp3blaster starts with. In that case, shuffling all songs is simply a question of toggling the GroupShuffle mode (default keybinding: F7). <p>If you have multiple groups, and you want to shuffle all songs from all groups, you will have to set the global playback mode (see section PLAYMODES). Without shuffling, the songs will be played in the order you added them from the file manager. Groups can be nested inside other groups. For example, you could make a group for each music genre you are interested in. Within each genre, you can add subgenres, and in the subgenres you can add albums as groups. Starting and stopping a playlist can be done with '5' (default keybinding for the Play button). If you stop playback using the Stop button, all information about which song has already been played is lost. If you want to stop playback to continue later, pause the current song. <br/> In the main window, the contents of the currently selected group is shown. By default, this is the 'root' group. Other groups are denoted by square brackets and a purple colour. You can enter other groups simply by highlighting them and pressing enter. If you enter the file manager, files will be added in the group that was selected in the main window. This even works for playlists; if you load a playlist from the file manager (which you always do), it will be added in the current group! Using this feature, you can merge multiple playlists into one. <br/> If you're listening to your current playlist, but you want to hear another song in between, you can simply do so by highlighting this song (either in playlist mode or file manager mode) and pressing enter. When the song is finished, the playlist continues with the next song in the list.</p>  </dd> 
<dt><b>File Manager</b></dt> 
<dd>You can enter the file manager by pressing F1 from the <b>playlist</b> <b>editor</b>. The interface is almost identical to that of the playlist editor, but you can tell the mode you're in by looking at the keybindings in the keybindings window which is automatically updated. In the file manager, you can add files to the group you had currently selected in the <b>playlist editor</b>. You can also listen to a file by selecting it with the highlighted bar and pressing enter over it. Adding files can be done in 2 ways: Selecting a file by moving the bar over it and pressing the spacebar, or by recursively selecting all files in the current directory and all directories in it. If you select some files, change to another directory (by pressing enter over one) and then select some more files, the old selection will not be lost, even though you can't see it on your screen at the time. As soon as you return to the playlist editor by using F1, you will see they have been added to the group in the order in which you selected them. However, you can't deselect selected files as soon as you change into another directory: you'll have to remove them from the playlist editor. A quick way of selecting *all* files in the current directory is to invert the selection (using F2) when none are selected. If you want to select all files but one, select the one you don't want and then invert the selection. <br/> The recursive selection can be done in two ways: By pressing F3, you add all audiofiles that are found in the current directory and all directories in it. By using F5 (add dirs as groups), mp3's are added in groups that are named like the directory the mp3's were in. This is an ultimately fast way of making a playlist grouped by albums! <br/> Help for other keybindings can be found inside mp3blaster by pressing '?' (note that this leaves file manager mode!)</dd> 
<dt><b>Help mode</b></dt> 
<dd>You can get in this mode by pressing '?'. Leave it by pressing '?' again. It will always return you to playlist mode.</dd> 
<dt><b>Playing Mode</b></dt> 
<dd>Mp3blaster versions prior to version 3.0 featured another distinctly different mode: the playing mode. The reason for this was that it wasn't possible to edit a playlist and play mp3's at the same time. Since this is now possible, playing songs is possible in all program modes. Keybindings specific to playback are always listed in the keybindings window.  </dd>
</dl> <h2>PLAYMODES</h2>
<p>The order in which files are played in the playlist is determined by two settings: The global playback mode (displayed in the info window), and each group's independent shuffle setting. The 'current group' in the global playback modes means: The group that is shown in the main window at the time the playlist was started. This is important, since it enables you to play a subsection of your playlist instead of playing the entire list. <br/> These are the global playback modes:</p>
<dl> 
<dt><b>Play current group, including subgroups</b></dt> 
<dd>Plays all songs shown in the current group, as well as all songs in all subgroups. First, all groups will be played in the order you have added them (unless the current group's shuffle is enabled, then the order is randomly determined). Then, the songs in the group itself will be played. You can determine for each individual group whether you want to shuffle the songs in them or not, by enabling the group's shuffle setting.</dd> 
<dt><b>Play current group, but not its subgroups</b></dt> 
<dd>This is essentially the same as the previous mode, except that subgroups in this group will be skipped.</dd> 
<dt><b>Shuffle all songs from all groups</b></dt> 
<dd>This is comparable to the 'shuffle' mode that all players support: It ignores the group structure totally, and simply shuffles all songs in a completely random order.  </dd>
</dl> <h2>MP3BLASTERRC</h2>
<p>You can store many settings and keybindings in a config file. By default, mp3blaster will look for ~/.mp3blasterrc, unless you specify another file on the command-line (using -c/--config-file).</p>
<p>The structure of the config file is pretty straightforward. Look at sample.mp3blasterrc in your share or share/doc directory for a quick example. Lines starting with a '#' are ignored. You can use them to put comments on. All other lines consist of a keyword/value pair like this:</p>
<dl> 
<dt><b>Keyword</b> = <b>Value</b></dt> 

</dl>
<p>Some keywords can have multiple values, in that case it's:</p>
<dl> 
<dt><b>Keyword</b> = <b>Value1</b>, <b>Value2</b></dt> 

</dl>
<p>Escape comma's in a value with a backslash (). If you want a literal backslash, escape it with another backslash (\). Keywords are case-sensitive.</p>
<p>There are a few types of values: numbers, booleans, keybindings, colours, and everything else is a string. The syntax of these types are:</p>
<dl> 
<dt><b>numbers</b></dt> 
<dd>Numerical values, in decimal notation.</dd> 
<dt><b>booleans</b></dt> 
<dd>yes/no, 1/0, or true/false (case-insensitive)</dd> 
<dt><b>keybindings</b></dt> 
<dd>Single-character keybindings represent themselves. If you want to specify a scancode, the syntax is 's&lt;hex-digit&gt;&lt;hex-digit&gt;'. All others are special canonical names: '<b>spc</b>' (space), '<b>ent</b>' (enter), '<b>kp0</b>'..'<b>kp9</b>' (keypad 0..9), '<b>ins</b>' (insert), '<b>hom</b>' (home), '<b>del</b>' (delete), '<b>end</b>' (end), '<b>pup</b>' (pageup), '<b>pdn</b>' (pagedown), '<b>f1</b>'..'<b>f12</b>', '<b>up</b>'/'<b>dwn</b>'/'<b>lft</b>'/'<b>rig</b>' (cursor keys), '<b>bsp</b>' (backspace).</dd> 
<dt><b>colours</b></dt> 
<dd>One of: black, red, green, yellow, blue, magenta, cyan, white</dd>
</dl>
<p>These keywords are currently supported:</p>
<dl> 
<dt><b>AudioDriver</b> (string)</dt> 
<dd>Which audiodriver to use for playback. Currently, you can choose between the following drivers: <b>oss</b>, <b>esd</b>, <b>nas</b> and <b>sdl</b>. If SDL is available, it will be used by default. OSS is the next alternative. ESD should only be used if everything else fails. Note that, if you use SDL as audio driver, you can select from many output devices by setting the environment variable <b>SDL_AUDIODRIVER</b>. This is an SDL feature, please refer to the FAQ on libsdl.org for more information.</dd> 
<dt><b>AudiofileMatching</b> (list of strings)</dt> 
<dd>List of file patterns (in regexp format) that determines which files will be considered audiofiles (default: all files ending on .mp3, .wav, and files starting with 'http://' for http streaming). Check sample.mp3blasterrc for a good example.</dd> 
<dt><b>CharsetTable</b> (string)</dt> 
<dd>Specify a character recoding table which maps ID3 songinfo to your local charset. For more info about how to create one, see the README in the installed mp3blaster documentation (usually /usr/local/share/mp3blaster) for more information. An example which recodes the Russian win1251 charset to the koi8-r charset is included.  </dd> 
<dt><b>DownFrequency</b> (boolean)</dt> 
<dd>If true, downsample audio output to 22Khz instead of 44Khz (necessary on some ancient soundcards, like genuine Soundblaster Pro's)</dd> 
<dt><b>File.ID3Names</b> (boolean)</dt> 
<dd>If enabled, the display mode in the file manager will show mp3's by their ID3-tag by default, instead of their filename. (default: disabled) (TODO: Make this directive a string with printf-like format for the id3tag fields).</dd> 
<dt><b>File.SortMode</b> (string)</dt> 
<dd>Determines the default file sorting mode for the file manager. Valid modes are: <b>alpha</b> (default), <b>alpha-case</b>, <b>modify-new</b><b>,</b> <b></b><b>modify-old</b>, <b>size-small</b>, <b>size-big</b>, <b>none</b>.</dd> 
<dt><b>HideOtherFiles</b> (boolean)</dt> 
<dd>If enabled, non-audio/playlist files will not be shown in the file manager.</dd> 
<dt><b>MixerDevice</b><b> (string)</b></dt> 
<dd>Mixer device to use for mixing (default: /dev/mixer).</dd> 
<dt><b>PlaylistDir</b> (string)</dt> 
<dd>Directory path where playlists are stored (default: ~/.mp3blaster_playlists)</dd> 
<dt><b>PlaylistMatching</b> (list of strings)</dt> 
<dd>List of file patterns (in regexp format) that determine which files are considered playlists (default: all files ending on .lst/.m3u). Syntax identical to that of <b>AudiofileMatching</b>.</dd> 
<dt><b>ScanMP3</b> (boolean)</dt> 
<dd>If set, it will read each mp3 file before playing, to calculate VBR total time. This might be impractical if mp3's are streamed over a slow network connection, because the entire file will be read. Scanning is unnecessary if the mp3 has a so-called XING header (which most VBR mp3's have, nowadays). Default: disabled.</dd> 
<dt><b>SelectItems.UnselectFirst</b> (boolean)</dt> 
<dd>When selecting files from the filemanager or playlist using 'Select some items', unselect previously selected items prior to selecting matching new ones if this option is set. (default: disabled)</dd> 
<dt><b>SelectItems.SearchRegex</b> (boolean)</dt> 
<dd>If set, use extended regular expression to match files instead of using the global (fnmatch-style) matching. This is for the 'Select some items' feature. (default: disabled)</dd> 
<dt><b>SelectItems.SearchCaseInsensitive</b> (boolean)</dt> 
<dd>If set, search case-insensitive when using 'Select some items' feature. (default: enabled)</dd> 
<dt><b>SkipLength</b> (number)</dt> 
<dd>How many seconds to skip when forwarding or rewinding a song. Default is 10. Change to your liking.</dd> 
<dt><b>PanSize</b> (number)</dt> 
<dd>Number of characters to pan content to the left or right in scrollable window. Default = 5. Range is 1..40.</dd> 
<dt><b>WrapAround</b> (boolean)</dt> 
<dd>If disabled, the scrollable window will not wrap around when you use attempt to go past the upper or lower boundary using the arrow keys. (default: enabled)</dd> 
<dt><b>SoundDevice</b><b> (string)</b></dt> 
<dd>Sound device to use for audio output (default /dev/dsp (/dev/audio on OpenBSD)).</dd> 
<dt><b>Threads</b> (number, range 50..500)</dt> 
<dd>Amount of threads to use for buffering. More threads means more buffering (thus better hiccup prevention)</dd> 
<dt><b>WarnDelay</b> (number, obsolete)</dt> 
<dd>Time before a warning popup will disappear. Currently not in use.</dd>
</dl>
<p>Now a list of keywords that set colours. Not all keywords are well tested to do the right thing at the time of writing..</p>
<dl> 
<dt><b>Color.Default.fg</b> (colour)</dt> 
<dd>Default foreground colour</dd> 
<dt><b>Color.Default.bg</b> (colour)</dt> 
<dd>Default background colour</dd> 
<dt><b>Color.Popup.fg</b> (colour)</dt> 
<dd>Popup window foreground colour</dd> 
<dt><b>Color.Popup.bg</b> (colour)</dt> 
<dd>Popup window background colour</dd> 
<dt><b>Color.PopupInput.fg</b> (colour)</dt> 
<dd>Popup window input box foreground color</dd> 
<dt><b>Color.PopupInput.bg</b> (colour)</dt> 
<dd>Popup window input box background color</dd> 
<dt><b>Color.Error.fg</b> (colour)</dt> 
<dd>Error message foreground colour</dd> 
<dt><b>Color.Error.bg</b> (colour)</dt> 
<dd>Error message background colour</dd> 
<dt><b>Color.Button.fg</b> (colour)</dt> 
<dd>Foreground colour of CD-player buttons</dd> 
<dt><b>Color.Button.bg</b> (colour)</dt> 
<dd>Background colour of CD-player buttons</dd> 
<dt><b>Color.ShortCut.fg</b> (colour)</dt> 
<dd>Foreground colour of keybindings</dd> 
<dt><b>Color.ShortCut.bg</b> (colour)</dt> 
<dd>Background colour of keybindings</dd> 
<dt><b>Color.Label.fg</b> (colour)</dt> 
<dd>Foreground colour of .. something :)</dd> 
<dt><b>Color.Label.bg</b> (colour)</dt> 
<dd>Background colour of .. something :)</dd> 
<dt><b>Color.Number.fg</b> (colour)</dt> 
<dd>Foreground color for numbers and similar status indicators.</dd> 
<dt><b>Color.Number.bg</b> (colour)</dt> 
<dd>Background color for numbers and similar status indicators.</dd> 
<dt><b>Color.FileMp3.fg</b> (colour)</dt> 
<dd>Foreground colour of mp3 files in file manager</dd> 
<dt><b>Color.FileDir.fg</b> (colour)</dt> 
<dd>Foreground colour of directories in file manager</dd> 
<dt><b>Color.FileLst.fg</b> (colour)</dt> 
<dd>Foreground colour of playlist files in file manager</dd> 
<dt><b>Color.FileWin.fg</b> (colour)</dt> 
<dd>Foreground colour of other files in file manager</dd>
</dl>
<p>This is the list of all keybindings. It should be obvious from their names which function they're attached to.</p>
<dl> 
<dt><b>Key.SelectFiles</b> (keybinding)</dt> 
 
<dt><b>Key.AddGroup</b> (keybinding)</dt> 
 
<dt><b>Key.LoadPlaylist</b> (keybinding)</dt> 
 
<dt><b>Key.WritePlaylist</b> (keybinding)</dt> 
 
<dt><b>Key.SetGroupTitle</b> (keybinding)</dt> 
 
<dt><b>Key.ToggleRepeat</b> (keybinding)</dt> 
 
<dt><b>Key.ToggleShuffle</b> (keybinding)</dt> 
 
<dt><b>Key.TogglePlaymode</b> (keybinding)</dt> 
 
<dt><b>Key.ToggleDisplay</b> (keybinding)</dt> 
 
<dt><b>Key.ToggleSort</b> (keybinding)</dt> 
 
<dt><b>Key.StartPlaylist</b> (keybinding)</dt> 
 
<dt><b>Key.ChangeThread</b> (keybinding)</dt> 
 
<dt><b>Key.ToggleMixer</b> (keybinding)</dt> 
 
<dt><b>Key.MixerVolDown</b> (keybinding)</dt> 
 
<dt><b>Key.MixerVolUp</b> (keybinding)</dt> 
 
<dt><b>Key.MoveAfter</b> (keybinding)</dt> 
 
<dt><b>Key.MoveBefore</b> (keybinding)</dt> 
 
<dt><b>Key.QuitProgram</b> (keybinding)</dt> 
 
<dt><b>Key.Help</b> (keybinding)</dt> 
 
<dt><b>Key.Del</b> (keybinding)</dt> 
 
<dt><b>Key.Select</b> (keybinding)</dt> 
 
<dt><b>Key.Enter</b> (keybinding)</dt> 
 
<dt><b>Key.Refresh</b> (keybinding)</dt> 
 
<dt><b>Key.PrevPage</b> (keybinding)</dt> 
 
<dt><b>Key.NextPage</b> (keybinding)</dt> 
 
<dt><b>Key.Up</b> (keybinding)</dt> 
 
<dt><b>Key.Down</b> (keybinding)</dt> 
 
<dt><b>Key.Left</b> (keybinding)</dt> 
 
<dt><b>Key.Right</b> (keybinding)</dt> 
 
<dt><b>Key.Home</b> (keybinding)</dt> 
 
<dt><b>Key.End</b> (keybinding)</dt> 
 
<dt><b>Key.StartSearch</b> (keybinding)</dt> 
 
<dt><b>Key.File.Enter</b> (keybinding)</dt> 
 
<dt><b>Key.File.Select</b> (keybinding)</dt> 
 
<dt><b>Key.File.AddFiles</b> (keybinding)</dt> 
 
<dt><b>Key.File.InvSelection</b> (keybinding)</dt> 
 
<dt><b>Key.File.RecursiveSelect</b> (keybinding)</dt> 
 
<dt><b>Key.File.SetPath</b> (keybinding)</dt> 
 
<dt><b>Key.File.Delete</b> (keybinding)</dt> 
 
<dt><b>Key.File.DirsAsGroups</b> (keybinding)</dt> 
 
<dt><b>Key.File.Mp3ToWav</b> (keybinding)</dt> 
 
<dt><b>Key.File.AddURL</b> (keybinding)</dt> 
 
<dt><b>Key.File.UpDir</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Previous</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Play</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Next</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Rewind</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Stop</b> (keybinding)</dt> 
 
<dt><b>Key.Play.Forward</b> (keybinding)</dt> 
 
<dt><b>Key.Play.NextGroup</b> (keybinding)</dt> 
 
<dt><b>Key.Play.PrevGroup</b> (keybinding)</dt> 
 
<dt><b>Key.HelpPrev</b> (keybinding)</dt> 
 
<dt><b>Key.HelpNext</b> (keybinding)</dt> 
 
<dt><b>Key.File.MarkBad</b> (keybinding)</dt> 
 
<dt><b>Key.ClearPlaylist</b> (keybinding)</dt> 
 
<dt><b>Key.DeleteMark</b> (keybinding)</dt> 

</dl> <h2>BUGS</h2>
<p>If you find bugs, please report them on the sourceforge project site.</p> <h2>AUTHOR</h2>
<p><i>mp3blaster</i> has been written written and performed by <b>Bram Avontuur &lt;bram@avontuur.org&gt; &lt;http://www.stack.nl/~brama/&gt;</b></p>
<p>The mpegsound lib used is written by many people. The latest port from windows c++ source to unix was done by Jung woo-jae. Several alterations have been applied since.</p>
<p>Please leave comments, suggestions, complaints, bug fixes, coffee and porting experiences on the sourceforge project page. If you want to report a bug, please include the version number.</p>
