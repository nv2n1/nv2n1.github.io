---
title: "eyed3(1)"
name: "eyed3"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eyed3/"
description: "eyeD3 – displays and manipulates id3-tags on mp3 files"
---

<p><b>eyeD3</b> - displays and manipulates id3-tags on mp3 files</p> <h2>SYNOPSIS</h2>
<pre><code>eyeD3 [options] PATH [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>eyeD3</b> Manipulates ID3 tags in mp3 files and is able to read/write and convert between ID3 v1.0, v1.1, v2.3 and v2.4 tags. High-level access is provided to most frames, including APIC (i.e., images) frames.</p>
<p>The <b>eyeD3</b> command line interface is based on plugins that operates on files. To list the available plugins use the <b>--plugins</b> option and to select a plugin pass its name using <b>--plugin=</b>NAME.</p>
<p>The <b>PATH</b> argument(s) along with optional usage of <b>--exclude</b> are used to tell <b>eyeD3</b> what files or directories to process. Directories are searched recursively and every file encountered is passed to the selected plugin until no more files are found.</p>
 <h2>BASE OPTIONS</h2>
<dl> 
<dt><b>-h, </b><b>--help</b></dt> 
<dd>Show a brief help string and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit</dd> 
<dt><b>--exclude=</b>PATTERN</dt> 
<dd>A regular expression for path exclusion. May be specified multiple times.</dd> 
<dt><b>-L, </b><b>--plugins</b></dt> 
<dd>List all available plugins.</dd> 
<dt><b>-P </b>NAME, <b>--plugin=</b>NAME</dt> 
<dd>Specify which plugin to use. The default is ´classic'</dd> 
<dt><b>-C </b>FILE, <b>--config=</b>FILE</dt> 
<dd>Supply a configuration file. The default is ´~/.eyeD3/config.ini', although even that is optional.</dd> 
<dt><b>--no-config</b></dt> 
<dd>Do not load the default user config ´~/.eyeD3/config.ini'. The -c/--config options are still honored if present.</dd> 
<dt><b>--backup</b></dt> 
<dd>Plugins should honor this option such that a backup is made of any file modified. The backup is made in same directory with a ´.orig' extension added.</dd> 
<dt><b>-Q, </b><b>--quiet</b></dt> 
<dd>A hint to plugins to output less.</dd> 
<dt><b>--fs-encoding=</b>ENCODING</dt> 
<dd>Use the specified file system encoding for filenames. Default is detected from the current locale, overriding is useful for example when reading from mounted file systems.</dd> 
<dt><b>--no-color</b></dt> 
<dd>Suppress color codes in console output. This will happen automatically if the output is not a TTY (e.g. when redirecting to a file)  </dd>
</dl> <h2>DEBUGGING</h2>
<dl> 
<dt><b>-l </b>LEVEL[:LOGGER], <b>--log-level=</b>LEVEL[:LOGGER]</dt> 
<dd>Set a log level. This option may be specified multiple times. If a logger name is specified than the level applies only to that logger, otherwise the level is set on the top-level logger. Acceptable levels are ´debug', ´verbose', ´info', ´warning', ´error', ´critical'.</dd> 
<dt><b>--profiler</b></dt> 
<dd>Run using python profiler.</dd> 
<dt><b>--debugger</b></dt> 
<dd>Drop into python debugger when errors occur.  </dd>
</dl> <h2>`CLASSIC` PLUGIN</h2>
<p>This plugin is the classic eyeD3 interface for viewing and editing tags.</p>
<p>All <b>PATH</b> arguments are parsed and displayed. Directory paths are searched recursively. Any editing options (<b>--artist</b>, <b>--title</b>) are applied to each file read.</p>
<p>All date options (<b>--release-year</b> excepted) follow ISO 8601 format. This is ´yyyy-mm-ddThh:mm:ss'. The year is required, and each component thereafter is optional. For example, &quot;2012-03&quot; is valid, &quot;2012--12&quot; is not.</p>
<dl> 
<dt><b>-a </b>STRING, <b>--artist=</b>STRING</dt> 
<dd>Set the artist name.</dd> 
<dt><b>-A </b>STRING, <b>--album=</b>STRING</dt> 
<dd>Set the album name.</dd> 
<dt><b>-b </b>STRING, <b>--album-artist=</b>STRING</dt> 
<dd>Set the album artist name. &quot;Various Artists&quot;, for example. Another example is collaborations when the track artist might be &quot;Eminem featuring Proof&quot; the album artist would be &quot;Eminem&quot;.</dd> 
<dt><b>-t </b>STRING, <b>--title=</b>STRING</dt> 
<dd>Set the track title.</dd> 
<dt><b>-n </b>NUM, <b>--track=</b>NUM</dt> 
<dd>Set the track number. Use 0 to clear.</dd> 
<dt><b>-N </b>NUM, <b>--track-total=</b>NUM</dt> 
<dd>Set total number of tracks. Use 0 to clear.</dd> 
<dt><b>--track-offset=</b>N</dt> 
<dd>Increment/decrement the track number by [-]N. This option is applied after <b>--track</b>=N is set.</dd> 
<dt><b>-d </b>NUM, <b>--disc-num=</b>NUM</dt> 
<dd>Set the disc number. Use 0 to clear.</dd> 
<dt><b>-G </b>GENRE, <b>--genre=</b>GENRE</dt> 
<dd>Set the genre. If the argument is a standard ID3 genre name or number both will be set. Otherwise, any string can be used. Use <b>--plugin</b>=genres for a list of standard ID3 genre names/ids.</dd> 
<dt><b>-Y </b>YEAR, <b>--release-year=</b>YEAR</dt> 
<dd>Set the year the track was released. Use the date options for more precise values or dates other than release.</dd> 
<dt><b>-c </b>STRING, <b>--comment=</b>STRING</dt> 
<dd>Set a comment. In ID3 tags this is the comment with an empty description. See <b>--add-comment</b> to add multiple comment frames.</dd> 
<dt><b>--rename=</b>PATTERN</dt> 
<dd>Rename file (the extension is not affected) based on data in the tag using substitution variables: $album, $album_artist, $artist, $best_date, $best_date:prefer_recording, $best_date:prefer_recording:year, $best_date:prefer_release, $best_date:prefer_release:year, $best_date:year, $disc:num, $disc:total, $file, $file:ext, $original_release_date, $original_release_date:year, $recording_date, $recording_date:year, $release_date, $release_date:year, $title, $track:num, $track:total.</dd>
</dl> <h3>ID3 options</h3>
<p><b>-1, </b><b>--v1</b> Only read and write ID3 v1.x tags. By default, v1.x tags are only read or written if there is not a v2 tag in the file.</p>
<dl> 
<dt><b>-2, </b><b>--v2</b></dt> 
<dd>Only read/write ID3 v2.x tags. This is the default unless the file only contains a v1 tag.</dd> 
<dt><b>--to-v1.1</b></dt> 
<dd>Convert the file's tag to ID3 v1.1 (Or 1.0 if there is no track number).</dd> 
<dt><b>--to-v2.3</b></dt> 
<dd>Convert the file's tag to ID3 v2.3.</dd> 
<dt><b>--to-v2.4</b></dt> 
<dd>Convert the file's tag to ID3 v2.4</dd> 
<dt><b>--release-date=</b>DATE</dt> 
<dd>Set the date the track/album was released</dd> 
<dt><b>--orig-release-date=</b>DATE</dt> 
<dd>Set the original date the track/album was released.</dd> 
<dt><b>--recording-date=</b>DATE</dt> 
<dd>Set the date the track/album was recorded</dd> 
<dt><b>--encoding-date=</b>DATE</dt> 
<dd>Set the date the file was encoded</dd> 
<dt><b>--tagging-date=</b>DATE</dt> 
<dd>Set the date the file was tagged</dd> 
<dt><b>--publisher=</b>STRING</dt> 
<dd>Set the publisher/label name</dd> 
<dt><b>--play-count=</b>[+]N</dt> 
<dd>Set the number of times played counter. If the argument value begins with ´+' the tag's play count is incremented by N, otherwise the value is set to exactly N.</dd> 
<dt><b>--bpm=</b>N</dt> 
<dd>Set the beats per minute value.</dd> 
<dt><b>--unique-file-id=</b>OWNER_ID:ID</dt> 
<dd>Add a unique file ID frame. If the ID arg is empty the frame is removed. An OWNER_ID is required. The ID may be no more than 64 bytes.</dd> 
<dt><b>--add-comment=</b>COMMENT[:DESCRIPTION[:LANG]]</dt> 
<dd>Add or replace a comment. There may be more than one comment in a tag, as long as the DESCRIPTION and LANG values are unique. The default DESCRIPTION is ´' and the default language code is ´eng'.</dd> 
<dt><b>--remove-comment=</b>DESCRIPTION[:LANG]</dt> 
<dd>Remove comment matching DESCRIPTION and LANG. The default language code is ´eng'.</dd> 
<dt><b>--remove-all-comments</b></dt> 
<dd>Remove all comments from the tag.</dd> 
<dt><b>--add-lyrics=</b>LYRICS_FILE[:DESCRIPTION[:LANG]]</dt> 
<dd>Add or replace a lyrics. There may be more than one set of lyrics in a tag, as long as the DESCRIPTION and LANG values are unique. The default DESCRIPTION is '' and the default language code is 'eng'.</dd> 
<dt><b>--remove-lyrics=</b>DESCRIPTION[:LANG]</dt> 
<dd>Remove lyrics matching DESCRIPTION and LANG. The default language code is 'eng'.</dd> 
<dt><b>--remove-all-lyrics</b></dt> 
<dd>Remove all lyrics from the tag.</dd> 
<dt><b>--text-frame=</b>FID:TEXT</dt> 
<dd>Set the value of a text frame. To remove the frame, specify an empty value. For example, --text-frame=&quot;TDRC:&quot;</dd> 
<dt><b>--user-text-frame=</b>DESC:TEXT</dt> 
<dd>Set the value of a user text frame (i.e., TXXX). To remove the frame, specify an empty value. e.g., --user-text-frame=&quot;SomeDesc:&quot;</dd> 
<dt><b>--user-url-frame=</b>DESCRIPTION:URL</dt> 
<dd>Set the value of a user URL frame (i.e., WXXX). To remove the frame, specify an empty value. e.g., --user-url-frame=&quot;SomeDesc:&quot;</dd> 
<dt><b>--add-image=</b>IMG_PATH:TYPE[:DESCRIPTION]</dt> 
<dd>Add or replace an image. There may be more than one image in a tag, as long as the DESCRIPTION values are unique. The default DESCRIPTION is ´'. If PATH begins with ´http[s]://' then it is interpreted as a URL instead of a file containing image data. The TYPE must be one of the following: OTHER, ICON, OTHER_ICON, FRONT_COVER, BACK_COVER, LEAFLET, MEDIA, LEAD_ARTIST, ARTIST, CONDUCTOR, BAND, COMPOSER, LYRICIST, RECORDING_LOCATION, DURING_RECORDING, DURING_PERFORMANCE, VIDEO, BRIGHT_COLORED_FISH, ILLUSTRATION, BAND_LOGO, PUBLISHER_LOGO.</dd> 
<dt><b>--remove-image=</b>DESCRIPTION</dt> 
<dd>Remove image matching DESCRIPTION.</dd> 
<dt><b>--remove-all-images</b></dt> 
<dd>Remove all images from the tag</dd> 
<dt><b>--write-images=</b>DIR</dt> 
<dd>Causes all attached images (APIC frames) to be written to the specified directory.</dd> 
<dt><b>--add-object=</b>OBJ_PATH:MIME-TYPE[:DESCRIPTION[:FILENAME]]</dt> 
<dd>Add or replace an object. There may be more than one object in a tag, as long as the DESCRIPTION values are unique. The default DESCRIPTION is ´'.</dd> 
<dt><b>--remove-object=</b>DESCRIPTION</dt> 
<dd>Remove object matching DESCRIPTION.</dd> 
<dt><b>--remove-all-objects</b></dt> 
<dd>Remove all objects from the tag</dd> 
<dt><b>--add-popularity=</b>EMAIL:RATING[:PLAY_COUNT]</dt> 
<dd>Adds a pupularity metric. There may be multiples popularity values, but each must have a unique email address component. The rating is a number between 0 (worst) and 255 (best). The play count is optional, and defaults to 0, since there is already a dedicated play count frame.</dd> 
<dt><b>--remove-popularity=</b>EMAIL</dt> 
<dd>Removes the popularity frame with the specified email key.</dd> 
<dt><b>--remove-v1</b></dt> 
<dd>Remove ID3 v1.x tag.</dd> 
<dt><b>--remove-v2</b></dt> 
<dd>Remove ID3 v2.x tag.</dd> 
<dt><b>--remove-all</b></dt> 
<dd>Remove ID3 v1.x and v2.x tags.</dd> 
<dt><b>--remove-frame=</b>FID</dt> 
<dd>Remove all frames with the given ID. This option may be specified multiple times.</dd> 
<dt><b>--max-padding=</b>NUM_BYTES</dt> 
<dd>Shrink file if tag padding (unused space) exceeds the given number of bytes. (Useful e.g. after removal of large cover art.) Default is 64 KiB, file will be rewritten with default padding (1 KiB) or max padding, whichever is smaller.</dd> 
<dt><b>--encoding=</b>latin1|utf8|utf16|utf16-be</dt> 
<dd>Set the encoding that is used for all text frames. This option is only applied if the tag is updated as the result of an edit option (e.g. --artist, --title, etc.) or --force-update is specified.  </dd>
</dl> <h3>Misc options</h3>
<p><b>--force-update</b> Rewrite the tag despite there being no edit options.</p>
<dl> 
<dt><b>--preserve-file-times</b></dt> 
<dd>When writing, do not update file modification times.  </dd>
</dl> <h2>OTHER PLUGINS</h2>
<p>Execution of a plugin other than ´classic' is possible through the <b>--plugin</b> option.</p>
 <h3>art</h3>
<p>This plugin manages art files and tags for albums, artists, etc...</p>
<p>Options --update-files and --update-tags are mutually exclusive.</p>
<dl> 
<dt><b>--update-files</b></dt> 
<dd>Write art files from tag images.</dd> 
<dt><b>--update-tags</b></dt> 
<dd>Write tag image from art files.  </dd>
</dl> <h3>fixup</h3>
<p>Performs various checks and fixes to directories of audio files.</p>
<p>Operates on directories at a time, fixing each as a unit (album, compilation, live set, etc.). All of these should have common dates, for example but other characteristics may vary. The --type should be used whenever possible, ´lp' is the default.</p>
<p>The following tests and fixes always apply:</p>
 <dl> 
<dt>1.</dt> 
<dd>Every file will be given an ID3 tag if one is missing.  </dd> 
<dt>2.</dt> 
<dd>Set ID3 v2.4.  </dd> 
<dt>3.</dt> 
<dd>Set a consistent album name for all files in the directory.  </dd> 
<dt>4.</dt> 
<dd>Set a consistent artist name for all files, unless the type is ´various' in which case the artist may vary (but must exist).  </dd> 
<dt>5.</dt> 
<dd>Ensure each file has a title.  </dd> 
<dt>6.</dt> 
<dd>Ensure each file has a track # and track total.  </dd> 
<dt>7.</dt> 
<dd>Ensure all files have a release and original release date, unless the type is ´live' in which case the recording date is set.  </dd> 
<dt>8.</dt> 
<dd>All ID3 frames of the following types are removed: USER, PRIV  </dd> 
<dt>9.</dt> 
<dd>All ID3 files have TLEN (track length in ms) set (or updated).  </dd> 
<dt>10.</dt> 
<dd>The album/dir type is set in the tag. Types of ´lp' and ´various' do not have this field set since the latter is the default and the former can be determined during sync. In ID3 terms the value is in TXXX (description: ´eyeD3#album_type').  </dd> 
<dt>11.</dt> 
<dd>Files are renamed as follows:  </dd>
</dl> <ul> <li>Type ´various': ${track:num} - ${artist} - ${title}  </li> <li>Type ´single': ${artist} - ${title}  </li> <li>All other types: ${artist} - ${track:num} - ${title}  </li> <li>A rename template can be supplied in --file-rename-pattern</li>
</ul> 
<dl> 
<dt>12.</dt> 
<dd>Directories are renamed as follows:  </dd>
</dl> <ul> <li>Type ´live': ${best_date:prefer_recording} - ${album}  </li> <li>All other types: ${best_date:prefer_release} - ${album}  </li> <li>A rename template can be supplied in --dir-rename-pattern</li>
</ul> <p>Album types</p>
 <ul> <li>´lp': A traditinal &quot;album&quot; of songs from a single artist. No extra info is written to the tag since this is the default.  </li> <li>´ep': A short collection of songs from a single artist. The string &quot;ep&quot; is written to the tag's ´eyeD3#album_type' field.  </li> <li>´various': A collection of songs from different artists. The string &quot;various&quot; is written to the tag's ´eyeD3#album_type' field.  </li> <li>´live': A collection of live recordings from a single artist. The string &quot;live&quot; is written to the tag's ´eyeD3#album_type' field.  </li> <li>´compilation': A collection of songs from various recordings by a single artist. The string &quot;compilation'&quot;is written to the tag's ´eyeD3#album_type' field. Compilation dates, unlike other types, may differ.  </li> <li>´demo': A demo recording by a single artist. The string &quot;demo&quot; is written to the tag's ´eyeD3#album_type' field.  </li> <li>´single': A track that should no be associated with an album (even if it has album metadata). The string &quot;single&quot; is written to the tag's ´eyeD3#album_type' field.</li>
</ul> 
<dl> 
<dt><b>-t</b> TYPE, <b>--type</b> TYPE</dt> 
<dd>One of the album types. How to treat each directory. The default is &quot;lp&quot; although you may be prompted for an alternate choice if the files look like another type.</dd> 
<dt><b>--fix-case</b></dt> 
<dd>Fix casing on each string field by capitalizing each word.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Only print the operations that would take place, but do not execute them.</dd> 
<dt><b>--no-prompt</b></dt> 
<dd>Exit if prompted.</dd> 
<dt><b>--dotted-dates</b></dt> 
<dd>Separate date with ´.' instead of ´-' when naming directories.</dd> 
<dt><b>--file-rename-pattern</b> FILE_RENAME_PATTERN</dt> 
<dd>Rename file (the extension is not affected) based on data in the tag using substitution variables: $album, $album_artist, $artist, $best_date, $best_date:prefer_recording, $best_date:prefer_recording:year, $best_date:prefer_release, $best_date:prefer_release:year, $best_date:year, $disc:num, $disc:total, $file, $file:ext, $original_release_date, $original_release_date:year, $recording_date, $recording_date:year, $release_date, $release_date:year, $title, $track:num, $track:total</dd> 
<dt><b>--dir-rename-pattern</b> DIR_RENAME_PATTERN</dt> 
<dd>Rename directory based on data in the tag using substitution variables. Available substitution are the same as in --file-rename-pattern   </dd>
</dl> <h3>genres</h3>
<p>Display the full list of standard ID3 genres.</p>
<p>ID3 v1 defined a list of genres and mapped them to to numeric values so they can be stored as a single byte. It is <i>recommended</i> that these genres are used although most newer software (including eyeD3) does not care.</p>

 <h3>itunes-podcast</h3>
<p>Adds (or removes) the tags necessary for Apple iTunes to identify the file as a podcast.</p>

<dl> 
<dt><b>--add</b></dt> 
<dd>Add the podcast frames.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove the podcast frames.  </dd>
</dl> <h3>lameinfo</h3>
<p>Outputs lame header (if one exists) for file. The ´lame' (or xing) header provides extra information about the mp3 that is useful to players and encoders but not officially part of the mp3 specification. Variable bit rate mp3s, for example, use this header.</p>
<p>For more details see &lt;http://gabriel.mp3-tech.org/mp3infotag.html&gt;.</p>
<p>´xing' is an alias for this plugin.</p>
 <h3>nfo</h3>
<p>Create NFO files for each directory scanned. Each directory scanned is treated as an album and a NFO (&lt;http://en.wikipedia.org/wiki/.nfo&gt;) file is written to standard out.</p>
<p>NFO files are often found in music archives.</p>

 <h3>stats</h3>
<p>Computes statistics for all audio files scanned.</p>

<dl> 
<dt><b>--verbose</b></dt> 
<dd>Show details for each file with rule violations.   </dd>
</dl> <h3>xep-118</h3>
<p>Outputs all tags in XEP-118 XML format.</p>
<p>See: &lt;http://xmpp.org/extensions/xep-0118.html&gt;</p>

 <h2>CONFIGURATION FILE</h2>
<p>Command line options can be read from a configuration file using the -C/--config option. It expects a path to an Ini (&lt;http://docs.python.org/2/library/configparser.html&gt;) file contain sections with option values. For a sample config file see /usr/share/doc/eyeD3/examples/config.ini.</p>
<p>If the file ´${HOME}/.eyeD3/config.ini' exists it is loaded each time eyeD3 is run and the values take effect. This can be disabled with ´--no-config'.</p>

 <h2>SEE ALSO</h2>
<p>http://eyed3.nicfit.net/</p>
 <h2>AUTHOR</h2>
<p>eyeD3 was written by Travis Shirk &lt;travis@pobox.com&gt;.</p>
