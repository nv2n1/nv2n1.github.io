---
title: "kid3-cli(1)"
name: "kid3-cli"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kid3-cli/"
description: "kid3, kid3-qt, kid3-cli – Kid3 ID3 Tagger"
---

<p>kid3, kid3-qt, kid3-cli – Kid3 ID3 Tagger</p> <h2>SYNOPSIS</h2>
<p>kid3 [--help | --author | --version | --license | --desktopfile FILE] [FILE...]</p><p>kid3-qt [--portable] [Qt-options] [FILE...]</p><p>kid3-cli [--portable] [--dbus] [-h | --help] [-c COMMAND1] [-c COMMAND2...] [FILE...]</p><h2>OPTIONS</h2>
<p><b>--portable</b></p>
<p>Store configuration in file kid3.ini inside application folder.</p>
<p><i>FILE</i></p>
<p>If <i>FILE</i> is the path to a folder, it will be opened. If one or more file paths are given, their common folder is opened and the files are selected.</p> <h3>kid3</h3>
<p><b>--help</b></p>
<p>Show help about options.</p>
<p><b>--author</b></p>
<p>Show author information.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>--license</b></p>
<p>Show license information.</p>
<p><b>--desktopfile </b><b>FILE</b></p>
<p>The base file name of the desktop entry for this application.</p> <h3>kid3-qt</h3>
<p><b>Qt-options</b></p>
<p>See <b>qt5options</b>(7).</p> <h3>kid3-cli</h3>
<p><b>--dbus</b></p>
<p>Activate the D-Bus interface.</p>
<p><b>-c</b></p>
<p>Execute a command. Multiple <b>-c</b> options are possible, they are executed in sequence. See the section about kid3-cli for a description of the available commands.</p>
<p><b>-h</b>|<b>--help</b></p>
<p>Show help about options and commands.</p> <h2>INTRODUCTION</h2>
<p>Kid3 is an application to edit the ID3v1 and ID3v2 tags in MP3 files in an efficient way. These tags can be edited by most MP3 players, but not in a very comfortable and efficient way. Moreover the tags in Ogg/Vorbis, Opus, DSF, FLAC, MPC, APE, MP4/AAC, MP2, Speex, TrueAudio, WavPack, WMA, WAV, AIFF files and tracker modules (MOD, S3M, IT, XM) are supported too.</p>
<p>Kid3 does not grab nor encode MP3 files, but it is targeted to edit the ID3 tags of all files of an album in an efficient way, i.e. with as few mouse clicks and key strokes as possible. Where most other programs can edit either ID3v1 or ID3v2 tags, Kid3 has full control over both versions, can convert tags between the two formats and has access to all ID3v2 tags. Tags of multiple files can be set to the same value, e.g. the artist, album, year and genre of all files of an album typically have the same values and can be set together. If the information for the tags is contained in the file name, the tags can be automatically set from the file name. It is also possible to set the file name according to the tags found in the file in arbitrary formats.</p>
<p>The editing task is further supported by automatic replacement of characters or substrings, for instance to remove illegal characters from filenames. Automatic control of upper and lower case characters makes it easy to use a consistent naming scheme in all tags.</p>
<p>The tag information for full albums can be taken from <b>gnudb.org</b>[1], <b>MusicBrainz</b>[2], <b>Discogs</b>[3], <b>Amazon</b>[4] or other sources of track lists. The import format is freely configurable by regular expressions.</p>
<p>Please report any problems or feature requests to the author.</p> <h2>USING KID3</h2> <h3>Kid3 features</h3>
<p>•Edit ID3v1.1 tags</p>

<p>•Edit all ID3v2.3 and ID3v2.4 frames</p>

<p>•Edit tags of multiple files</p>

<p>•Convert between ID3v1 and ID3v2 tags</p>

<p>•Edit MP3, Ogg/Vorbis, Opus, DSF, FLAC, MPC, APE, MP4/AAC, MP2, Speex, TrueAudio, WavPack, WMA, WAV and AIFF tags</p>

<p>•Generate tags from filename</p>

<p>•Generate tags from the contents of tag fields</p>

<p>•Generate filename from tags</p>

<p>•Generate and change folder names from tags</p>

<p>•Generate playlist file</p>

<p>•Automatic case conversion and string translation</p>

<p>•Import from <b>gnudb.org</b>[1], <b>MusicBrainz</b>[2], <b>Discogs</b>[3], <b>Amazon</b>[4] and other data sources</p>

<p>•Export as CSV, HTML, playlist, Kover XML and other formats. Exported CSV files can be imported again.</p> <h3>Example Usage</h3>
<p>This section describes a typical session with Kid3. Let's assume we have a folder containing MP3 files with the tracks from the album &quot;Let's Tag&quot; from the band &quot;One Hit Wonder&quot;. The folder is named in the &quot;artist - album&quot; format, in our case One Hit Wonder - Let's Tag. The folder contains the tracks in the &quot;track title.mp3&quot; format, which I think is useful because the filenames are short (important when using mobile MP3 players with small displays) and in the correct order when sorted alphabetically (important when using hardware MP3 players which play the tracks in alphabetical order or in the order in which they are burnt on CD and that order is alphabetical when using <b>mkisofs</b>). Besides this, the artist and album information is already in the folder name and does not have to be repeated in the filename. But back to our example, the folder listing looks like this:</p>
<p>01 Intro.mp3</p>
<p>02 We Only Got This One.mp3</p>
<p>03 Outro.mp3</p>
<p>These files have no tags yet and we want to generate them using Kid3. We use File → Open menu item (or toolbar button) and select one of the files in this folder. All files will be displayed in the file listbox. Lazy as we are, we want to use the information in the folder and file names to generate tags. Therefore we select all files, then click the To: Tag 1 button in the File section. This will set the title, artist, album and track values in all files. To set the year and genre values of all files, we keep all files selected and type in &quot;2002&quot; for the Date and select &quot;Pop&quot; from the Genre combobox. To set only these two values, their check boxes are automatically checked and all other check boxes are left unchecked. Now we change the selection by only selecting the first file and we see that all tags contain the correct values. The tags of the other files can be verified too by selecting them one by one. When we are satisfied with the tags, we use File → Save menu item (or toolbar button). Selecting File → Create Playlist menu item (or toolbar button) will generate a file One Hit Wonder - Let's Tag.m3u in the folder.</p> <h2>COMMAND REFERENCE</h2> <h3>The GUI Elements</h3>
<p>The Kid3 GUI is separated in six sections: At the left are the file and folder listboxes, the right side contains the File, Tag 1, Tag 2 and Tag 3 sections.</p>
<p>To navigate between the different sections using the keyboard, several keyboard shortcuts are supported. In the tag sections, the shortcuts are active while not editing text or when being in the first column.</p>

<p>•Alt+Left: Go to previous section (Command+[ on macOS®)</p>

<p>•Alt+Right: Go to next section (Command+] on macOS®)</p>

<p>•Ctrl+Shift+V: From other tag</p>

<p>•Ctrl+C: Copy</p>

<p>•Ctrl+V: Paste</p>

<p>•Shift+Delete: Remove</p>

<p>•F2: Edit</p>

<p>•Insert: Add</p>

<p>•Delete: Delete</p>
<p><b>File List</b> <br/>
</p> <p>The file list contains the names of all the files in the opened folder which match the selected file name filter (typically *.mp3 *.ogg *.opus *.dsf *.flac *.mpc *.aac *.m4a *.m4b *.m4p *.mp4 *.mp2 *.spx *.tta *.wv *.wma *.wav *.aiff *.ape). A single or multiple files can be selected. To select no file, click into the empty area after the listbox entries. The selection determines the files which are affected by the operations which are available by using the buttons described below.</p>
<p>Besides Name, also other columns Size, Type, Date Modified with file details can be displayed. Columns can be hidden by unchecking their name in the context menu of the list header. The order of the columns can be changed by drag and drop. The sort order can be toggled by clicking on the column header.</p>
<p>The values of the standard tags can also be displayed and edited in columns of the file list.</p>
<p>At the left of the names an icon can be displayed: a disc to show that the file has been modified or information about which tags are present (V1, V2, V1V2 or NO TAG, no icon is displayed if the file has not been read in yet).</p>
<p>Folders are displayed with a folder icon. If a folder is opened, its files are displayed in a hierarchical tree. By selecting files from subfolders, operations can be executed on files in different folders, which is useful if the music collection is organized with a folder for each artist containing folders for albums of this artist.</p>
<p>Clicking the right mouse button inside the file list opens a context menu with the following commands:</p>

<p>•Expand all: Expands all folder trees (only the current tree if the Shift key is pressed)</p>

<p>•Collapse all: Collapses all folder trees</p>

<p>•Rename: Changes the name of a file</p>

<p>•Move to Trash: Moves a file to the trash</p>

<p>•Play: Plays a file, see Play. If the selected file is a playlist, the files of the playlist will be played.</p>

<p>•Edit: Edit a playlist, see Edit Playlist.</p>

<p>•The subsequent entries are user commands, which can be defined in the User Actions tab of Configure Kid3. The playback on double click can also be activated there.</p><p>When Select file on play is activated, the currently played track is automatically selected in the file list.</p>  <p><b>Edit Playlist</b> <br/>
</p> <p>A playlist can be created empty or containing the tracks of a folder, see Create Playlist. The playlist file created in such a way can be edited by double click or using Edit from the file list context menu. A dialog with the entries of the playlist is shown. It is possible to open multiple playlists simultaneously.</p>
<p>New entries can be added by drag and drop from the file list, a file manager or another playlist. If an entry is dragged from another playlist, it will be moved or copied depending on the system. To invoke the other operation, respectively, the Shift, Ctrl or Alt (to copy instead of move on macOS®) key has to be pressed. Reordering entries within the playlist is also possible via drag and drop. Alternatively, entries can be moved using the keyboard shortcuts Ctrl+Shift+Up and Ctrl+Shift+Down (on macOS® Command has to be pressed instead of Ctrl). An entry can be removed using the Delete key.</p>
<p>Please note the following: To drag entries from the file list, they have to be held at the left side (near the icons), the same gesture at the right side will perform a multi selection, such an action is hereby still easily possible.</p>
<p>When a playlist has been modified, the changes can be stored using Save or discarded using Cancel. When the window is closed, a confirmation prompt is shown if there are unsaved changes.</p>
<p>Tracks selected in a playlist will be automatically selected in the file list, thereby making it possible to edit their tags.</p>
<p>To execute actions on a playlist, its file must be selected in the file list. Edit from the context menu will lead to the dialog described in this section, and Play will start the media player with the tracks from the playlist. User actions can act on playlists, for example Export Playlist Folder, which copies the files from a playlist into a folder.</p> <p><b>Folder List</b> <br/>
</p> <p>The folder list contains the names of the folders in the opened folder, as well as the current (.) and the parent (..) folder. It allows one to quickly change the folder without using the Open command or drag and drop.</p>
<p>Column visibility, order and sorting can be configured as described in the section about the file list.</p> <p><b>File</b> <br/>
</p> <p>Shows information about the encoding (MP3, Ogg, Opus, DSF, FLAC, MPC, APE, MP2, MP4, AAC, Speex, TrueAudio, WavPack, WMA, WAV, AIFF), bit rate, sample rate, channels and the length of the file.</p>
<p>The Name line edit contains the name of the file (if only a single file is selected). If this name is changed, the file will be renamed when the Save command is used.</p>
<p>The Format combo box and line edit contains the format to be used when the filename is generated from the first or the second tag. The filename can contain arbitrary characters, even a folder part separated by a slash from the file name, but that folder must already exist for the renaming to succeed. The following special codes are used to insert tag values into the filename:</p>

<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track (e.g. 01)</p>

<p>•%t %{track.n} Track with field width n (e.g. 001 for %{track.3})</p>

<p>•%T %{tracknumber} Track (without leading zeros, e.g. 1)</p>

<p>•%g %{genre} Genre</p>

<p>•%{ignore} Ignored when generating tags from the file name</p>
<p>The format codes are not restricted to the examples given above. Any frame name can be used, for instance unified frame names like <b>%{albumartist}</b>, <b>%{discnumber.1}</b>, <b>%{bpm}</b> or format specific names like <b>%{popm}</b>.</p>
<p>It is possible to prepend and append strings to the replacement for a format code by adding them in double quotes inside the curly braces of a format code. These strings will only be put into the resulting string if the format code yields a nonempty value. For example, if the file name shall both contain the title and the subtitle, one could use <b>%{title} [%{subtitle}]</b> in the format string. But this would result in a string ending with [] if no subtitle frame exists for a file. In order to omit the brackets if no subtitle is present, <b>%{title}%{&quot; [&quot;subtitle&quot;]&quot;}</b> shall be used instead. This will omit the brackets, the leading space and the subtitle if not subtitle exists.</p>
<p>The list of available formats can be edited in the dialog which appears when clicking the Filename from tag button in the File tab of the settings.</p>
<p>A second Format combo box (with arrow down) is used to generate the tags from the filename. If the format of the filename does not match this pattern, a few other commonly used formats are tried.</p>
<p>Some commonly used filename formats are already available in the combo box, but it is also possible to type in some special format into the line edit.</p>
<p>The list of available formats can be edited in the dialog which appears when clicking the Tag from filename button in the File tab of the settings.</p>
<p>Internally, a regular expression is built from the format codes. If advanced regular expressions are required, the format to generate the tags from the filenames can be given as a complete regular expression with captures which are preceded by the format codes, e.g. to extract the track numbers without removal of leading zeros, a format like &quot;<b>/%{track}(\d+) %{title}(.*)</b>&quot; could be used.</p>
<p>From: Tag 1, Tag 2: Sets the filename using the selected format and the first tag or the second tag, respectively.</p>
<p>To: Tag 1, Tag 2: The tags are set from the filename. First, the format specified in Format is used. If the existing filename does not match this format, the following formats are tried:</p>

<p>•Artist - Album/Track Song</p>

<p>•Album/Track - Artist - Song</p>

<p>•/Artist - Album - Track - Song</p>

<p>•Album/Artist - Track - Song</p>

<p>•Album/Artist - Song</p>

<p>•Artist/Album/Track Song</p>
<p>If a single file is selected, the GUI controls are filled with the values extracted from the filename. If multiple files are selected, the tags of the files are directly set according to the filenames.</p> <p><b>Tag 1</b> <br/>
</p> <p>The line edit widgets for Title, Artist, Album, Comment, Date, Track Number and Genre are used to edit the corresponding value in the first tag of the selected files. The value will be changed when the file selection is altered or before operations like Save and Quit and when the corresponding check box at the left of the field name is checked. This is useful to change only some values and leave the other values unchanged.</p>
<p>If a single file is selected, all check boxes are checked and the line edit widgets contain the values found in the tags of this file. If a tag is not found in the file, the corresponding empty value is displayed, which is an empty string for the Title, Artist, Album and Comment line edits, 0 for the numerical Date and Track Number edits and an empty selected value for the Genre combo box. The values can be changed and if the corresponding check box is checked, they will be set for the selected file after the selection is changed. The file is then marked as modified by a disk symbol in the file listbox but remains unchanged until the Save command is used.</p>
<p>If multiple files are selected, only the values which are identical in all selected files are displayed. In all other controls, the empty values as described above are displayed. All check boxes are unchecked to avoid unwanted changes. If a value has to be set for all selected files, it can be edited and the check box has to be set. The values will be set for all selected files when the selection is changed and can be saved using the Save command.</p>
<p>The check boxes also control the operation of most commands affecting the tags, such as copy, paste and transfer between tags 1 and 2. To make it easier to use with multiple files where all check boxes are unchecked, these commands behave in the same way when all check boxes are checked and when all check boxes are unchecked.</p>
<p>From Tag 2: The tag 1 fields are set from the corresponding values in tag 2. If a single file is selected, the GUI controls are filled with the values from tag 2. If multiple files are selected, the tags of the files are directly set.</p>
<p>Copy: The copy buffer is filled with the Tag 1 values. Only values with checked check box will be used in subsequent Paste commands.</p>
<p>Paste: Pastes the values from the copy buffer into the GUI controls.</p>
<p>Remove: This will set all GUI controls to their empty values which results in removing all values. The saved file will then contain no tag 1.</p> <p><b>Tag 2</b> <br/>
</p> <p>The GUI controls function in the same way as described for the Tag 1 section, but the size of the strings is not limited.</p>
<p>For the tag 2 Genre you can also use your own names besides the genres listed in the combo box, just type the name into the line edit.</p>
<p>The tag 2 cannot only contain the same values as the tag 1, the format is built in a flexible way from several frames which are themselves composed of several fields. The tag 2 table shows all the frames which are available in the selected file.</p>
<p>Edit: This will open a window which allows one to edit all fields of the selected frame. If multiple files are selected, the edited fields are applied to all selected files which contain such a frame.</p>
<p>Add: A requester to select the frame type will appear and a frame of the selected type can be edited and added to the file. This works also to add a frame to multiple selected files.</p>
<p>Delete: Deletes the selected frame in the selected files.</p>
<p>Drag album artwork here is shown if the file does not contain embedded cover art. A picture can be added using drag and drop from a browser or file manager and will be displayed here. Picture frames can be edited or added by double clicking on this control.</p> <p><b>Tag 3</b> <br/>
</p> <p>Some files can have more than two tags, and a third tag section is visible. The following file types can have such a Tag 3 section:</p>

<p>•MP3 files can have an ID3v1.1 tag, an ID3v2 (2.3.0 or 2.4.0) tag and in the third section an APE tag. Such APE tags are used for replay gain information. In the Tag 3 section, this information is visible, and the APE tag can be removed with the Remove button.</p>

<p>•The RIFF INFO chunk of WAV files is available in the Tag 3 section because the Tag 1 section is dedicated to ID3v1.1 tags and handles their restrictions. The Tag 2 is still used for ID3v2.4.0 tags, which are also supported for WAV files, but RIFF INFO chunks seem to be supported better.</p>

<p>•FLAC files normally use a Vorbis comment for their meta data. However, there are FLAC files which have ID3v1 and ID3v2 tags, which can be found in the Tag 1 and Tag 3 sections. ID3 tags in FLAC files are only supported by TagLib, therefore the OggFlacMetadata plugin has to be disabled in the Plugins tab of the settings.</p>
<p>The GUI controls work in the same way as in the Tag 2 section.</p> <p><b>Synchronized Lyrics and Event Timing Codes</b> <br/>
</p> <p>For information synchronized with the audio data, a specific editor is available. These frames are supported for ID3v2.3.0 and ID3v2.4.0 tags. To add such a frame, the specific frame name has to be selected in the list which appears when the Add button is clicked - Synchronized Lyrics or Event Timing Codes, respectively. The editor is the same for both types, for the event timing codes, only a predefined set of events is available whereas for the synchronized lyrics, text has to be entered. In the following, editing synchronized lyrics is explained.</p>
<p>A file having an ID3v2 tag is selected, the lyrics editor is entered using Add and selecting Synchronized Lyrics. For an existing Synchronized Lyrics frame, it is selected and Edit is clicked. The player is automatically opened with the current file so that the file can be played and paused to synchronize lyrics.</p>
<p>The settings at the top of the SYLT editor normally do not have to be changed. If the lyrics contains characters which are not present in the Latin 1 character set, changing the text encoding to UTF16 (or UTF8 for ID3v2.4.0) is advisable. For English lyrics and maximum compatibility, ISO-8859-1 should be used.</p>
<p>The Lyrics section has five buttons at the top. Add will add a new time event in the table. The time is taken from the position of the player, thus adding an entry while playing the track will add a line for the currently played position. The events in the table have to be chronologically ordered, therefore the row will be inserted accordingly. Entries with an invalid time are treated specially: If the currently selected row has an invalid time, its time stamp will be replaced by the current time instead of adding a new row. If the current time is not invalid, the first row with an invalid time will be used if present. This behavior should facilitate adding time stamps if the lyrics text is already in the table but the time stamps are missing (which is the case when importing unsynchronized lyrics). Note that the invalid time is represented as 00:00.00, i.e. the same as the time at the absolute beginning of the track, which is not invalid. To make a time invalid, press the Delete key, or use Clear from the context menu. New rows inserted using Insert row from the context menu or created when importing unsynchronized lyrics with From Clipboard or Import also contain invalid time stamps. Rows in the table can be deleted by clicking the Delete button or using Delete rows from the context menu.</p>
<p>Synchronized lyrics can be imported from a file using Import. The expected format is simple or enhanced LRC. If the selected file does not contain a square bracket in the first line, it is supposed to be a simple text file with unsynchronized lyrics. The lines from such a file are then imported having invalid time stamps. The time information can be added using the Add button or by manual entry. It is also possible to import lyrics via copy-paste using From Clipboard. Synchronized lyrics can be written to LRC files using Export. Note that only entries with valid time stamps will be exported and that the entries will be sorted by time. Entries with invalid time won't be stored in the SYLT frame either, so make sure to include all timing information before leaving the dialog.</p>
<p>The <b>ID3 specification</b>[5] suggests a time stamp for each syllable. However most players only support the granularity of a line or sentence. To support both use cases, Kid3 follows the same conventions as <b>SYLT Editor</b>[6]. Text which is entered into the table is assumed to start a new line unless it starts with a space or a hyphen. Exceptions to this rule are possible by starting a line with an underscore ('_') to force continuation or a hash mark ('#') to force a new line. These escape characters are not stored inside the SYLT frame. Inside the SYLT frame, new lines start with a line feed character (hex 0A) whereas continuations do not. When reading SYLT frames, Kid3 checks if the first entry starts with a line feed. If this is not the case, it is assumed that all entries are new lines and that no syllable continuations are used.</p>
<p>While the track is played, the row associated with the current playing position is highlighted, so that the correctness of the synchronization information can be verified. If an offset has to be added to one or more time stamps, this can be accomplished with the Add offset context menu. Negative values can be used to reduce the time. Using Seek to position in the context menu, it is possible to set the playing position to the time of the selected row.</p>
<p><i>Recommended procedure to add new synchronized lyrics</i></p>

<p>•Get the unsynchronized lyrics, e.g. using Lyrics → Embed Lyrics from the file list context menu.</p>

<p>•Copy the unsynchronized lyrics to the clipboard, just go to the Lyrics row in the frame table and press Ctrl+C.</p>

<p>•Add a synchronized lyrics frame (Add..., Synchronized Lyrics, OK), click From Clipboard.</p>

<p>•Now all lines from the unsynchronized lyrics are in the table, all time stamps are invalid (0:0:0.00). You can delete empty entries beforehand.</p>

<p>•Start playing the song by clicking the play button ► in the play toolbar at the bottom of the main window.</p>

<p>•When the next lyrics line with invalid timestamp comes, click Add or press Alt+A, the timestamp will be updated.</p>

<p>•Continue like this until all timestamps are set. If you missed something, stop playback and clear the timestamps using the Delete key or by selecting them and using Clear from the context menu. To restart playback from a given timestamp, use Seek to position from the context menu.</p>
 <p><b>Chapters in MP4 Files</b> <br/>
</p> <p>MP4 audiobooks typically have a .m4b extension and are rather large because they contain all chapters in a single file. To navigate in such files, they can contain chapter marks, which can be edited in Kid3 in a pseudo &quot;Chapters&quot; frame using the same editor which is used for synchronized lyrics. There are two types of chapters in MP4 files: &quot;Nero&quot; and &quot;QuickTime (QT)&quot;.</p>
<p>The chapter information in MP3 audiobooks is stored in multiple &quot;Chapter&quot; (CHAP) frames which are referenced by a &quot;Table of Contents&quot; (CTOC) frame, and these frames have embedded subframes. To edit this information in a single place, a pseudo &quot;Chapters&quot; frame can also be used for ID3v2 tags. Its contents are used to create the real chapter, table of contents and embedded frames: The Description is used as the table of contents title, the Text column contains the chapter titles, and the corresponding Time value will be the chapter start time and the end time of the preceding chapter. The end time of last chapter is determined by the Time of the last row if its Text is empty.</p> <h3>The File Menu</h3>
<p>File → Open... (Ctrl+O)</p>
<p>Opens a folder. All files matching the selected file name filter will be displayed in the file listbox and the chosen file is selected.</p>
<p>File → Open Recent</p>
<p>Opens a recently opened folder.</p>
<p>File → Open Folder... (Ctrl+D)</p>
<p>Opens a folder. All files matching the selected file name filter will be displayed in the file listbox.</p>
<p>File → Reload (F5)</p>
<p>Reload folder. Modified files have to be saved before. Expanded subfolders will be collapsed.</p>
<p>File → Save (Ctrl+S)</p>
<p>Saves all changed files in the folder. The changed files are marked with a disk symbol in the file listbox. If any file names have been changed, those files will be renamed.</p>
<p>File → Revert</p>
<p>Reverts the changes of one or multiple files. If no files are selected in the file listbox, the changes of all files will be reverted, else only the changes of the selected files are reverted.</p>
<p>File → Import...</p>
<p>The Import dialog can be used to import data directly from a freedb.org server, from a MusicBrainz server, from Discogs, Amazon or other sources of album track lists in textual format.</p><p>Import from a freedb.org server is possible using a dialog which appears when From Server: gnudb.org is selected. The artist and album name to search for can be entered in the two topmost fields, the albums which match the query will be displayed when Find is clicked and the results from <b>www.gnudb.org</b>[7] are received. Importing the track data for an album is done by double-clicking the album in the list. The freedb.org server to import from can be selected as well as the CGI path. The imported data is displayed in the preview table of the import dialog. When satisfied with the displayed tracks, they can be imported by terminating the import dialog with OK.</p>
<p>If you already have a search result open in the web browser, you can enter the URL into the first search field. The result will then appear in the album list and can be directly imported into Kid3.</p>
<p>An e-mail address registered at <b>gnudb.org</b>[8] can be entered into the Token field.</p>
<p>A search on the Discogs server can be performed using Discogs. As in the gnudb.org dialog, you can enter artist and album and then choose from a list of releases. A Token can be entered to use the RESTful Discogs API instead of their web interface, which is often changed, thereby breaking the import parser. You have to register for an account on <b>Discogs</b>[9] and then generate a token on their web site (Settings/Developers, Generate new token). Don't forget to Save Settings after entering the token in order to use it in subsequent requests too. If Standard Tags is marked, the standard information is imported, e.g. artist, album, and title. If Additional Tags is marked, more information is imported if available, e.g. performers, arrangers, or the publisher. If Cover Art is marked, cover art will be downloaded if available.</p>
<p>A search on Amazon can be performed using Amazon. As in the gnudb.org dialog, you can enter artist and album and then choose from a list of releases. If Additional Tags is marked, more information is imported if available, e.g. performers, arrangers, or the publisher. If Cover Art is marked, cover art will be downloaded if available.</p>
<p>You can search in the same way in the release database of MusicBrainz using From MusicBrainz Release. The workflow is the same as described for From gnudb.org.</p>
<p>Import from a MusicBrainz server is possible using the dialog which appears when From MusicBrainz Fingerprint is selected. The Server can be selected as in the freedb import dialog. Below is a table displaying the imported track data. The right column shows the state of the MusicBrainz query, which starts with &quot;Pending&quot; when the dialog is opened. Then the fingerprint is looked up and if it does not yield a result, another lookup using the tags in the file is tried. Thus it can be helpful for a successful MusicBrainz query to store known information (e.g. artist and album) in the tags before the import. If a result was found, the search ends in the state &quot;Recognized&quot;, otherwise nothing was found or multiple ambiguous results and one of them has to be selected by the user. OK and Apply use the imported data, Cancel closes the dialog. The closing can take a while since the whole MusicBrainz machinery has to be shut down.</p>
<p>For the import of textual data, From File/Clipboard opens a subdialog, where several preconfigured import formats are available. The first two, &quot;CSV unquoted&quot; and &quot;CSV quoted&quot; can be used to import data which was exported by the Export dialog. The CSV data can be edited with a spreadsheet, and shall be written using tabs as delimiters. Import should then be possible using &quot;CSV quoted&quot;, which is more flexible than &quot;CSV unquoted&quot;. However, its fields cannot contain any double quotes. If you only export from Kid3 and import later, &quot;CSV unquoted&quot; can be used as a simple format for this purpose. Note that there are also &quot;Export CSV&quot; and &quot;Import CSV&quot; commands in the context menu of the file list, which use scripts to export and import CSV data in a more complete, powerful and flexible way.</p>
<p>The next format, &quot;freedb HTML text&quot;, can be used to copy information from an HTML page of <b>freedb.org</b>[10]. Search an album in freedb and if the desired information is displayed in the web browser, copy the contents to the clipboard. Then click the From Clipboard button and the imported tracks will be displayed in the preview table at the top of the dialog. If you are satisfied with the imported data, terminate the dialog with OK, which will insert the data into the tags of the current folder. The destination (Tag 1, Tag 2 or Tag 1 and Tag 2) can be selected with a combo box. The files in the current folder should be in the correct track order to get their tags assigned. This is the case if they are numbered.</p>
<p>The next preconfigured import format, &quot;freedb HTML source&quot;, can be used, if the data is available as an HTML document. Import is possible using the From File button, which opens a file selector, or copying its contents from an editor and then importing from clipboard. This format can be useful for offline import, although the HTML document could also be opened in a browser and then be imported in the first format via the clipboard.</p>
<p>More preconfigured formats, e.g. &quot;Track Title Time&quot;, are available. An empty custom format can be created with Add to be set by the user. Two lines below the format name can be set with a regular expression to capture the fields from the import text. The first regular expression will be parsed once per document to gather per-album data such as artist, album, year and genre. The second line is tried to match from the start of the document to the end to get track data, usually number and title. The regular expressions include all the features offered by Qt(TM), which is most of the what Perl offers. Bracketing constructs &quot;(..)&quot; create capture buffers for the fields to import and are preceded by Kid3 specific codes to specify which field to capture. The codes are the same as used for the filename format, besides the codes listed below, any frame name is possible:</p>

<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track</p>

<p>•%g %{genre} Genre</p>

<p>•%d %{duration} Duration</p>
<p>For example, a track regular expression (second line) to import from an .m3u playlist could be &quot;%{track}(\d+)\s+%{title}(\S[^\r\n]*)\.mp3[\r\n]&quot;. All formats can be changed by editing the regular expressions and the name and then clicking Save Settings. They will be stored in the kid3rc file in the configuration folder. This file can be directly edited to have more import formats or it can be deleted to revert to the default formats. Formats can be deleted using Remove.</p>
<p>Accuracy shows an estimation of how good the imported information matches the given tracks. It uses track durations or file names to calculate the level of similarity in percent. Cover Art shows the URL of the album cover image which will be downloaded.</p>
<p>To check whether the imported tracks match the current set of files, the duration of the imported tracks can be compared with the duration of the files. This option can be enabled with the check box Check maximum allowable time difference (sec): and the maximum tolerated difference in time can be set in seconds. If a mismatch in a length is detected, the length is displayed with a red background in the preview table.</p>
<p>If the files are ordered differently than the imported tracks, their assigned tracks have to be changed. This task can be facilitated using the Match with option with the buttons Length, Track, and Title, which will reorder the tracks according to the corresponding field. To correct the assignments manually, a track can be dragged with the left mouse button and the Ctrl key hold down, and then dropped at the new location.</p>
<p>If there are more imported tracks than files, for example if the current folder contains only the second disc of a two disc album but the tracks of both discs are imported, it is possible to delete the tracks of the first disc by selecting them by clicking on the row label of the first track, then clicking on the row label of the last track of the first disc while holding down the Shift key, and finally removing the tracks by pressing the Delete key.</p>
<p>When the import dialog is opened, it contains the actual contents of the tags. The tag type (Tag 1, Tag 2, Tag 1 and Tag 2) can be selected using the Destination combo box. The button on the right of this combo box can be used to revert the table to the current contents of the tags. The check boxes in the first table column can be used to select the tracks which are imported. This can be useful if a folder contains the tracks of both CDs of a double CD and only the tracks of the second CD have to be imported.</p>
<p>To identify the tracks which are imported, it is possible to display the file names or the full paths to the files using the context menu of the table header. The values in the import table can be edited. The revert-button to the right of the Destination combo box can be used to restore the contents of the tags, which can also be useful after changing the Destination.</p>
<p>Almost all dialogs feature a Save Settings button, which can be used to store the dialog specific settings and the window size persistently.</p>
<p>From Tags leads to a subdialog to set tag frames from the contents of other tag frames. This can be used to simply copy information between tags or extract a part from one frame and insert it in another.</p>
<p>As in the import from file/clipboard dialog, there are freely configurable formats to perform different operations. Already preconfigured are formats to copy the Album value to Album Artist, Composer or Conductor, and to extract the Track Number from Title fields which contain a number. There is also a format to extract a Subtitle from a Title field.</p>
<p>The following example explains how to add a custom format, which sets the information from the Subtitle field also in the Comment field. Create a new format using Add button and set a new name, e.g. &quot;Subtitle to Comment&quot;. Then enter &quot;<b>%{subtitle}</b>&quot; in Source and &quot;<b>%{comment}(.*)</b>&quot; for Extraction and click Save Settings.</p>
<p>The expression in Source can contain format codes for arbitrary tag frames, multiple codes can be used to combine the contents from different frames. For each track, a text is generated from its tags using the Source format, and the regular expression from Extraction is applied to this text to set new values for the tags. Format codes are used before the capturing parentheses to specify the tag frame where the captured text shall be stored. It works in the same way as for the import from file/clipboard.</p>
<p>Import from Tags... is also directly available from the File menu. The difference between these two functions is that the import dialog subdialog operates on all files of the current folder whereas the menu function operates on the selected files (which can be in different folders). The menu function supports an additional code &quot;%{__return}&quot; to return the extracted value, which can be useful with the CLI and QML interfaces.</p> <p>File → Import from gnudb.org...</p>
<p>Import from a freedb.org server using gnudb.org album search. This menu item opens the same import dialog as Import..., but opens directly the gnudb.org dialog.</p>
<p>File → Import from Discogs...</p>
<p>Import from the Discogs server. This menu item opens the same import dialog as Import..., but opens directly the From Discogs dialog.</p>
<p>File → Import from Amazon...</p>
<p>Import from Amazon. This menu item opens the same import dialog as Import..., but opens directly the From Amazon dialog.</p>
<p>File → Import from MusicBrainz Release...</p>
<p>Import from the MusicBrainz release database. This menu item opens the same import dialog as Import..., but opens directly the From MusicBrainz Release dialog.</p>
<p>File → Import from MusicBrainz Fingerprint...</p>
<p>Import from a MusicBrainz server. This menu item opens the same import dialog as Import..., but opens directly the From MusicBrainz Fingerprint dialog.</p>
<p>File → Import from Tags...</p>
<p>Like From Tags, but the import is applied to the selected files.</p>
<p>File → Automatic Import...</p>
<p>Automatic Import allows one to import information for multiple albums from various web services. If folders are selected in the file list, track data for the selected folders will be imported. If no folder is selected, all folders in the file list will be imported.</p><p>The tag type (Tag 1, Tag 2, Tag 1 and Tag 2) can be selected using the Destination combo box.</p>
<p>Profiles determine which servers will be contacted to fetch album information. Some profiles are predefined (All, MusicBrainz, Discogs, Cover Art), custom profiles can be added using the Add button at the right of the Profile combo box.</p>
<p>The table below shows the servers which will be used when importing album information using the selected profile. The import process for an album is finished if all required information has been found, so the order of the rows in the table is important. It can be changed using the Move Up and Move Down buttons. Edit can be used to change an existing entry. The Server selection offers the same servers as can be used in the import functions. Standard Tags, Additional Tags, Cover Art determine the information which shall be fetched from the server. Finally, Accuracy is the minimum accuracy which must be achieved to accept the imported data. If the accuracy is insufficient, the next server in the list will be tried. The same dialog containing the server properties appears when Add is clicked to add a new server entry. Existing entries can be deleted using Remove.</p>
<p>To launch an automatic batch import with the selected profile, click Start. Details about the running import are displayed at the top of the dialog. The process can be aborted with the Abort button.</p>
 <p>File → Browse Cover Art...</p>
<p>The Browse Cover Art dialog helps to find album cover art. Artist/Album is filled from the tags if possible. Source offers a variety of websites with album cover art. The URL with artist and album as parameters can be found beneath the name. URL-encoded values for artist and album can be inserted using &quot;<b>%u{artist}</b>&quot; and &quot;<b>%u{album}</b>&quot;, other values from the tags are possible too, as described in Configure Kid3, User Actions. More sources can be entered after the entry &quot;Custom Source&quot; by replacing &quot;Custom Source&quot; with the source's name, pressing Enter, then inserting the URL and finally pressing Save Settings. The resulting browser command is displayed at the top of the dialog and can be started by clicking Browse. The browser, which can be configured in the settings, is started with the selected source. A cover image can then be dragged from the browser into the Kid3 window and will be set in the picture frame of the selected files.</p><p>Because not all browsers support drag and drop of images and the pictures on websites often have a URL, in such cases Kid3 will receive the URL and not the picture. If the URL points to a picture, it will be downloaded. However, if the URL refers to some other web resource, it has to be translated to the corresponding picture. Such mappings are defined in the table URL extraction. The left column Match contains a regular expression which is compared with the URL. If it matches, the captured expressions in parentheses are inserted into the pattern of the right Picture URL column (at the positions marked with \1 etc.). The replaced regular expression contains the URL of the picture. By this means cover art can be imported from Amazon, Google Images, etc. using drag and drop. It is also possible to define your own mappings.</p> <p>File → Export...</p>
<p>The Export Dialog is used to store data from the tags in a file or the clipboard. The editor at the top shows a preview of the data to export. If the export data contain tabulator characters, the export is displayed in a table. The data will be generated from the tags in the current folder according to the configured format.</p><p>The format settings are similar as in the Import dialog: The topmost field contains the title (e.g. &quot;CSV unquoted&quot;), followed by the header, which will be generated at the begin of the file. The track data follows; it is used for every track. Finally, the trailer can be used to generate some finishing text.</p>
<p>The format fields do not contain regular expressions as in the Import dialog, but only output format expressions with special %-expressions, which will be replaced by values from the tags. The whole thing works like the file name format, and the same codes are used plus some additional codes. Not only the codes listed below but all tag frame names can be used.</p>

<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track (e.g. 01)</p>

<p>•%t %{track.n} Track with field width n (e.g. 001 for %{track.3})</p>

<p>•%T %{tracknumber} Track (without leading zeros, e.g. 1)</p>

<p>•%g %{genre} Genre</p>

<p>•%f %{file} File name</p>

<p>•%p %{filepath} Path</p>

<p>•%{modificationdate} Modification date</p>

<p>•%{creationdate} Creation date</p>

<p>•%u %{url} URL</p>

<p>•%{dirname} Folder name</p>

<p>•%d %{duration} Duration in minutes:seconds</p>

<p>•%D %{seconds} Duration in seconds</p>

<p>•%n %{tracks} Number of tracks of the album</p>

<p>•%e %{extension} File extension</p>

<p>•%O %{tag1} The format of tag 1 (ID3v1.1 or empty if not existing)</p>

<p>•%o %{tag2} The format of tag 2 (ID3v2.3.0, ID3v2.4.0, ID3v2.2.0, ID3v2.2.1, Vorbis, APE, MP4, ASF, or empty if not existing)</p>

<p>•%b %{bitrate} Bit rate in kbit/s</p>

<p>•%v %{vbr} VBR or empty (only for ID3v2.3 with id3lib)</p>

<p>•%r %{samplerate} Sample rate in Hz</p>

<p>•%m %{mode} Channel mode (Stereo or Joint Stereo)</p>

<p>•%h %{channels} Number of channels (1 or 2)</p>

<p>•%k %{codec} Codec (e.g. MPEG 1 Layer 3, MP4, Ogg Vorbis, FLAC, MPC, APE, ASF, AIFF, WAV)</p>
<p>A few formats are predefined. &quot;CSV unquoted&quot; separates the fields by tabs. Data in this format can be imported again into Kid3 using the import format with the same name. &quot;CSV quoted&quot; additionally encloses the fields by double quotes, which eases the import into spreadsheet applications. However, the fields shall not contain any double quotes when this format is used. &quot;Extended M3U&quot; and &quot;Extended PLS&quot; generate playlists with extended attributes and absolute path names. &quot;HTML&quot; can be used to generate an HTML page with hyperlinks to the tracks. &quot;Kover XML&quot; creates a file which can be imported by the cover printing program Kover. &quot;Technical Details&quot; provides information about bit rate, sample rate, channels, etc. Finally, &quot;Custom Format&quot; is left empty for definition of a custom format. You can define more formats of your own by adding lines in the file kid3rc in the configuration folder. The other formats can be adapted to your needs.</p>
<p>The Source of the tags to generate the export data (Tag 1 or Tag 2) can be selected with a combo box. Pushing To File or To Clipboard stores the data in a file or on the clipboard. OK and Cancel close the dialog, whereas OK accepts the current dialog settings.</p> <p>File → Create Playlist...</p>
<p>Creates a playlist. The format and contents of the playlist can be set by various options.</p><p>The name of the playlist can be the Same as folder name or use a Format with values from the tags, e.g. &quot;<b>%{artist} - %{album}</b>&quot; to have the artist and album name in the playlist file name. The format codes are the same as for Export. The list of available formats can be edited in the Format section of the Files tab in the settings. Create new empty playlist will make an empty playlist with the given name. The extension depends on the playlist format.</p>
<p>The location of the generated playlist is determined by the selection of the Create in combo box.</p>
<p>Current folder</p>
<p>The playlist is created in the current folder and contains only files of the current folder. The current folder is the folder where the current file is located. If multiple files are selected, the current file is probably the last selected file.</p>
<p>Every folder</p>
<p>A playlist is created in every folder which contains listed files, and each playlist contains the files of that folder.</p>
<p>Top-level folder</p>
<p>Only one playlist is created in the top-level folder (i.e. the folder of the file list) and it contains the listed files of the top-level folder and all of its sub-folders.</p>
<p>The Format of the playlist can be M3U, PLS or XSPF.</p>
<p>If Include only the selected files is checked, only the selected files will be included in the playlist. If a folder is selected, all of its files are selected. If this check box is not activated, all audio files are included in the playlist.</p>
<p>Sort by file name selects the usual case where the files are ordered by file name. With Sort by tag field, it is possible to sort by a format string with values from tag fields. For instance, &quot;<b>%{track.3}</b>&quot; can be used to sort by track number (the &quot;<b>.3</b>&quot; is used to get three digits with leading zeros because strings are used for sorting). It is also possible to use multiple fields, e.g. &quot;<b>%{genre}%{year}</b>&quot; to sort using a string composed of genre and year.</p>
<p>The playlist entries will have relative or absolute file paths depending on whether Use relative path for files in playlist or Use full path for files in playlist is set.</p>
<p>When Write only list of files is set, the playlist will only contain the paths to the files. To generate an extended playlist with additional information, a format string can be set using the Write info using control.</p> <p>File → Quit (Ctrl+Q)</p>
<p>Quits the application.</p> <h3>The Edit Menu</h3>
<p>Edit → Select All (Alt+A)</p>
<p>Selects all files.</p>
<p>Edit → Deselect (Ctrl+Shift+A)</p>
<p>Deselects all files.</p>
<p>Edit → Select All in Folder</p>
<p>Selects all files of the current folder.</p>
<p>Edit → Previous File (Alt+Up)</p>
<p>Selects the previous file.</p>
<p>Edit → Next File (Alt+Down)</p>
<p>Selects the next file.</p>
<p>Edit → Find... (Ctrl+F)</p>
<p>Find strings in the file names and the tags. The Find dialog is a subset of the Replace dialog, which is described below.</p>
<p>Edit → Replace... (Ctrl+R)</p>
<p>This function opens a dialog to find and replace strings in the file names and the tags. The set of frames where the search is performed can be restricted by deactivating the Select all check box and selecting the frames which shall be searched. There are also search options available to search backwards, case sensitively, and to use regular expressions.</p><p>Depending on the number of files, the search might take some time, therefore it can be aborted by closing the dialog.</p> <h3>The Tools Menu</h3>
<p>Tools → Apply Filename Format</p>
<p>When Automatically apply format is switched off for the filename format in the configuration dialog, this menu item can be used to apply the configured format to the names of the selected files. This can also be used to check whether the file names conform with the configured format by applying the format to all saved files and then checking if any files were changed (and therefore marked with a disk symbol in the file listbox).</p>
<p>Tools → Apply Tag Format</p>
<p>When Automatically apply format is switched off for the tag format in the configuration dialog, this menu item can be used to apply the configured format to the tags of the selected files. This can also be used to check whether the tags conform with the configured format by applying the format to all saved files and then checking if any files were changed (and therefore marked with a disk symbol in the file listbox).</p>
<p>Tools → Apply Text Encoding</p>
<p>Sets the Text encoding selected in Settings → Configure Kid3... → Tags section → Tag 2 tab for all selected files. If UTF8 is selected, UTF16 will be used for ID3v2.3.0 tags because UTF8 is not supported for this format.</p>
<p>Tools → Rename Folder...</p>
<p>This dialog offers the possibility to automatically rename the currently open folder according to the tags in the files. Several formats are preconfigured to include information about artist, album and year in the folder name. It is also possible to set a custom format and Edit the list of available formats. The following special codes are used to insert tag values into the folder name:</p>
<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track (e.g. 01)</p>

<p>•%t %{track.n} Track with field width n (e.g. 001 for %{track.3})</p>

<p>•%T %{tracknumber} Track (without leading zeros, e.g. 1)</p>

<p>•%g %{genre} Genre</p>

<p>•%{dirname} Folder name (e.g. %{year&quot; &quot;}%{dirname} will prepend the year to the current folder name)</p>

<p>•%{max-year} The maximum year value found for this folder, can also be used with other codes than &quot;year&quot;</p>

<p>•%{min-year} The minimum year value found for this folder</p>

<p>•%{unq-year} The unique year value found for this folder or empty if not unique</p>
<p>If a folder separator &quot;/&quot; is found in the format, multiple folders are created. If you want to create a new folder instead of renaming the current folder, in the Action combo box select Create Folder instead of Rename Folder. The Source of the tag information can be chosen between Tag 1 and Tag 2, Tag 1 and Tag 2. A preview for the rename operation performed on the first file can be seen in the From and To sections of the dialog.</p>
<p>Multiple folders can be renamed by selecting them.</p> <p>Tools → Number Tracks...</p>
<p>If the track numbers in the tags are not set or have the wrong values, this function can number the tracks automatically in ascending order. The start number can be set in the dialog. If only part of the tracks have to be numbered, they must be selected.</p><p>When Total number of tracks is checked, the number of tracks will also be set in the tags.</p>
<p>It is possible to number the tracks over multiple folders. The folders have to be expanded and selected.</p>
<p>If Reset counter for each folder is checked, track numbering is restarted with the given number for each folder when multiple folders are selected.</p>
<p>The number tracks dialog can also be used to format existing track numbers without changing the values when the check box left to Start number is deactivated. The total number of tracks will be added if the corresponding check box is active, which can be used to set the total for all selected tracks. If only formatting of the existing numbers is desired, this check box has to be deactivated too.</p> <p>Tools → Filter...</p>
<p>The filter can be used to display only those files which match certain criteria. This is helpful if you want to organize a large collection and only edit those files which are not in the desired scheme. The expression defining which files to display uses the same format codes which are used in the file name format, import and export.</p>
<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track (e.g. 01)</p>

<p>•%t %{track.n} Track with field width n (e.g. 001 for %{track.3})</p>

<p>•%T %{tracknumber} Track (without leading zeros, e.g. 1)</p>

<p>•%g %{genre} Genre</p>

<p>•%f %{file} File name</p>

<p>•%p %{filepath} Absolute path to file</p>

<p>•%e %{extension} File extension</p>

<p>•%O %{tag1} The format of tag 1 (ID3v1.1 or empty if not existing)</p>

<p>•%o %{tag2} The format of tag 2 (ID3v2.3.0, ID3v2.4.0, ID3v2.2.0, ID3v2.2.1, Vorbis, APE, MP4, ASF, or empty if not existing)</p>

<p>•%b %{bitrate} Bit rate in kbit/s</p>

<p>•%v %{vbr} VBR or empty (only for ID3v2.3 with id3lib)</p>

<p>•%r %{samplerate} Sample rate in Hz</p>

<p>•%m %{mode} Channel mode (Stereo or Joint Stereo)</p>

<p>•%h %{channels} Number of channels (1 or 2)</p>

<p>•%k %{codec} Codec (e.g. MPEG 1 Layer 3, MP4, Ogg Vorbis, FLAC, MPC, APE, ASF, AIFF, WAV)</p>

<p>•%w %{marked} Marked, is 1 if the file is marked (e.g. because of truncation or standard violation), empty otherwise</p>

<p>•%1a %1{artist}, ... Use the prefix 1 to get values of tag 1</p>

<p>•%2a %2{artist}, ... Use the prefix 2 to get values of tag 2</p>
<p>These codes are replaced with the values for the file, and the resulting strings can be compared with the following operations:</p>

<p>•s1 equals s2: true if s1 and s2 are equal.</p>

<p>•s1 contains s2: true if s1 contains s2, i.e. s2 is a substring of s1.</p>

<p>•s matches re: true if s matches the regular expression re.</p>
<p>True expressions are replaced by 1, false by 0. True values are represented by 1, true, on and yes, false values by 0, false, off and no. Boolean operations are not, and, or (in this order of precedence) and can be grouped by parentheses.</p>
<p>Some filter rules are predefined and can serve as examples for your own expressions:</p>
<p>All</p>
<p>When the file list is filtered - this is shown by &quot;[filtered]&quot; in the window title - and all files shall be displayed again, the filtering can be reverted using this filter. It uses an empty expression, but a true value would have the same effect.</p>
<p>Filename Tag Mismatch</p>
<p><b> not (%{filepath} contains &quot;%{artist} - %{album}/%{track} %{title}&quot;) </b></p><p>Tests if the file path conforms with the file name format. This rule is automatically adapted if the file name format changes.</p> <p>No Tag 1</p>
<p><b> %{tag1} equals &quot;&quot; </b></p><p>Displays only files which do not have a tag 1.</p> <p>No Tag 2</p>
<p><b> %{tag2} equals &quot;&quot; </b></p><p>Displays only files which do not have a tag 2.</p> <p>ID3v2.3.0 Tag</p>
<p><b> %{tag2} equals &quot;ID3v2.3.0&quot; </b></p><p>Displays only files which have an ID3v2.3.0 tag.</p> <p>ID3v2.4.0 Tag</p>
<p><b> %{tag2} equals &quot;ID3v2.4.0&quot; </b></p><p>Displays only files which have an ID3v2.4.0 tag.</p> <p>Tag 1 != Tag 2</p>
<p><b> not (%1{title} equals %2{title} and %1{album} equals %2{album} and %1{artist} equals %2{artist} and %1{comment} equals %2{comment} and %1{year} equals %2{year} and %1{track} equals %2{track} and %1{genre} equals %2{genre}) </b></p><p>Displays files with differences between tag 1 and tag2.</p> <p>Tag 1 == Tag 2</p>
<p><b> %1{title} equals %2{title} and %1{album} equals %2{album} and %1{artist} equals %2{artist} and %1{comment} equals %2{comment} and %1{year} equals %2{year} and %1{track} equals %2{track} and %1{genre} equals %2{genre} </b></p><p>Displays files with identical tag 1 and tag 2.</p> <p>Incomplete</p>
<p><b> %{title} equals &quot;&quot; or %{artist} equals &quot;&quot; or %{album} equals &quot;&quot; or %{year} equals &quot;&quot; or %{tracknumber} equals &quot;&quot; or %{genre} equals &quot;&quot; </b></p><p>Displays files with empty values in the standard tags (title, artist, album, date, track number, genre).</p> <p>No Picture</p>
<p><b> %{picture} equals &quot;&quot; </b></p><p>Displays only files which do not have a picture.</p> <p>Marked</p>
<p><b> not (%{marked} equals &quot;&quot;) </b></p><p>Displays only files which are marked because they violate the ID3 standard, are truncated or the picture is too large.</p> <p>Custom Filter</p>
<p>To add your own filter, select this entry. For instance, if you want to have a filter for artists starting with &quot;The&quot;, replace &quot;Custom Filter&quot; with the name &quot;The Bands&quot; and press Enter. Then insert the following expression into the line edit:</p><p><b> %{artist} matches &quot;The.*&quot; </b></p>
<p>Then click Save Settings. Click Apply to filter the files. All files processed are displayed in the text view, with a &quot;+&quot; for those who match the filter and a &quot;-&quot; for the others. When finished, only the files with an artist starting with &quot;The&quot; are displayed, and the window title is marked with &quot;[filtered]&quot;.</p> <p>Tools → Convert ID3v2.3 to ID3v2.4</p>
<p>If there are any ID3v2.3 tags in the selected files, they will be converted to ID3v2.4 tags. Frames which are not supported by TagLib will be discarded. Only files without unsaved changes will be converted.</p>
<p>Tools → Convert ID3v2.4 to ID3v2.3</p>
<p>If there are any ID3v2.4 tags in the selected files, they will be converted to ID3v2.3 tags. Only files without unsaved changes will be converted.</p>
<p>Tools → Play</p>
<p>This opens a simple toolbar to play audio files. It contains buttons for the basic operations (Play/Pause, Stop playback, Previous Track, Next Track, Close), sliders for position and volume and a display of the current position. If multiple files are selected, the selected tracks are played, else all files will be played.</p><p>The time displayed can be toggled between elapsed and remaining time by clicking on the display.</p> <h3>The Settings Menu</h3>
<p>Settings → Show Toolbar</p>
<p>Toggles displaying of the toolbar.</p>
<p>Settings → Show Statusbar</p>
<p>Toggles displaying of the statusbar, which displays longer actions such as opening or saving a folder.</p>
<p>Settings → Show Picture</p>
<p>Toggles displaying of the album cover art preview picture.</p>
<p>Settings → Auto Hide Tags</p>
<p>Empty tags are automatically hidden if this option is active. The File, Tag 1 and Tag 2 sections can be manually collapsed and expanded by clicking on the corresponding -/+ buttons.</p>
<p>Settings → Configure Shortcut keys...</p>
<p>Opens a dialog to assign keyboard shortcuts for most of the program functions. There are even functions without corresponding menu or button available, e.g. next file, previous file, select all.</p> <p>Settings → Configure Kid3...</p>
<p>Opens the configuration dialog, which consists of pages for tags, files, user actions, and network settings.</p><p>Tag specific options can be found on the Tags page, which is itself separated into four tabs for Tag 1, Tag 2, Tag 3, and All Tags.</p>
<p>If Mark truncated fields is checked, truncated ID3v1.1 fields will be marked red. The text fields of ID3v1.1 tags can only have 30 characters, the comment only 28 characters. Also the genre and track numbers are restricted, so that fields can be truncated when imported or transferred from ID3v2. Truncated fields and the file will be marked red, and the mark will be removed after the field has been edited.</p>
<p>With Text encoding for ID3v1 it is possible to set the character set used in ID3v1 tags. This encoding is supposed to be ISO-8859-1, so it is recommended to keep this default value. However, there are tags around with different encoding, so it can be set here and the ID3v1 tags can then be copied to ID3v2 which supports Unicode.</p>
<p>The check box Use track/total number of tracks format controls whether the track number field of ID3v2 tags contains simply the track number or additionally the total number of tracks in the folder.</p>
<p>When Genre as text instead of numeric string is checked, all ID3v2 genres will be stored as a text string even if there is a corresponding code for ID3v1 genres. If this option is not set, genres for which an ID3v1 code exists are stored as the number of the genre code (in parentheses for ID3v2.3). Thus the genre Metal is stored as &quot;Metal&quot; or &quot;(9)&quot; depending on this option. Genres which are not in the list of ID3v1 genres are always stored as a text string. The purpose of this option is improved compatibility with devices which do not correctly interpret genre codes.</p>
<p>When WAV files with lowercase id3 chunk is checked, the RIFF chunk used to store ID3v2 tags in WAV files will be named &quot;id3 &quot; instead of &quot;ID3 &quot;. By default, Kid3 and other applications using TagLib accept both the lowercase and the uppercase variant when reading WAV files, but they use &quot;ID3 &quot; when writing ID3v2 tags to WAV files. As there exist other applications which only accept &quot;id3 &quot; (e.g. JRiver Media Center and foobar2000), this option can be used to create tags which can be read by such applications.</p>
<p>When Mark standard violations is checked, ID3v2 fields which violate the standard will be marked red. Details about the violation are shown in a tooltip:</p>

<p>•Must be unique</p>

<p>•New line is forbidden</p>

<p>•Carriage return is forbidden</p>

<p>•Owner must be non-empty</p>

<p>•Must be numeric</p>

<p>•Must be numeric or number/total</p>

<p>•Format is DDMM</p>

<p>•Format is HHMM</p>

<p>•Format is YYYY</p>

<p>•Must begin with a year and a space character</p>

<p>•Must be ISO 8601 date/time</p>

<p>•Must be musical key, 3 characters, A-G, b, #, m, o</p>

<p>•Must have ISO 639-2 language code, 3 lowercase characters</p>

<p>•Must be ISRC code, 12 characters</p>

<p>•Must be list of strings separated by '|'</p>

<p>•Has excess white space</p>
<p>The ID3 standard documents are available online:</p>

<p>•<b>ID3 tag version 2.3.0</b>[11]</p>

<p>•<b>ID3 tag version 2.4.0 - Main Structure</b>[12]</p>

<p>•<b>ID3 tag version 2.4.0 - Native Frames</b>[5]</p>
<p>Text encoding defines the default encoding used for ID3v2 frames and can be set to ISO-8859-1, UTF16, or UTF8. UTF8 is not valid for ID3v2.3.0 frames; if it is set, UTF16 will be used instead. For ID3v2.4.0 frames, all three encodings are possible.</p>
<p>Version used for new tags determines whether new ID3v2 tags are created as version 2.3.0 or 2.4.0.</p>
<p>Track number digits is the number of digits in Track Number fields. Leading zeros are used to pad. For instance, with a value of 2 the track number 5 is set as &quot;05&quot;.</p>
<p>The combo box Comment field name is only relevant for Ogg/Vorbis and FLAC files and sets the name of the field used for comments. Different applications seem to use different names, &quot;COMMENT&quot; for instance is used by XMMS, whereas Amarok uses &quot;DESCRIPTION&quot;.</p>
<p>The format of pictures in Ogg/Vorbis files is determined by Picture field name, which can be &quot;METADATA_BLOCK_PICTURE&quot; or &quot;COVERART&quot;. The first is the official standard and uses the same format as pictures in FLAC tags. &quot;COVERART&quot; is an earlier unofficial way to include pictures in Vorbis comments. It can be used for compatibility with legacy players.</p>
<p>The mode used when saving Matroska files can be selected with Write mode. It controls the trade-off between file size and write speed when saving tags, attachments and chapters to the file. For very large files and/or slow (network) filesystems, using Avoid insert will reduce write time significantly. There are three possible modes:</p>

<p>•Compact: Write tags, attachments and chapters as compact as possible. This is the default mode.</p>

<p>•Do not shrink: Do not shrink blocks when writing, add padding when content gets smaller. Allow inserts when content gets larger.</p>

<p>•Avoid insert: Like Do not shrink but also avoid inserts for blocks which are not at the end of the file: Replace a growing non-last block with padding of the old size and append a new block at the end of the file.</p>
<p>If the Mark if larger than (bytes) check box is activated, files containing embedded album cover art exceeding the given size in bytes are marked red. This can be used to find files containing oversized pictures which are not accepted by some applications and players. The default value is 131072 bytes (128 KB).</p>
<p>Custom Genres can be used to define genres which are not available in the standard genre list, e.g. &quot;Gothic Metal&quot;. Such custom genres will appear in the Genre combo box of Tag 2. For ID3v1.1 tags, only the predefined genres can be used.</p>
<p>The list of custom genres can also be used to reduce the number of genres available in the Genre combo box to those typically used. If your collection mostly contains music in the genres Metal, Gothic Metal, Ancient and Hard Rock, you can enter those genres and mark Show only custom genres. The Tag 2 Genre combo box will then only contain those four genres and you will not have to search through the complete genres list for them. In this example, only Metal and Hard Rock will be listed in the tag 1 genres list, because those two custom genres entries are standard genres. If Show only custom genres is not active, the custom genres can be found at the end of the genres list.</p>
<p>In Custom Frames, up to eight custom frame names can be defined, which can then be used like the unified frames, for example as quick access frames.</p>
<p>Quick Access Frames defines which frame types are always shown in the Tag 2 section. Such frames can then be added without first using the Add button. The order of these quick access frames can be changed by dragging and dropping items.</p>
<p>The combo box Track number field name is only relevant for RIFF INFO and sets the name of the field used for track numbers. Track numbers are not specified in the original RIFF standard, there are applications which use &quot;ITRK&quot;, others use &quot;IPRT&quot;.</p>
<p>Tag Format contains options for the format of the tags. When Automatically apply format is checked, the format configuration is automatically used while editing text in the line edits. Validation enables validators in the controls with track/total and date/time values. The Case conversion can be set to No changes, All lowercase, All uppercase, First letter uppercase or All first letters uppercase. To use locale-aware conversion between lowercase and uppercase characters, a locale can be selected in the combobox below. The string replacement list can be set to arbitrary string mappings. To add a new mapping, select the From cell of a row and insert the text to replace, then go to the To column and enter the replacement text. When the text to replace starts and ends with a slash (&quot;/&quot;), a regular expression is used. For regular expressions containing capturing groups, occurrences of \1, \2, ... in To are replaced with the string captured by the corresponding capturing group. To remove a mapping set the From cell to an empty value (e.g. by first typing space and then backspace). Inserting and deleting rows is also possible using a context menu which appears when the right mouse button is clicked. Replacement is only active, if the String replacement check box is checked.</p>
<p>The table in Rating contains the mapping of star ratings to the effective values stored in the tag. The frames with rating information are listed in the Rating row of the frame list. For these frames, the rating can be set by giving a number of stars out of five stars. Different tag formats and different applications use different values to map the star rating to the value stored in the tag. In order to display the correct number of stars, Kid3 will look up a map in this table. The key to look up the mapping is the frame name, for example &quot;RATING&quot; as used for Vorbis comments or &quot;IRTD&quot; for RIFF INFO. For ID3v2 tags, a combined key is used consisting of the frame ID &quot;POPM&quot; of the Popularimeter frame and its &quot;Email&quot; field, separated by a dot. Therefore, different keys for ID3v2 exist, e.g. &quot;POPM.Windows Media Player 9 Series&quot; for the mapping used by Windows Media Player and Explorer, and simply &quot;POPM&quot; for POPM frames with an empty &quot;Email&quot; field. As multiple entries for &quot;POPM&quot; can exist, their order is important. When Kid3 adds a new Popularimeter frame, it will use the first &quot;POPM&quot; entry to determine the value to be written into the &quot;Email&quot; field. This value will then specify the mapping to be used for star ratings. The first entry is also used if no key was found, it is therefore the default entry.</p>
<p>Besides the Name column containing the keys, the table has columns 1 to 5 for the values to be stored when the corresponding number of stars is given. The other way round, the values determine the number of stars which are displayed for the value stored in the frame. For instance, the row in the table below contains the values 1, 64, 128, 196, 255. The thresholds for the number of stars to be displayed lay between these values and are compatible with what the Windows® Explorer uses.</p>
<p><b>Table 1. Entry in Rating Table</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>1</b></td> <td><b>2</b></td> <td><b>3</b></td> <td><b>4</b></td> <td><b>5</b></td> </tr> <tr> <td>POPM</td> <td>1</td> <td>64</td> <td>128</td> <td>196</td> <td>255</td> </tr> <tr> <td>Range</td> <td>1-31</td> <td>32-95</td> <td>96-159</td> <td>160-223</td> <td>224-255</td> </tr>
</table>
<p>On the page <br/> Files the check box Load last-opened files can be marked so that Kid3 will open and select the last selected file when it is started the next time. Preserve file timestamp can be checked to preserve the file modification time stamp. Filename for cover sets the name which is suggested when an embedded image is exported to a file. With Text encoding (Export, Playlist) the encoding used when writing files can be set. The default System can be changed for example if playlists have to be used on a different device.</p>
<p>If Mark changes is active, changed fields are marked with a light gray label background.</p>
<p>The section File List determines which files are displayed in the file list. A Filter can be used to restrict the items in this list to files with supported extensions. To explicitly specify which folders to display in the file list or exclude certain folders, the options Include folders and Exclude folders can be used. They can contain wildcard expressions, for instance */Music/* to include only the Music folder, or */iTunes/* to exclude the iTunes folder from the file list. If multiple such expressions have to be used, they can be separated by spaces or semicolons.</p>
<p>The buttons Filename from tag and Tag from filename in section Format open dialogs to edit the formats which are available in the Format combo boxes (with arrows up and down), which can be found in the File section of the main window.</p>
<p>The Playlist button can be used to edit the file name formats available in the Create Playlist dialog.</p>
<p>Filename Format contains options for the format of the filenames. The same options as in Tag Format are available.</p>
<p>Additionally, the Maximum length allowed for file names can be set. Most modern file systems have a limit of 255 characters, but if you want to burn the files to CD, you should set the limit to 64. If Use for playlist and folder names is checked, the file name format is also used when creating playlists and renaming folders.</p>
<p>The User Actions page contains a table with the commands which are available in the context menu of the file list. For critical operations such as deleting files, it is advisable to mark Confirm to pop up a confirmation dialog before executing the command. Output can be marked to see the output written by console commands (standard output and standard error). Name is the name displayed in the context menu. Command is the command line to be executed. Arguments can be passed using the following codes:</p>

<p>•%F %{files} File paths (a list if multiple files selected)</p>

<p>•%f %{file} File path to single file</p>

<p>•%uF %{urls} URLs (a list if multiple files selected)</p>

<p>•%uf %{url} URL to single file</p>

<p>•%d %{directory} Folder</p>

<p>•%s %{title} Title (Song)</p>

<p>•%a %{artist} Artist</p>

<p>•%l %{album} Album</p>

<p>•%c %{comment} Comment</p>

<p>•%y %{year} Year</p>

<p>•%t %{track} Track (e.g. 01)</p>

<p>•%t %{track.n} Track with field width n (e.g. 001 for %{track.3})</p>

<p>•%T %{tracknumber} Track (without leading zeros, e.g. 1)</p>

<p>•%g %{genre} Genre</p>

<p>•%b %{browser} Command to start the web browser</p>

<p>•%q %{qmlpath} Base folder of provided QML files</p>
<p>The special code <b>@separator</b> can be set as a command to insert a separator into the user actions context menu. Menu items can be put into a submenu by enclosing them with <b>@beginmenu</b> and <b>@endmenu</b> commands. The name of the submenu is determined by the Name column of the <b>@beginmenu</b> command.</p>
<p>To execute QML scripts, <b>@qml</b> is used as a command name. The path to the QML script is passed as a parameter. The provided scripts can be found in the folder %{qmlpath}/script/ (on Linux® typically /usr/share/kid3/qml/script/, on Windows qml/script/ inside the installation folder, and on macOS® in the app folder kid3.app/Contents/Resources/qml/script/). Custom scripts can be stored in any folder. If the QML code uses GUI components, <b>@qmlview</b> shall be used instead of <b>@qml</b>. Additional parameters are passed to the QML script where they will be available via the <b>getArguments()</b> function. An overview of some functions and properties which are available in QML can be found in the appendix QML Interface.</p>
<p>The command which will be inserted with %{browser} can be defined in the Web browser line edit above. Commands starting with %{browser} can be used to fetch information about the audio files from the web, for instance</p>
 <pre><b>%{browser} http://lyricwiki.org/%u{artist}:%u{title}</b></pre> <p>will query the lyrics for the current song in <b>LyricWiki</b>[13]. The &quot;u&quot; in %u{artist} and %u{title} is used to URL-encode the artist %{artist} and song %{title} information. It is easy to define your own queries in the same way, e.g. an image search with <b>Google</b>[14]:</p>
 <pre><b>%{browser} http://images.google.com/images?q=%u{artist}%20%u{album}</b></pre> <p>To add album cover art to tag 2, you can search for images with Google or Amazon using the commands described above. The picture can be added to the tag with drag and drop. You can also add an image with Add, then select the Picture frame and import an image file or paste from the clipboard. Picture frames are supported for ID3v2, MP4, FLAC, Ogg and ASF tags.</p>
<p>To add and delete entries in the table, a context menu can be used.</p>
<p>The Network page contains only a field to insert the proxy address and optionally the port, separated by a colon. The proxy will be used when importing from an Internet server when the check box is checked.</p>
<p>In the Plugins page, available plugins can be enabled or disabled. The plugins are separated into two sections. The Metadata Plugins &amp; Priority list contains plugins which support audio file formats. The order of the plugins is important because they are tried from top to bottom. Some formats are supported by multiple plugins, so files will be opened with the first plugin supporting them. The TaglibMetadata supports most formats, if it is at the top of the list, it will open most of the files. If you want to use a different plugin for a file format, make sure that it is listed before the TaglibMetadata plugin. Details about the metadata plugin and why you may want to use them instead of TagLib are listed below.</p>

<p>•Id3libMetadata: Uses <b>id3lib</b>[15] for ID3v1.1 and ID3v2.3 tags in MP3, MP2, AAC files. Supports a few more frame types than TagLib.</p>

<p>•OggFlacMetadata: Uses <b>libogg</b>[16], <b>libvorbis, libvorbisfile</b>[17] for Ogg files, and additionally <b>libFLAC++ and libFLAC</b>[18] for FLAC files. These are the official libraries for these formats.</p>

<p>•TaglibMetadata: Uses <b>TagLib</b>[19] which supports a lot of audio file formats. It can be used for all audio files supported by Kid3.</p>

<p>•Mp4v2Metadata: <b>mp4v2</b>[20] was originally used by Kid3 to support M4A files. Can be used in case of problems with the M4A support of TagLib.</p>
<p>The Available Plugins section lists the remaining plugins. Their order is not important, but they can be enabled or disabled using the check boxes.</p>

<p>•AmazonImport: Used for the Import from Amazon... function.</p>

<p>•DiscogsImport: Used for the Import from Discogs... function.</p>

<p>•FreedbImport: Used for the Import from gnudb.org... function.</p>

<p>•MusicBrainzImport: Used for the Import from MusicBrainz Release... function.</p>

<p>•AcoustidImport: Used for the Import from MusicBrainz Fingerprint... function, which depends on the <b>Chromaprint</b>[21] and <b>libav</b>[22] libraries.</p>
<p>Plugins which are disabled will not be loaded. This can be used to optimize resource usage and startup time. The settings on this page take only effect after a restart of Kid3.</p> <h3>The Help Menu</h3>
<p>Help → Kid3 Handbook</p>
<p>Opens this handbook.</p>
<p>Help → About Kid3</p>
<p>Displays a short information about Kid3.</p> <h2>KID3-CLI</h2> <h3>Commands</h3>
<p><b>kid3-cli</b> offers a command-line-interface for Kid3. If a folder path is used, the folder is opened. If one or more file paths are given, the common folder is opened and the files are selected. Subsequent commands will then work on these files. Commands are specified using <b>-c</b> options. If multiple commands are passed, they are executed in the given order. If files are modified by the commands, they will be saved at the end. If no command options are passed, <b>kid3-cli</b> starts in interactive mode. Commands can be entered and will operate on the current selection. The following sections list all available commands.</p>
<p><b>Help</b> <br/>
</p> <p><b>help</b> [<i>COMMAND-NAME</i>]</p>
<p>Displays help about the parameters of <i>COMMAND-NAME</i> or about all commands if no command name is given.</p> <p><b>Timeout</b> <br/>
</p> <p><b>timeout</b> [default | off | <i>TIME</i>]</p>
<p>Overwrite the default command timeout. The CLI commands abort after a command specific timeout is expired. This timeout is 10 seconds for <b>ls</b> and <b>albumart</b>, 60 seconds for <b>autoimport</b> and <b>filter</b>, and 3 seconds for all other commands. If a huge number of files has to be processed, these timeouts may be too restrictive, thus the timeout for all commands can be set to <i>TIME</i> ms, switched off altogether or be left at the default values.</p> <p><b>Quit application</b> <br/>
</p> <p><b>exit</b> [force]</p>
<p>Exit application. If there are modified unsaved files, the <i>force</i> parameter is required.</p> <p><b>Change folder</b> <br/>
</p> <p><b>cd</b> [<i>FOLDER</i>]</p>
<p>If no <i>FOLDER</i> is given, change to the home folder. If a folder is given, change into the folder. If one or more file paths are given, change to their common folder and select the files.</p> <p><b>Print the filename of the current folder</b> <br/>
</p> <p><b>pwd</b></p>
<p>Print the filename of the current working folder.</p> <p><b>Folder list</b> <br/>
</p> <p><b>ls</b></p>
<p>List the contents of the current folder. This corresponds to the file list in the Kid3 GUI. Five characters before the file names show the state of the file.</p>

<p>•&gt; File is selected.</p>

<p>•* File is modified.</p>

<p>•1 File has a tag 1, otherwise '-' is displayed.</p>

<p>•2 File has a tag 2, otherwise '-' is displayed.</p>

<p>•3 File has a tag 3, otherwise '-' is displayed.</p>
 <pre>kid3-cli&gt; <b>ls</b>
  1-- 01 Intro.mp3
&gt; 12- 02 We Only Got This One.mp3
 *1-- 03 Outro.mp3</pre> <p>In this example, all files have a tag 1, the second file also has a tag 2 and it is selected. The third file is modified.</p> <p><b>Save the changed files</b> <br/>
</p> <p><b>save</b></p> <p><b>Select file</b> <br/>
</p> <p><b>select</b> [all | none | first | previous | next | <i>FILE</i>...]</p>
<p>To select all files, enter <b>select all</b>, to deselect all files, enter <b>select none</b>. To traverse the files in the current folder start with <b>select first</b>, then go forward using <b>select next</b> or backward using <b>select previous</b>. Specific files can be added to the current selection by giving their file names. Wildcards are possible, so <b>select *.mp3</b> will select all MP3 files in the current folder.</p>
 <pre>kid3-cli&gt; <b>select first</b>
kid3-cli&gt; <b>ls</b>
&gt; 1-- 01 Intro.mp3
  12- 02 We Only Got This One.mp3
 *1-- 03 Outro.mp3
kid3-cli&gt; <b>select next</b>
kid3-cli&gt; <b>ls</b>
  1-- 01 Intro.mp3
&gt; 12- 02 We Only Got This One.mp3
 *1-- 03 Outro.mp3
kid3-cli&gt; <b>select *.mp3</b>
kid3-cli&gt; <b>ls</b>
&gt; 1-- 01 Intro.mp3
&gt; 12- 02 We Only Got This One.mp3
&gt;*1-- 03 Outro.mp3</pre> <p><b>Select tag</b> <br/>
</p> <p><b>tag</b> [<i>TAG-NUMBERS</i>]</p>
<p>Many commands have an optional <i>TAG-NUMBERS</i> parameter, which specifies whether the command operates on tag 1, 2, or 3. If this parameter is omitted, the default tag numbers are used, which can be set by this command. At startup, it is set to 12 which means that information is read from tag 2 if available, else from tag 1; modifications are done on tag 2. The <b></b><i>TAG-NUMBERS</i> can be set to <b>1</b>, <b>2</b>, or <b>3</b> to operate only on the corresponding tag. If the parameter is omitted, the current setting is displayed.</p> <p><b>Get tag frame</b> <br/>
</p> <p><b>get</b> [all | <i>FRAME-NAME</i>] [<i>TAG-NUMBERS</i>]</p>
<p>This command can be used to read the value of a specific tag frame or get information about all tag frames (if the argument is omitted or <b>all</b> is used). Modified frames are marked with a '*'.</p>
 <pre>kid3-cli&gt; <b>get</b>
File: MPEG 1 Layer 3 192 kbps 44100 Hz Joint Stereo
  Name: 01 Intro.mp3
Tag 1: ID3v1.1
  Title         Intro
  Artist        One Hit Wonder
  Album         Let's Tag
  Date          2013
  Track Number  1
  Genre         Pop
kid3-cli&gt; <b>get title</b>
Intro</pre> <p>To save the contents of a picture frame to a file, use</p>
 <pre><b>get picture:'/path/to/folder.jpg'</b></pre> <p>To save synchronized lyrics to an LRC file, use</p>
 <pre><b>get SYLT:'/path/to/lyrics.lrc'</b></pre> <p>It is possible to get only a specific field from a frame, for example <b>get POPM.Email</b> for the Email field of a Popularimeter frame. If a file has multiple frames of the same kind, the different frames can be indexed with brackets, for example the first performer from a Vorbis comment can be retrieved using <b>get performer[0]</b>, the second using <b>get performer[1]</b>.</p>
<p>The pseudo field name &quot;selected&quot; can be used to check if a frame is selected, for example <b>get artist.selected</b> will return 1 if the artist frame is selected, else 0.</p>
<p>The pseudo frame name &quot;ratingstars&quot; can be used to get the value of the &quot;rating&quot; frame as the format specific value corresponding to the number of stars (0 to 5). When using &quot;rating&quot;, the internal value is returned.</p> <p><b>Set tag frame</b> <br/>
</p> <p><b>set</b> {<i>FRAME-NAME</i>} {<i>FRAME-VALUE</i>} [<i>TAG-NUMBERS</i>]</p>
<p>This command sets the value of a specific tag frame. If <i>FRAME-VALUE</i> is empty, the frame is deleted.</p>
 <pre>kid3-cli&gt; <b>set remixer 'O.H. Wonder'</b></pre> <p>To set the contents of a picture frame from a file, use</p>
 <pre><b>set picture:'/path/to/folder.jpg' 'Picture Description'</b></pre> <p>To set synchronized lyrics from an LRC file, use</p>
 <pre><b>set SYLT:'/path/to/lyrics.lrc' 'Lyrics Description'</b></pre> <p>To set a specific field of a frame, the field name can be given after a dot, e.g. to set the Counter field of a Popularimeter frame, use</p>
 <pre><b>set POPM.Counter 5</b></pre> <p>An application for field specifications is the case where you want a custom TXXX frame with &quot;rating&quot; description instead of a standard Popularimeter frame (this seems to be used by some plugins). You can create such a TXXX rating frame with <b>kid3-cli</b>, however, you have to first create a TXXX frame with description &quot;rating&quot; and then set the value of this frame to the rating value.</p>
 <pre>kid3-cli&gt; <b>set rating &quot;&quot;</b>
kid3-cli&gt; <b>set TXXX.Description rating</b>
kid3-cli&gt; <b>set rating 5</b></pre> <p>The first command will delete an existing POPM frame, because if such a frame exists, <b>set rating 5</b> would set the POPM frame and not the TXXX frame. Another possibility would be to use <b>set TXXX.Text 5</b>, but this would only work if there is no other TXXX frame present.</p>
<p>To set multiple frames of the same kind, an index can be given in brackets, e.g. to set multiple performers in a Vorbis comment, use</p>
 <pre>kid3-cli&gt; <b>set performer[0] 'Liza don Getti (soprano)'</b>
kid3-cli&gt; <b>set performer[1] 'Joe Barr (piano)'</b></pre> <p>To select certain frames before a copy, paste or remove action, the pseudo field name &quot;selected&quot; can be used. Normally, all frames are selected, to deselect all, use <b>set '*.selected' 0</b>, then for example <b>set artist.selected 1</b> to select the artist frame.</p>
<p>The pseudo frame name &quot;ratingstars&quot; can be used to set the value of the &quot;rating&quot; frame to the format specific value corresponding to the number of stars (0 to 5). The frame name &quot;rating&quot; can be used to set the internal value.</p>
<p>Setting &quot;ratingstars&quot; on multiple files having different tag formats will not work because the frame with the value mapped from the star count is created for the first file and then used for all files. So instead of <b>kid3-cli -c &quot;set ratingstars 2&quot; *</b> you should rather use <b>for f in *; do kid3-cli -c &quot;set ratingstars 2&quot; &quot;$f&quot;; done</b>.</p> <p><b>Revert</b> <br/>
</p> <p><b>revert</b></p>
<p>Revert all modifications in the selected files (or all files if no files are selected).</p> <p><b>Import from file</b> <br/>
</p> <p><b>import</b> {<i>FILE</i>} {<i>FORMAT-NAME</i>} [<i>TAG-NUMBERS</i>]</p>
<p>Tags are imported from the file <i>FILE</i> in the format with the name <i>FORMAT-NAME</i> (e.g. <b>&quot;CSV unquoted&quot;</b>, see Import).</p>
<p>If <b>tags</b> is given for <i>FILE</i>, tags are imported from other tags. Instead of <i>FORMAT-NAME</i> parameters <i>SOURCE</i> and <i>EXTRACTION</i> are required, see Import from Tags. To apply the import from tags on the selected files, use <b>tagsel</b> instead of <b>tags</b>. This function also supports output of the extracted value by using an <i>EXTRACTION</i> with the value <b>%{__return}(.+)</b>.</p> <p><b>Automatic import</b> <br/>
</p> <p><b>autoimport</b> [<i>PROFILE-NAME</i>] [<i>TAG-NUMBERS</i>]</p>
<p>Batch import using profile <i>PROFILE-NAME</i> (see Automatic Import, <b>&quot;All&quot;</b> is used if omitted).</p> <p><b>Download album cover artwork</b> <br/>
</p> <p><b>albumart</b> {<i>URL</i>} [all]</p>
<p>Set the album artwork by downloading a picture from <i>URL</i>. The rules defined in the Browse Cover Art dialog are used to transform general URLs (e.g. from Amazon) to a picture URL. To set the album cover from a local picture file, use the set command.</p>
 <pre>kid3-cli&gt; <b>albumart</b>
<b>http://www.amazon.com/Versus-World-Amon-Amarth/dp/B000078DOC</b></pre> <p><b>Export to file</b> <br/>
</p> <p><b>export</b> {<i>FILE</i>} {<i>FORMAT-NAME</i>} [<i>TAG-NUMBERS</i>]</p>
<p>Tags are exported to file <i>FILE</i> in the format with the name <i>FORMAT-NAME</i> (e.g. <b>&quot;CSV unquoted&quot;</b>, see Export).</p> <p><b>Create playlist</b> <br/>
</p> <p><b>playlist</b></p>
<p>Create playlist in the format set in the configuration, see Create Playlist.</p> <p><b>Apply filename format</b> <br/>
</p> <p><b>filenameformat</b></p>
<p>Apply file name format set in the configuration, see Apply Filename Format.</p> <p><b>Apply tag format</b> <br/>
</p> <p><b>tagformat</b></p>
<p>Apply tag name format set in the configuration, see Apply Tag Format.</p> <p><b>Apply text encoding</b> <br/>
</p> <p><b>textencoding</b></p>
<p>Apply text encoding set in the configuration, see Apply Text Encoding.</p> <p><b>Rename folder</b> <br/>
</p> <p><b>renamedir</b> [<i>FORMAT</i>] [create | rename | dryrun] [<i>TAG-NUMBERS</i>]</p>
<p>Rename or create folders from the values in the tags according to a given <i>FORMAT</i> (e.g. <b>%{artist} - %{album}</b>, see Rename Folder), if no format is given, the format defined in the Rename folder dialog is used. The default mode is <b>rename</b>; to create folders, <b>create</b> must be given explicitly. The rename actions will be performed immediately, to just see what would be done, use the <b>dryrun</b> option.</p> <p><b>Number tracks</b> <br/>
</p> <p><b>numbertracks</b> [<i>TRACK-NUMBER</i>] [<i>TAG-NUMBERS</i>]</p>
<p>Number the selected tracks starting with <i>TRACK-NUMBER</i> (1 if omitted).</p> <p><b>Filter</b> <br/>
</p> <p><b>filter</b> [<i>FILTER-NAME</i> | <i>FILTER-FORMAT</i>]</p>
<p>Filter the files so that only the files matching the <i>FILTER-FORMAT</i> are visible. The name of a predefined filter expression (e.g. <b>&quot;Filename Tag Mismatch&quot;</b>) can be used instead of a filter expression, see Filter.</p>
 <pre>kid3-cli&gt; <b>filter '%{title} contains &quot;tro&quot;'</b>
Started
  /home/urs/One Hit Wonder - Let's Tag
+ 01 Intro.mp3
- 02 We Only Got This One.mp3
+ 03 Outro.mp3
Finished
kid3-cli&gt; <b>ls</b>
  1-- 01 Intro.mp3
  1-- 03 Outro.mp3
kid3-cli&gt; <b>filter All</b>
Started
  /home/urs/One Hit Wonder - Let's Tag
+ 01 Intro.mp3
+ 02 We Only Got This One.mp3
+ 03 Outro.mp3
Finished
kid3-cli&gt; <b>ls</b>
  1-- 01 Intro.mp3
  12- 02 We Only Got This One.mp3
  1-- 03 Outro.mp3</pre> <p><b>Convert ID3v2.3 to ID3v2.4</b> <br/>
</p> <p><b>to24</b></p> <p><b>Convert ID3v2.4 to ID3v2.3</b> <br/>
</p> <p><b>to23</b></p> <p><b>Filename from tag</b> <br/>
</p> <p><b>fromtag</b> [<i>FORMAT</i>] [<i>TAG-NUMBERS</i>]</p>
<p>Set the file names of the selected files from values in the tags, for example <b>fromtag '%{track} - %{title}' 1</b>. If no format is specified, the format set in the GUI is used.</p> <p><b>Tag from filename</b> <br/>
</p> <p><b>totag</b> [<i>FORMAT</i>] [<i>TAG-NUMBERS</i>]</p>
<p>Set the tag frames from the file names, for example <b>totag '%{albumartist} - %{album}/%{track} %{title}' 2</b>. If no format is specified, the format set in the GUI is used. If the format of the filename does not match this pattern, a few other commonly used formats are tried.</p> <p><b>Tag to other tag</b> <br/>
</p> <p><b>syncto</b> {<i>TAG-NUMBER</i>}</p>
<p>Copy the tag frames from one tag to the other tag, e.g. to set the ID3v2 tag from the ID3v1 tag, use <b>syncto 2</b>.</p> <p><b>Copy</b> <br/>
</p> <p><b>copy</b> [<i>TAG-NUMBER</i>]</p>
<p>Copy the tag frames of the selected file to the internal copy buffer. They can then be set on another file using the <b>paste</b> command.</p>
<p>To copy only a subset of the frames, use the &quot;selected&quot; pseudo field with the <b>set</b> command. For example, to copy only the disc number and copyright frames, use</p>
 <pre><b>set '*.selected' 0</b>
<b>set discnumber.selected 1</b>
<b>set copyright.selected 1</b>
<b>copy</b></pre>  <p><b>Paste</b> <br/>
</p> <p><b>paste</b> [<i>TAG-NUMBER</i>]</p>
<p>Set tag frames from the contents of the <b>copy</b> buffer in the selected files.</p> <p><b>Remove</b> <br/>
</p> <p><b>remove</b> [<i>TAG-NUMBER</i>]</p>
<p>Remove a tag.</p>
<p>It is possible to remove only a subset of the frames by selecting them as described in the <b>copy</b> command.</p> <p><b>Configure Kid3</b> <br/>
</p> <p><b>config</b> [<i>OPTION</i>] [<i>VALUE</i>]</p>
<p>Query or set a configuration option.</p>
<p>The <i>OPTION</i> consists of a group name and a property name separated by a dot. When no <i>OPTION</i> is given, all available groups are displayed. If only a group name is given, all available properties of the group are displayed. For a given group and property, the currently configured value is displayed. To change the setting, the new value can be passed as a second argument.</p>
<p>If the value of a setting is a list, all list elements have to be given as arguments. This means that to append an element to an existing list of elements, all existing elements have to be passed followed by the new element. In such a situation, it is easier to use the JSON mode, where the current list can be copied with the new element appended.</p> <p><b>Execute program or QML script</b> <br/>
</p> <p><b>execute</b> [@qml] {<i>FILE</i>} [<i>ARGS</i>]</p>
<p>Execute a QML script or an executable.</p>
<p>Without <b>@qml</b> a program is executed with arguments. When <b>@qml</b> is given as the first argument, the following arguments are the QML script and its arguments. For example, the tags of a folder can be exported to the file export.csv with the following command.</p>
 <pre><b>kid3-cli -c &quot;execute @qml</b>
<b>/usr/share/kid3/qml/script/ExportCsv.qml export.csv&quot;</b>
<b>/path/to/folder/</b></pre> <p>Here <b>export.csv</b> is the argument for the ExportCsv.qml script, whereas <b>/path/to/folder/</b> is the <b></b><i>FILE</i> argument for <b>kid3-cli</b>.</p> <h3>Examples</h3>
<p>Set title containing an apostrophe. Commands passed to <b>kid3-cli</b> with <i>-c</i> have to be in quotes if they do not only consist of a single word. If such a command itself has an argument containing spaces, that argument has to be quoted too. In UNIX® shells single or double quotes can be used, but on the Windows Command Prompt, it is important that the outer quoting is done using double quotes and inside these quotes, single quotes are used. If the text inside the single quotes contains a single quote, it has to be escaped using a backslash character, as shown in the following example:</p>
 <pre><b>kid3-cli -c &quot;set title 'I\'ll be there for you'&quot; /path/to/folder</b></pre> <p>Set album cover in all files of a folder using the batch import function:</p>
 <pre><b>kid3-cli -c &quot;autoimport 'Cover Art'&quot; /path/to/folder</b></pre> <p>Remove comment frames and apply the tag format in both tags of all MP3 files of a folder:</p>
 <pre><b>kid3-cli -c &quot;set comment '' 1&quot; -c &quot;set comment '' 2&quot; \</b>
<b>-c &quot;tagformat 1&quot; -c &quot;tagformat 2&quot; /path/to/folder/*.mp3</b></pre> <p>Automatically import tag 2, synchronize to tag 1, set file names from tag 2 and finally create a playlist:</p>
 <pre><b>kid3-cli -c autoimport -c &quot;syncto 1&quot; -c fromtag -c playlist \</b>
<b>  /path/to/folder/*.mp3</b></pre> <p>For all files with an ID3v2.4.0 tag, convert to ID3v2.3.0 and remove the arranger frame:</p>
 <pre><b>kid3-cli -c &quot;filter 'ID3v2.4.0 Tag'&quot; -c &quot;select all&quot; -c to23 \</b>
<b>  -c &quot;set arranger ''&quot; /path/to/folder</b></pre> <p>This Python script uses <b>kid3-cli</b> to generate iTunes Sound Check iTunNORM frames from replay gain information.</p>
 <pre>#!/usr/bin/env python3
# Generate iTunes Sound Check from ReplayGain.
import os, sys, subprocess
def rg2sc(dirpath):
  for root, dirs, files in os.walk(dirpath):
    for name in files:
      if name.endswith(('.mp3', '.m4a', '.aiff', '.aif')):
        fn = os.path.join(root, name)
        rg = subprocess.check_output([
          'kid3-cli', '-c', 'get &quot;replaygain_track_gain&quot;',
           fn]).strip()
        if rg.endswith(b' dB'):
          rg = rg[:-3]
        try:
          rg = float(rg)
        except ValueError:
          print('Value %s of %s in not a float' % (rg, fn))
          continue
        sc = (' ' + ('%08X' % int((10 ** (-rg / 10)) * 1000) )) * 10
        subprocess.call([
          'kid3-cli', '-c', 'set iTunNORM &quot;%s&quot;' % sc, fn])
if __name__ == '__main__':
  rg2sc(sys.argv[1])
</pre> <h3>JSON Format</h3>
<p>In order to make it easier to parse results from <b>kid3-cli</b>, it is possible to get the output in JSON format. When the request is in JSON format, the response will also be JSON. A compact format of the request will also give a compact representation of the response. If the request contains an &quot;id&quot; field, it is assumed to be a JSON-RPC request and the response will contain a &quot;jsonrpc&quot; field and the &quot;id&quot; of the request. The request format uses the same commands as the standard CLI, the &quot;method&quot; field contains the command and the parameters (if any) are given in the &quot;params&quot; list. The response contains a &quot;result&quot; object, which can also be null if the corresponding <b>kid3-cli</b> command does not return a result. In case of an error, an &quot;error&quot; object is returned with &quot;code&quot; and &quot;message&quot; fields as used in JSON-RPC.</p>
 <pre>kid3-cli&gt; <b>{&quot;method&quot;:&quot;set&quot;,&quot;params&quot;:[&quot;artist&quot;,&quot;An Artist&quot;]}</b>
{&quot;result&quot;:null}
kid3-cli&gt; <b>{&quot;method&quot;:&quot;get&quot;,&quot;params&quot;:[&quot;artist&quot;,2]}</b>
{&quot;result&quot;:&quot;An Artist&quot;}
kid3-cli&gt; <b>{&quot;method&quot;: &quot;get&quot;, &quot;params&quot;: [&quot;artist&quot;]}</b>
{
    &quot;result&quot;: &quot;An Artist&quot;
}
kid3-cli&gt; <b>{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;id&quot;:&quot;123&quot;,&quot;method&quot;:&quot;get&quot;,&quot;params&quot;:[&quot;artist&quot;]}</b>
{&quot;id&quot;:&quot;123&quot;,&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;result&quot;:&quot;An Artist&quot;}</pre>  <h2>CREDITS AND LICENSE</h2>
<p>Kid3</p>
<p>Program written by Urs Fleisch &lt;ufleisch at users.sourceforge.net&gt;</p>
<p><b>FDL</b>[23]</p>
<p><b>GPL</b>[24]</p> <h2>INSTALLATION</h2> <h3>How to obtain Kid3</h3>
<p>Kid3 can be found at <b>https://kid3.kde.org</b>.</p> <h3>Requirements</h3>
<p>Kid3 needs <b>Qt(TM)</b>[25]. <b>KDE</b>[26] is recommended but not necessary, as Kid3 can also be compiled as a Qt(TM) application. Kid3 can be compiled for systems where these libraries are available, e.g. for GNU/Linux®, Windows® and macOS®. To tag Ogg/Vorbis files, <b>libogg</b>[16], <b>libvorbis and libvorbisfile</b>[17] are required, for FLAC files <b>libFLAC++ and libFLAC</b>[18]. <b>id3lib</b>[15] is used for MP3 files. These four formats are also supported by <b>TagLib</b>[19], which can also handle Opus, MPC, APE, MP2, Speex, TrueAudio, WavPack, WMA, WAV, AIFF files and tracker modules. To import from acoustic fingerprints, <b>Chromaprint</b>[21] and <b>libav</b>[22] are used.</p>
<p>Kid3 is available for most Linux® distributions, Windows® and macOS®. Links can be found on <b>https://kid3.kde.org</b>.</p> <h3>Compilation and Installation</h3>
<p>You can compile Kid3 with or without KDE. Without KDE, Kid3 is a simple Qt(TM) application and lacks some configuration and session features.</p>
<p>For a KDE version, go into the top folder and type</p>
 <pre>% <b>cmake .</b>
% <b>make</b>
% <b>make install</b></pre> <p>To compile for different versions of Qt(TM) or KDE, set the corresponding <b>cmake</b> options.</p>
<p>If not all libraries are present, Kid3 is built with reduced functionality. So you should take care to have all desired development packages installed. On the other side, <b>cmake</b>-options control which libraries are compiled in. The default is <b>-DWITH_TAGLIB:BOOL=ON -DWITH_MP4V2:BOOL=OFF -DWITH_ID3LIB:BOOL=ON -DWITH_CHROMAPRINT:BOOL=ON -DWITH_VORBIS:BOOL=ON -DWITH_FLAC:BOOL=ON </b>. These options can be disabled using <b>OFF</b>.</p>
<p>To build Kid3 as a Qt(TM) application without KDE, use the <b>cmake</b> option <b>-DWITH_APPS=Qt</b>. To build both a KDE and a Qt(TM) application, set <b>-DWITH_APPS=&quot;Qt;KDE&quot;</b>.</p>
<p>To use a specific Qt(TM) installation, set <b>-DQT_QMAKE_EXECUTABLE=/path/to/qmake</b>.</p>
<p>Generation of RPM-Packages is supported by the file kid3.spec, for Debian® Packages, run <b>build.sh deb</b>.</p>
<p>The Qt(TM) application can also be compiled for Windows® and macOS®. The script build.sh can be used to download and build all required libraries and create a Kid3 package.</p> <h3>Configuration</h3>
<p>With KDE, the settings are stored in .config/kid3rc, the application state in .local/share/kid3/kid3staterc. As a Qt(TM) application, this file is in .config/Kid3/Kid3.conf. On Windows®, the configuration is stored in the registry. on macOS® in a plist file.</p>
<p>The environment variable <i>KID3_CONFIG_FILE</i> can be used to set the path of the configuration file.</p> <h2>D-BUS INTERFACE</h2> <h3>D-Bus Examples</h3>
<p>On Linux® a D-Bus-interface can be used to control Kid3 by scripts. Scripts can be written in any language with D-Bus-bindings (e.g. in Python) and can be added to the User Actions to extend the functionality of Kid3.</p>
<p>The artist in tag 2 of the current file can be set to the value &quot;One Hit Wonder&quot; with the following code:</p>
<p>Shell</p>  <pre>dbus-send --dest=org.kde.kid3 --print-reply=literal \
/Kid3 org.kde.Kid3.setFrame int32:2 string:'Artist' \
string:'One Hit Wonder'</pre> <p>or easier with Qt(TM)'s <b>qdbus</b> (<b>qdbusviewer</b> can be used to explore the interface in a GUI):</p>
 <pre>qdbus org.kde.kid3 /Kid3 setFrame 2 Artist \
'One Hit Wonder'</pre> <p>Python</p>  <pre>import dbus
kid3 = dbus.SessionBus().get_object(
  'org.kde.kid3', '/Kid3')
kid3.setFrame(2, 'Artist', 'One Hit Wonder')</pre> <p>Perl</p>  <pre>use Net::DBus;
$kid3 = Net::DBus-&gt;session-&gt;get_service(
  &quot;org.kde.kid3&quot;)-&gt;get_object(
  &quot;/Kid3&quot;, &quot;org.kde.Kid3&quot;);
$kid3-&gt;setFrame(2, &quot;Artist&quot;, &quot;One Hit Wonder&quot;);</pre> <h3>D-Bus API</h3>
<p>The D-Bus API is specified in org.kde.Kid3.xml. The Kid3 interface has the following methods:</p>
<p><b>Open file or folder</b> <br/>
</p> <p><b>boolean openDirectory(string </b><i>path</i><b>);</b></p>
<p><i>path</i></p>
<p>path to file or folder</p>
<p>Returns true if OK.</p> <p><b>Unload the tags of all files which are not modified or selected</b> <br/>
</p> <p><b>unloadAllTags(void);</b></p> <p><b>Save all modified files</b> <br/>
</p> <p><b>boolean save(void);</b></p>
<p>Returns true if OK.</p> <p><b>Get a detailed error message provided by some methods</b> <br/>
</p> <p><b>string getErrorMessage(void);</b></p>
<p>Returns detailed error message.</p> <p><b>Revert changes in the selected files</b> <br/>
</p> <p><b>revert(void);</b></p> <p><b>Start an automatic batch import</b> <br/>
</p> <p><b>boolean batchImport(int32 </b><i>tagMask</i><b>, string </b><i>profileName</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag mask (bit 0 for tag 1, bit 1 for tag 2)</p>
<p><i>profileName</i></p>
<p>name of batch import profile to use</p> <p><b>Import tags from a file</b> <br/>
</p> <p><b>boolean importFromFile(int32 </b><i>tagMask</i><b>, string </b><i>path</i><b>, int32 </b><i>fmtIdx</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>path</i></p>
<p>path of file</p>
<p><i>fmtIdx</i></p>
<p>index of format</p>
<p>Returns true if OK.</p> <p><b>Import tags from other tags</b> <br/>
</p> <p><b>importFromTags(int32 </b><i>tagMask</i><b>, string </b><i>source</i><b>, string </b><i>extraction</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>source</i></p>
<p>format to get source text from tags</p>
<p><i>extraction</i></p>
<p>regular expression with frame names and captures to extract from source text</p> <p><b>Import tags from other tags on selected files</b> <br/>
</p> <p><b>array importFromTagsToSelection(int32 </b><i>tagMask</i><b>, string </b><i>source</i><b>, string </b><i>extraction</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>source</i></p>
<p>format to get source text from tags</p>
<p><i>extraction</i></p>
<p>regular expression with frame names and captures to extract from source text</p>
<p><i>returnValues</i></p>
<p>extracted value for &quot;%{__return}(.+)&quot;</p> <p><b>Download album cover art</b> <br/>
</p> <p><b>downloadAlbumArt(string </b><i>url</i><b>, boolean </b><i>allFilesInDir</i><b>);</b></p>
<p><i>url</i></p>
<p>URL of picture file or album art resource</p>
<p><i>allFilesInDir</i></p>
<p>true to add the image to all files in the folder</p> <p><b>Export tags to a file</b> <br/>
</p> <p><b>boolean exportToFile(int32 </b><i>tagMask</i><b>, string </b><i>path</i><b>, int32 </b><i>fmtIdx</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>path</i></p>
<p>path of file</p>
<p><i>fmtIdx</i></p>
<p>index of format</p>
<p>Returns true if OK.</p> <p><b>Create a playlist</b> <br/>
</p> <p><b>boolean createPlaylist(void);</b></p>
<p>Returns true if OK.</p> <p><b>Get items of a playlist</b> <br/>
</p> <p><b>array getPlaylistItems(string </b><i>path</i><b>);</b></p>
<p><i>path</i></p>
<p>path to playlist file</p>
<p>Returns list of absolute paths to playlist items.</p> <p><b>Set items of a playlist</b> <br/>
</p> <p><b>boolean setPlaylistItems(string </b><i>path</i><b>, array </b><i>items</i><b>);</b></p>
<p><i>path</i></p>
<p>path to playlist file</p>
<p><i>items</i></p>
<p>list of absolute paths to playlist items</p>
<p>Returns true if OK, false if not all items were found and added or saving failed.</p> <p><b>Quit the application</b> <br/>
</p> <p><b>quit(void);</b></p> <p><b>Select all files</b> <br/>
</p> <p><b>selectAll(void);</b></p> <p><b>Deselect all files</b> <br/>
</p> <p><b>deselectAll(void);</b></p> <p><b>Set the first file as the current file</b> <br/>
</p> <p><b>boolean firstFile(void);</b></p>
<p>Returns true if there is a first file.</p> <p><b>Set the previous file as the current file</b> <br/>
</p> <p><b>boolean previousFile(void);</b></p>
<p>Returns true if there is a previous file.</p> <p><b>Set the next file as the current file</b> <br/>
</p> <p><b>boolean nextFile(void);</b></p>
<p>Returns true if there is a next file.</p> <p><b>Select the first file</b> <br/>
</p> <p><b>boolean selectFirstFile(void);</b></p>
<p>Returns true if there is a first file.</p> <p><b>Select the previous file</b> <br/>
</p> <p><b>boolean selectPreviousFile(void);</b></p>
<p>Returns true if there is a previous file.</p> <p><b>Select the next file</b> <br/>
</p> <p><b>boolean selectNextFile(void);</b></p>
<p>Returns true if there is a next file.</p> <p><b>Select the current file</b> <br/>
</p> <p><b>boolean selectCurrentFile(void);</b></p>
<p>Returns true if there is a current file.</p> <p><b>Expand or collapse the current file item if it is a folder</b> <br/>
</p> <p><b>boolean expandDirectory(void);</b></p>
<p>A file list item is a folder if getFileName() returns a name with '/' as the last character.</p>
<p>Returns true if current file item is a folder.</p> <p><b>Apply the file name format</b> <br/>
</p> <p><b>applyFilenameFormat(void);</b></p> <p><b>Apply the tag format</b> <br/>
</p> <p><b>applyTagFormat(void);</b></p> <p><b>Apply text encoding</b> <br/>
</p> <p><b>applyTextEncoding(void);</b></p> <p><b>Set the folder name from the tags</b> <br/>
</p> <p><b>boolean setDirNameFromTag(int32 </b><i>tagMask</i><b>, string </b><i>format</i><b>, boolean </b><i>create</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag mask (bit 0 for tag 1, bit 1 for tag 2)</p>
<p><i>format</i></p>
<p>folder name format</p>
<p><i>create</i></p>
<p>true to create, false to rename</p>
<p>Returns true if OK, else the error message is available using getErrorMessage().</p> <p><b>Set subsequent track numbers in the selected files</b> <br/>
</p> <p><b>numberTracks(int32 </b><i>tagMask</i><b>, int32 </b><i>firstTrackNr</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag mask (bit 0 for tag 1, bit 1 for tag 2)</p>
<p><i>firstTrackNr</i></p>
<p>number to use for first file</p> <p><b>Filter the files</b> <br/>
</p> <p><b>filter(string </b><i>expression</i><b>);</b></p>
<p><i>expression</i></p>
<p>filter expression</p> <p><b>Convert ID3v2.3 tags to ID3v2.4</b> <br/>
</p> <p><b>convertToId3v24(void);</b></p> <p><b>Convert ID3v2.4 tags to ID3v2.3</b> <br/>
</p> <p><b>convertToId3v23(void);</b></p>
<p>Returns true if OK.</p> <p><b>Get path of folder</b> <br/>
</p> <p><b>string getDirectoryName(void);</b></p>
<p>Returns absolute path of folder.</p> <p><b>Get name of current file</b> <br/>
</p> <p><b>string getFileName(void);</b></p>
<p>Returns true absolute file name, ends with &quot;/&quot; if it is a folder.</p> <p><b>Set name of selected file</b> <br/>
</p> <p><b>setFileName(string </b><i>name</i><b>);</b></p>
<p><i>name</i></p>
<p>file name</p>
<p>The file will be renamed when the folder is saved.</p> <p><b>Set format to use when setting the filename from the tags</b> <br/>
</p> <p><b>setFileNameFormat(string </b><i>format</i><b>);</b></p>
<p><i>format</i></p>
<p>file name format</p> <p><b>Set the file names of the selected files from the tags</b> <br/>
</p> <p><b>setFileNameFromTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Get value of frame</b> <br/>
</p> <p><b>string getFrame(int32 </b><i>tagMask</i><b>, string </b><i>name</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>name</i></p>
<p>name of frame (e.g. &quot;artist&quot;)</p>
<p>To get binary data like a picture, the name of a file to write can be added after the <i>name</i>, e.g. &quot;Picture:/path/to/file&quot;. In the same way, synchronized lyrics can be exported, e.g. &quot;SYLT:/path/to/file&quot;.</p>
<p>Returns value of frame.</p> <p><b>Set value of frame</b> <br/>
</p> <p><b>boolean setFrame(int32 </b><i>tagMask</i><b>, string </b><i>name</i><b>, string </b><i>value</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p><i>name</i></p>
<p>name of frame (e.g. &quot;artist&quot;)</p>
<p><i>value</i></p>
<p>value of frame</p>
<p>For tag 2 (<i>tagMask</i> 2), if no frame with <i>name</i> exists, a new frame is added, if <i>value</i> is empty, the frame is deleted. To add binary data like a picture, a file can be added after the <i>name</i>, e.g. &quot;Picture:/path/to/file&quot;. &quot;SYLT:/path/to/file&quot; can be used to import synchronized lyrics.</p>
<p>Returns true if OK.</p> <p><b>Get all frames of a tag</b> <br/>
</p> <p><b>array of string getTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p>
<p>Returns list with alternating frame names and values.</p> <p><b>Get technical information about file</b> <br/>
</p> <p><b>array of string getInformation(void);</b></p>
<p>Properties are Format, Bitrate, Samplerate, Channels, Duration, Channel Mode, VBR, Tag 1, Tag 2. Properties which are not available are omitted.</p>
<p>Returns list with alternating property names and values.</p> <p><b>Set tag from file name</b> <br/>
</p> <p><b>setTagFromFileName(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Set tag from other tag</b> <br/>
</p> <p><b>setTagFromOtherTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Copy tag</b> <br/>
</p> <p><b>copyTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Paste tag</b> <br/>
</p> <p><b>pasteTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Remove tag</b> <br/>
</p> <p><b>removeTag(int32 </b><i>tagMask</i><b>);</b></p>
<p><i>tagMask</i></p>
<p>tag bit (1 for tag 1, 2 for tag 2)</p> <p><b>Reparse the configuration</b> <br/>
</p> <p><b>reparseConfiguration(void);</b></p>
<p>Automated configuration changes are possible by modifying the configuration file and then reparsing the configuration.</p> <p><b>Plays the selected files</b> <br/>
</p> <p><b>playAudio(void);</b></p> <h2>QML INTERFACE</h2> <h3>QML Examples</h3>
<p>QML scripts can be invoked via the context menu of the file list and can be set in the tab User Actions of the settings dialog. The scripts which are set there can be used as examples to program custom scripts. QML uses JavaScript, here is the obligatory &quot;Hello World&quot;:</p>
 <pre>import Kid3 1.0
Kid3Script {
  onRun: {
    console.log(&quot;Hello world, folder is&quot;, app.dirName)
    Qt.quit()
  }
}</pre> <p>If this script is saved as /path/to/Example.qml, the user command can be defined as <b>@qml /path/to/Example.qml</b> with name <b>QML Test</b> and Output checked. It can then be started using the QML Test item in the file list context menu, and the output will be visible in the window.</p>
<p>Unfortunately, starting the QML scripts using the <b>qml</b> (e.g. <b>qml -apptype widget -I /usr/lib/kid3/plugins/imports /path/to/Example.qml</b>) is broken in recent versions of Qt. But <b>kid3-cli</b> offers an alternative way to run a QML script from the command line using its <b>execute</b> command.</p>
 <pre>kid3-cli -c &quot;execute @qml /path/to/Example.qml&quot;</pre> <p>To list the titles in the tags 2 of all files in the current folder, the following script could be used:</p>
 <pre>import Kid3 1.0
Kid3Script {
  onRun: {
    app.firstFile()
    do {
      if (app.selectionInfo.tag(Frame.Tag_2).tagFormat) {
        console.log(app.getFrame(tagv2, &quot;title&quot;))
      }
    } while (app.nextFile())
  }
}</pre> <p>If the folder contains many files, such a script might block the user interface for some time. For longer operations, it should therefore have a break from time to time. The alternative implementation below has the work for a single file moved out into a function. This function invokes itself with a timeout of 1 ms at the end, given that more files have to be processed. This will ensure that the GUI remains responsive while the script is running.</p>
 <pre>import Kid3 1.0
Kid3Script {
  onRun: {
    function doWork() {
      if (app.selectionInfo.tag(Frame.Tag_2).tagFormat) {
        console.log(app.getFrame(tagv2, &quot;title&quot;))
      }
      if (!app.nextFile()) {
        Qt.quit()
      } else {
        setTimeout(doWork, 1)
      }
    }
    app.firstFile()
    doWork()
  }
}</pre> <p>When using <b>app.firstFile()</b> with <b>app.nextFile()</b>, all files of the current folder will be processed. If only the selected files shall be affected, use <b>firstFile()</b> and <b>nextFile()</b> instead, these are convenience functions of the Kid3Script component. The following example is a script which copies only the disc number and copyright frames of the selected file.</p>
 <pre>import Kid3 1.1
Kid3Script {
  onRun: {
    function doWork() {
      if (app.selectionInfo.tag(Frame.Tag_2).tagFormat) {
        app.setFrame(tagv2, &quot;*.selected&quot;, false)
        app.setFrame(tagv2, &quot;discnumber.selected&quot;, true)
        app.setFrame(tagv2, &quot;copyright.selected&quot;, true)
        app.copyTags(tagv2)
      }
      if (!nextFile()) {
        Qt.quit()
      } else {
        setTimeout(doWork, 1)
      }
    }
    firstFile()
    doWork()
  }
}</pre> <p>More example scripts come with Kid3 and are already registered as user commands.</p>

<p>•ReplayGain to SoundCheck (ReplayGain2SoundCheck.qml): Create iTunNORM SoundCheck information from replay gain frames.</p>

<p>•Resize Album Art (ResizeAlbumArt.qml): Resize embedded cover art images which are larger than 500x500 pixels.</p>

<p>•Extract Album Art (ExtractAlbumArt.qml): Extract all embedded cover art pictures avoiding duplicates.</p>

<p>•Embed Album Art (EmbedAlbumArt.qml): Embed cover art found in image files into audio files in the same folder.</p>

<p>•Embed Lyrics (EmbedLyrics.qml): Fetch unsynchronized lyrics from web service.</p>

<p>•Text Encoding ID3v1 (ShowTextEncodingV1.qml): Helps to find the encoding of ID3v1 tags by showing the tags of the current file in all available character encodings.</p>

<p>•ID3v1 to ASCII (Tag1ToAscii.qml): Transliterate extended latin characters in the ID3v1 tag to ASCII.</p>

<p>•English Title Case (TitleCase.qml): Formats text in the tags to English title case.</p>

<p>•Rewrite Tags (RewriteTags.qml): Rewrite all tags in the selected files.</p>

<p>•Export CSV (ExportCsv.qml): Export recursively all tags of all files to a CSV file.</p>

<p>•Import CSV (ImportCsv.qml): Import recursively all tags of all files from a CSV file.</p>

<p>•Export JSON (ExportJson.qml): Export recursively all tags of all files to a JSON file.</p>

<p>•Import JSON (ImportJson.qml): Import recursively all tags of all files from a JSON file.</p>

<p>•Export Playlist Folder (ExportPlaylist.qml): Copy all files from a playlist into a folder and rename them according to their position.</p>

<p>•QML Console (QmlConsole.qml): Simple console to play with Kid3's QML API.</p>
 <h3>QML API</h3>
<p>The API can be easily explored using the QML Console, which is available as an example script with a user interface.</p>
<p><b>Kid3Script</b> <br/>
</p> <p>Kid3Script is a regular QML component located inside the plugin folder. You could use another QML component just as well. Using Kid3Script makes it easy to start the script function using the <b>onRun</b> signal handler. Moreover it offers some functions:</p>
 <pre>onRun: Signal handler which is invoked when the script is started
tagv1, tagv2, tagv2v1: Constants for tag parameters
script: Access to scripting functions
configs: Access to configuration objects
getArguments(): List of script arguments
isStandalone(): true if the script was not started from within Kid3
setTimeout(callback, delay): Starts callback after delay ms
firstFile(): To first selected file
nextFile(): To next selected file</pre>  <p><b>Scripting Functions</b> <br/>
</p> <p>As JavaScript and therefore QML too has only a limited set of functions for scripting, the <b>script</b> object has some additional methods, for instance:</p>
 <pre>script.properties(obj): String with Qt properties
script.writeFile(filePath, data): Write data to file, true if OK
script.readFile(filePath): Read data from file
script.removeFile(filePath): Delete file, true if OK
script.fileExists(filePath): true if file exists
script.fileIsWritable(filePath): true if file is writable
script.getFilePermissions(filePath): Get file permission mode bits
script.setFilePermissions(filePath, modeBits): Set file permission mode bits
script.classifyFile(filePath): Get class of file (folder &quot;/&quot;, symlink &quot;@&quot;, exe &quot;*&quot;,
  file &quot; &quot;)
script.renameFile(oldName, newName): Rename file, true if OK
script.copyFile(source, dest): Copy file, true if OK
script.makeDir(path): Create folder, true if OK
script.removeDir(path): Remove folder, true if OK
script.tempPath(): Path to temporary folder
script.musicPath(): Path to music folder
script.listDir(path, [nameFilters], [classify]): List folder entries
script.system(program, [args], [msecs]): Synchronously start a system command,
  [exit code, standard output, standard error] if not timeout
script.systemAsync(program, [args], [callback]): Asynchronously start a system
command, callback will be called with [exit code, standard output, standard
error]
script.getEnv(varName): Get value of environment variable
script.setEnv(varName, value): Set value of environment variable
script.getQtVersion(): Qt version string, e.g. &quot;5.4.1&quot;
script.getDataMd5(data): Get hex string of the MD5 hash of data
script.getDataSize(data): Get size of byte array
script.dataToImage(data, [format]): Create an image from data bytes
script.dataFromImage(img, [format]): Get data bytes from image
script.loadImage(filePath): Load an image from a file
script.saveImage(img, filePath, [format]): Save an image to a file, true if OK
script.imageProperties(img): Get properties of an image, map containing
  &quot;width&quot;, &quot;height&quot;, &quot;depth&quot; and &quot;colorCount&quot;, empty if invalid image
script.scaleImage(img, width, [height]): Scale an image, returns scaled image</pre> <p><b>Application Context</b> <br/>
</p> <p>Using QML, a large part of the Kid3 functions are accessible. The API is similar to the one used for D-Bus. For details, refer to the respective notes.</p>
 <pre>app.openDirectory(path): Open folder
app.unloadAllTags(): Unload all tags
app.saveDirectory(): Save folder
app.revertFileModifications(): Revert
app.importTags(tag, path, fmtIdx): Import file
app.importFromTags(tag, source, extraction): Import from tags
app.importFromTagsToSelection(tag, source, extraction): Import from tags of selected files
app.downloadImage(url, allFilesInDir): Download image
app.exportTags(tag, path, fmtIdx): Export file
app.writePlaylist(): Write playlist
app.getPlaylistItems(path): Get items of a playlist
app.setPlaylistItems(path, items): Set items of a playlist
app.selectAllFiles(): Select all
app.deselectAllFiles(): Deselect
app.firstFile([select], [onlyTaggedFiles]): To first file
app.nextFile([select], [onlyTaggedFiles]): To next file
app.previousFile([select], [onlyTaggedFiles]): To previous file
app.selectCurrentFile([select]): Select current file
app.selectFile(path, [select]): Select a specific file
app.getSelectedFilePaths([onlyTaggedFiles]): Get paths of selected files
app.requestExpandFileList(): Expand all
app.applyFilenameFormat(): Apply filename format
app.applyTagFormat(): Apply tag format
app.applyTextEncoding(): Apply text encoding
app.numberTracks(nr, total, tag, [options]): Number tracks
app.applyFilter(expr): Filter
app.convertToId3v23(): Convert ID3v2.4.0 to ID3v2.3.0
app.convertToId3v24(): Convert ID3v2.3.0 to ID3v2.4.0
app.getFilenameFromTags(tag): Filename from tags
app.getTagsFromFilename(tag): Filename to tags
app.getAllFrames(tag): Get object with all frames
app.getFrame(tag, name): Get frame
app.setFrame(tag, name, value): Set frame
app.getPictureData(): Get data from picture frame
app.setPictureData(data): Set data in picture frame
app.copyToOtherTag(tag): Tags to other tags
app.copyTags(tag): Copy
app.pasteTags(tag): Paste
app.removeTags(tag): Remove
app.playAudio(): Play
app.readConfig(): Read configuration
app.applyChangedConfiguration(): Apply configuration
app.dirName: Folder name
app.selectionInfo.fileName: File name
app.selectionInfo.filePath: Absolute file path
app.selectionInfo.detailInfo: Format details
app.selectionInfo.tag(Frame.Tag_1).tagFormat: Tag 1 format
app.selectionInfo.tag(Frame.Tag_2).tagFormat: Tag 2 format
app.selectionInfo.formatString(tag, format): Substitute codes in format string
app.selectFileName(caption, dir, filter, saveFile): Open file dialog to
select a file
app.selectDirName(caption, dir): Open file dialog to select a folder</pre> <p>For asynchronous operations, callbacks can be connected to signals.</p>
 <pre>function automaticImport(profile) {
  function onAutomaticImportFinished() {
    app.batchImporter.finished.disconnect(onAutomaticImportFinished)
  }
  app.batchImporter.finished.connect(onAutomaticImportFinished)
  app.batchImport(profile, tagv2)
}
function renameDirectory(format) {
  function onRenameActionsScheduled() {
    app.renameActionsScheduled.disconnect(onRenameActionsScheduled)
    app.performRenameActions()
  }
  app.renameActionsScheduled.connect(onRenameActionsScheduled)
  app.renameDirectory(tagv2v1, format, false)
}</pre> <p><b>Configuration Objects</b> <br/>
</p> <p>The different configuration sections are accessible via methods of <b>configs</b>. Their properties can be listed in the QML console.</p>
 <pre>script.properties(configs.networkConfig())</pre> <p>Properties can be set:</p>
 <pre>configs.networkConfig().useProxy = false</pre> 

 <pre>configs.batchImportConfig()
configs.exportConfig()
configs.fileConfig()
configs.filenameFormatConfig()
configs.filterConfig()
configs.findReplaceConfig()
configs.guiConfig()
configs.importConfig()
configs.mainWindowConfig()
configs.networkConfig()
configs.numberTracksConfig()
configs.playlistConfig()
configs.renDirConfig()
configs.tagConfig()
configs.tagFormatConfig()
configs.userActionsConfig()</pre> <h2>AUTHOR</h2>
<p><b>Urs Fleisch</b> &lt;ufleisch at users.sourceforge.net&gt;</p>
<p>Software development</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Urs Fleisch <br/>
</p>
<p><b>FDL</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>gnudb.org</dd>
</dl>
<p>http://gnudb.org</p>
<dl> 
<dt> 2.</dt> 
<dd>MusicBrainz</dd>
</dl>
<p>http://musicbrainz.org</p>
<dl> 
<dt> 3.</dt> 
<dd>Discogs</dd>
</dl>
<p>http://discogs.com</p>
<dl> 
<dt> 4.</dt> 
<dd>Amazon</dd>
</dl>
<p>http://www.amazon.com</p>
<dl> 
<dt> 5.</dt> 
<dd>ID3 specification</dd>
</dl>
<p>http://id3.org/id3v2.4.0-frames</p>
<dl> 
<dt> 6.</dt> 
<dd>SYLT Editor</dd>
</dl>
<p>http://www.compuphase.com/software_sylteditor.htm</p>
<dl> 
<dt> 7.</dt> 
<dd>www.gnudb.org</dd>
</dl>
<p>http://www.gnudb.org</p>
<dl> 
<dt> 8.</dt> 
<dd>gnudb.org</dd>
</dl>
<p>https://gnudb.org/info.php</p>
<dl> 
<dt> 9.</dt> 
<dd>Discogs</dd>
</dl>
<p>https://www.discogs.com/</p>
<dl> 
<dt>10.</dt> 
<dd>freedb.org</dd>
</dl>
<p>http://freedb.org</p>
<dl> 
<dt>11.</dt> 
<dd>ID3 tag version 2.3.0</dd>
</dl>
<p>http://id3.org/id3v2.3.0</p>
<dl> 
<dt>12.</dt> 
<dd>ID3 tag version 2.4.0 - Main Structure</dd>
</dl>
<p>http://id3.org/id3v2.4.0-structure</p>
<dl> 
<dt>13.</dt> 
<dd>LyricWiki</dd>
</dl>
<p>http://www.lyricwiki.org</p>
<dl> 
<dt>14.</dt> 
<dd>Google</dd>
</dl>
<p>http://www.google.com</p>
<dl> 
<dt>15.</dt> 
<dd>id3lib</dd>
</dl>
<p>http://id3lib.sourceforge.net</p>
<dl> 
<dt>16.</dt> 
<dd>libogg</dd>
</dl>
<p>http://xiph.org/ogg/</p>
<dl> 
<dt>17.</dt> 
<dd>libvorbis, libvorbisfile</dd>
</dl>
<p>http://xiph.org/vorbis/</p>
<dl> 
<dt>18.</dt> 
<dd>libFLAC++ and libFLAC</dd>
</dl>
<p>http://flac.sourceforge.net</p>
<dl> 
<dt>19.</dt> 
<dd>TagLib</dd>
</dl>
<p>http://taglib.github.io/</p>
<dl> 
<dt>20.</dt> 
<dd>mp4v2</dd>
</dl>
<p>https://mp4v2.org/</p>
<dl> 
<dt>21.</dt> 
<dd>Chromaprint</dd>
</dl>
<p>http://acoustid.org/chromaprint</p>
<dl> 
<dt>22.</dt> 
<dd>libav</dd>
</dl>
<p>http://libav.org/</p>
<dl> 
<dt>23.</dt> 
<dd>FDL</dd>
</dl>
<p>http://www.gnu.org/licenses/licenses.html#FDL</p>
<dl> 
<dt>24.</dt> 
<dd>GPL</dd>
</dl>
<p>http://www.gnu.org/licenses/licenses.html#GPL</p>
<dl> 
<dt>25.</dt> 
<dd>Qt(TM)</dd>
</dl>
<p>https://www.qt.io</p>
<dl> 
<dt>26.</dt> 
<dd>KDE</dd>
</dl>
<p>http://www.kde.org</p>
