---
title: "alfilldb(1)"
name: "alfilldb"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alfilldb/"
description: "alfilldb – Add/update information of music files in the AudioLink database"
---

<p>alfilldb – Add/update information of music files in the AudioLink database</p> <h2>SYNOPSIS</h2>
<p>alfilldb [OPTION]... /path/to/songs/...</p><p>alfilldb [OPTION]... --file=/path/to/song...</p><h2>DESCRIPTION</h2>
<p>You can use this script to add or update information about your music files (MP3 or Ogg Vorbis) in the AudioLink database. This information will be used when you use the <b>alsearch</b>(1) program to search for particular music. This program is part of the <b>audiolink</b>(1) package.</p>
<p>The path given for the location of individual files or directories must be an absolute path (paths with ~ are allowed). Relative paths are not allowed. See the &quot;examples&quot; section for more information.</p>
<p>The user and password options have to be specified to gain access to the database. See the &quot;<i>more information</i>&quot; section in the <b>audiolink</b>(1) man page for the various ways in which you can specify them.</p>
<p>Options that are used repetitively during different invocations of the program (like the user, password options) may be put in the config file. See the <b>audiolink</b>(1) man page for details on the config file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-only</b></dt> 
<dd>Only the information about new songs will be added to the database; information about existing songs will not be updated.</dd> 
<dt><b>--file</b>=<i>xxx</i></dt> 
<dd>Works on just a single file instead of a directory. If this argument is given, the /path/to/dirs is not considered. (You can have more than one of these).</dd> 
<dt><b>--help</b></dt> 
<dd>Brief usage information</dd> 
<dt><b>--host</b>=<i>xxx</i></dt> 
<dd>Connects to the MySQL server on the given host. Default is localhost.</dd> 
<dt><b>--no-prompt</b></dt> 
<dd>Don't prompt for anything. Songs which do not have information for mandatory fields (eg., song title) will not be added to the database.</dd> 
<dt><b>--pass</b>=<i>xxx</i></dt> 
<dd>Password for accessing the database</dd> 
<dt><b>--prompt</b>=<i>xxx</i></dt> 
<dd>Prompt for input if there isn't enough information in the song (ID3 or Ogg Vorbis comments). <p>The parameters that prompt accepts are:</p> </dd>
</dl> <dl> 
<dt><i>basic</i></dt> 
<dd>Prompts just for the album name and the artist/band name</dd> 
<dt><i>limited</i></dt> 
<dd>Prompts for album, artist/band, genre and year fields</dd> 
<dt><i>most</i></dt> 
<dd>Prompt for all the fields except the Male, Female Artists and the Track number</dd> 
<dt><i>paranoid</i></dt> 
<dd>Prompt for all the fields, including Male Artist (1/2), Female Artist (1/2), Track Number.</dd>
</dl> 
<dl> 
<dt><b>-s</b>, <b>--na</b></dt> 
<dd>Simulate or no-act mode: doesn't update the database.</dd> 
<dt><b>--upd-only</b></dt> 
<dd>Only entries in the database will be updated from the input the user gives. Make sure you don't use the --no-prompt option along with this one... else you won't get anything done!</dd> 
<dt><b>--upd-song</b></dt> 
<dd>Update the tags in the file, ie, ID3 for MP3, comments for Ogg Vorbis.</dd> 
<dt><b>--user</b>=<i>xxx</i></dt> 
<dd>Username for accessing the database</dd> 
<dt><b>--verbose</b></dt> 
<dd>Displays some extra information while processing files</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>&quot;alfilldb --add-only /home/user/tmp/songs/&quot;</dt> 
<dd>This invocation will scan the /home/user/tmp/songs directory recursively for new songs only. Songs already existing in the database will not be considered.</dd> 
<dt>&quot;alfilldb --upd-only --prompt=most ~/tmp/songs/&quot;</dt> 
<dd>This invocation will scan the $(HOME)/tmp/songs directory recursively for the current user for incomplete information in the database.</dd> 
<dt>&quot;alfilldb ~user/tmp/songs/&quot;</dt> 
<dd>This invocation will scan the /home/user/tmp/songs folder for music files; will add new entries to the database as well as update the existing ones.</dd> 
<dt>&quot;alfilldb --file=~/tmp/songs/somefile.ogg --file=~/tmp/songs/otherfile.mp3&quot;</dt> 
<dd>This invocation will just add (or update) information about the files $(HOME)/tmp/songs/somefile.ogg and $(HOME)/tmp/songs/otherfile.mp3.</dd>
</dl> <h2>CAVEATS</h2>
<p>If the <b>--prompt</b> option is not specified, <b>alfilldb</b> will just prompt for the title of the song being processed. The title information is asked only if the ID3 tag or the Vorbis comment doesn't contain the title. This behavior can be overridden by the --no-prompt option, and in this case, the entry for the file will not be made, since the song title is a mandatory field for storing song information in the datbase.</p>
<p>If neither of <b>--add-only</b> or <b>--upd-only</b> are specified, the default action is to add new entries as well as update existing ones.</p>
<p>If the ID3 tags or Vorbis comments for a file were updated after entries were made in the AudioLink database, they will not be reflected in the database. If you want to maintain consistency, it is advised that you keep the database updated (by using the <b>--upd-only</b> option) and then update the ID3 tag in the MP3 or the comment in the Ogg Vorbis file (by running <b>alfilldb</b> with the <b>--upd-only</b> option).</p> <h2>SEE ALSO</h2>
<p>L&lt;audiolink(1)&gt;, L&lt;alsearch(1)&gt; The current version of this man page is available on the AudioLink website at &lt;http://audiolink.sourceforge.net/&gt;.</p> <h2>BUGS</h2>
<p>Report bugs related to the AudioLink software or the man pages to the audiolink-devel mailing list &lt;audiolink-devel@lists.sourceforge.net&gt;.</p> <h2>AUTHOR</h2>
<p>This manual page is written and maintained by Amit Shah &lt;amitshah@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>The AudioLink package is Copyright (C) 2003, Amit Shah &lt;amitshah@gmx.net&gt;. All the programs and the documentation that come as part of AudioLink are licensed by the GNU General Public License v2 (GPLv2).</p>
