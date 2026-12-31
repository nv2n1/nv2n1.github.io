---

title: "fapg(1)"
name: "fapg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fapg/"
description: "fapg – Fast Audio Playlist Generator"
---

<p>fapg – Fast Audio Playlist Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>fapg [ options ] /path/to/mp3/dir1 [ /path/to/mp3/dir2 ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fapg</b> is a tool to generate list of audio files (Wav, MP2, MP3, Ogg, etc) in various formats (M3U, PLS, XSPF, HTML, RSS, etc). It is very useful if you have a large amount of audio files and you want to quickly and frequently build a playlist.</p>
<p>It is coded in C to be as fast as possible, and does not use any specific audio library (like ID3Lib). This allow you to deploy it faster and easier, and to have better performances since the less informations are loaded. On the other hand, this tool is not (yet) compatible with all the known formats.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-b|--backslash</dt> 
<dd>Replace the '/' with '\' in Unix path.</dd> 
<dt>-d|--debug</dt> 
<dd>Display useful messages if the program fails ;)</dd> 
<dt>-f|--format=m3u|pls|xspf|html|rss|pla|txx</dt> 
<dd>Choose which format of playlist you want to generate (default is m3u).</dd> 
<dt>-g|--genre=#:#:...</dt> 
<dd>Choose which genres (numerical values only) will be included in the generated playlist (default is all).</dd> 
<dt>-n|--nohardlink</dt> 
<dd>Avoid to parse twice the files because of hardlinks.</dd> 
<dt>-o|--output=/path/to/file.m3u</dt> 
<dd>Choose the name of the playlist file to generate (default behavior is to display on standard output).</dd> 
<dt>-p|--prefix=/the/prefix</dt> 
<dd>Replace the Unix path with another string (useful to give a Samba path for example).</dd> 
<dt>-r|--recursive</dt> 
<dd>Recursively read the subdirectories.</dd> 
<dt>-w|--windows</dt> 
<dd>Replace all Unix characters with Windows characters.</dd> 
<dt>-x|--exclude=#:#:...</dt> 
<dd>Choose which genres (numerical values only) will be excluded in the generated playlist (default is none).</dd> 
<dt>-c|--command=&lt;intern|...&gt;</dt> 
<dd>External binary or script that produces additional fields for RSS feeds (slow).</dd> 
<dt>-s|--stdin</dt> 
<dd>Read filenames and/or directories from standard input instead of command line.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate a PLS playlist for an album: <b>fapg --format=pls --output=~/path/to/album/list.pls ~/path/to/album</b></p>
<p>You have a file server using Samba which shares a large amount of audio files for Windows powered computers using Winamp. The directory on the server containing the files is <i>/samba/mp3</i> and is visible on the Windows network as <i>\\server\mp3</i> : <b>cd /samba/mp3 &amp;&amp; fapg --backslash --output=/samba/mp3/list.m3u --prefix='\\server\mp3\' --recursive --windows ./</b></p>
<p>An HTML playlist for an album: <b>fapg --output=fapg.html ~/path/to/album</b></p>
<p>A playlist that contains all your classical tracks may receive the genres to include (or exclude) in one or multiple portions <b>fapg --genre=32:105 --genre=106:104:103 /path/to/all/music</b></p>
<p>Generate a podcasting XML file using an external program rss.sh to generate a detailed description: <b>fapg --output=dir.xml -f rss -c /usr/local/bin/rss.sh -r --prefix=http://thisserver/basedir path/to/mp3</b></p>
<p>Generate a playlist that will work on a Sansa e200 series MP3 player: <b>fapg -f pla -o /path/to/playlist.pla /path/to/all/music</b></p>
<p>if command starts with <i>intern</i> the build-in description (Author,Title,Link) is generated. Please note that in all given directories ( and in ...basedir/xml ) files called podcast.jpg are referenced. Many header fields are set to defaults using environment variables like LOGNAME or LANG.</p>

 <h2>AUTHOR</h2>
<p>Antoine Jacquet &lt;royale@zerezo.com&gt;, http://royale.zerezo.com/fapg/. Manpage by Thomas Kappler &lt;thomas.kappler@stud.uni-karlsruhe.de&gt;.</p>
