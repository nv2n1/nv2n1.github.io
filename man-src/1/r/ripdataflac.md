---
title: "ripdataflac(1)"
name: "ripdataflac"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ripdataflac/"
description: "flactag – A tagger for whole album FLACs using data from the MusicBrainz service"
---

<p>flactag – A tagger for whole album FLACs using data from the MusicBrainz service</p> <h2>SYNOPSIS</h2>
<p>flactag [options] flacfile [ flacfile ] [ flacfile ]</p><p>ripflac basename [ /path/to/cdrom ]</p><p>ripdataflac basename numtracks [ /path/to/cdrom ]</p><p>checkflac flacfile</p><p>discid devicename</p><h2>RIPPING CDS TO FLAC</h2>
<p><b>IMPORTANT: I think I found a bug in </b><b>cueconvert</b><b> which means that any FLAC files generated from CDs that used INDEX marks to separate tracks that didn’t have any pre-gap would generate invalid disc IDs. I would urge you to use the </b><b>checkflac</b><b> script provided to compare any disks you may have ripped with their FLAC files to ensure that the discids match correctly. Included in this release is a SED script which will massage the TOC file of a CD to work around this problem. Unfortunately, the only way to recover from this is to re-rip the CD.</b></p>
<p>To rip a CD to flac, simply enter ripflac &lt;basename&gt; (where basename is used as the base name of the FLAC file you will be creating. The CD in the drive will be ripped, and a FLAC file created containing an embedded CUE sheet. ripflac takes an optional final parameter for the path to the CD drive, which defaults to /dev/cdrom.</p>
<p>If the original CD contains data tracks, then the FLAC conversion will fail. Should this happen, enter ripdataflac &lt;basename&gt; &lt;range&gt; (where basename is the same one specified in the first rip attempt, and range is the range of tracks to rip (e.g. if the CD has 13 tracks, where track 13 is the data track, then the range would be 1-12). ripdataflac takes an optional final parameter for the path to the CD drive, which defaults to /dev/cdrom.</p>
<p>During the ripping of the data CD, you will be provided with the CUE sheet in an editor. You should delete the data track from this CUE sheet file and save it (I will try to automate this process at some point).</p>
<p>Both these scripts will compare the calculated discid of the FLAC file with the discid of the CD in the drive. If they do not match, a warning will be issued.</p>
<p>The <b>discid</b> command can be used to display the disc ID of a CD in the drive.</p> <h2>DESCRIPTION</h2>
<p>The <b>flactag</b> command retrieves and writes tag information for a whole-album FLAC file. The data is retrieved from the MusicBrainz service. Additionally, if an Amazon ASIN is associated with the release, then cover art will be included in the FLAC file.</p>
<p><b>flactag</b> can be used either interactively or in batch mode</p> <h2>OPTIONS</h2>
<p>-v, --version</p>
<p>Display the software version.</p>
<p>-h, --help</p>
<p>Display brief usage information.</p>
<p>-d, --discid</p>
<p>Display the calculated disc ID for the specified FLAC file and exit.</p>
<p>-s, --submit-url</p>
<p>Display the URL used to submit information for this file to the MusicBrainz service. Use this to submit data for your CD if the data returned does not match.</p>
<p>-c, --check</p>
<p>This option will compare the file’s tags against those returned from the MusicBrainz service. A message will be displayed indicating where the tags match or not.</p>
<p>-w, --write</p>
<p>This option implies <b>--check</b>. If the files tags differ from those returned from the MusicBrainz service, the tags will be written to the file.</p>
<p>-f, --force-write</p>
<p>If --write is specified then tags will be written even if they appear to match those already in the file.</p>
<p>-r, --rename</p>
<p>The filename will be compared with that specified by the rename rules, and if it doesn’t match, the file will be renamed.</p>
<p>-o, --overwrite-existing</p>
<p>If --rename is specified then existing files will be overwritten when renaming.</p>
<p>-O &lt;discID&gt;, --override-discid &lt;discID&gt;</p>
<p>Instead of calculating disc ID from the cuesheet, flactag will use the provided disc ID to query MusicBrainz. Only one FLAC file can be processed when this option is used.</p> <h2>BATCH MODE</h2>
<p><b>flactag</b> can be used in batch mode to process an entire music collection. For example, to check every FLAC file, write new tags and rename appropriately:</p>
<p>find /var/spool/music -name &quot;*.flac&quot; -print0 | xargs -0 flactag --write --rename</p> <h2>INTERACTIVE MODE</h2>
<p>If <b>flactac</b> is executed without any options, it will interactively process all FLAC files given as arguments.</p>
<p>If the flactag utility does not find information for your CD, a URL will be provided to submit information for it. Often the MusicBrainz server will have information about the tracks and artist, but cannot match this up to your CD. In these circumstances, it is simply a matter of 'associating\' your CD’s DiskID with the correct album data on the MusicBrainz server. In other instances, you may be required to enter the track and album information into the MusicBrainz service. Once you have entered this information, you can re-run flactag, and the data should be downloaded from the MusicBrainz server.</p>
<p>If the flactag utility finds information for your CD at the musicbrainz server, the application’s main window will be shown.</p>
<p>This contains three main areas:</p>

<p>•The <b>'Albums'</b> window. This will contain a list of albums that match the DiskID for your FLAC file.</p>

<p>•The <b>'Tracks'</b> window. This contains a list of all the tracks on the currently selected album.</p>

<p>•The <b>'Tags'</b> window. At startup, this will contain a list of the tags currently found in your FLAC file. If there are no tags present, then an empty set appropriate for the album will be displayed. If you make changes to these tags, an asterisk ('*') will be displayed to indicate that this information has been changed.</p>
<p>The currently active window will be highlighted by the border and window title changing colour. To switch between the three windows, press the <b>TAB</b> key. To scroll around the active window, use the <b>cursor UP</b> and <b>cursor DOWN</b> keys (to scroll one line at a time) or the <b>PAGE UP</b> and <b>PAGE DOWN</b> keys (to scroll half a page at a time). Scrolling in the <b>'Albums'</b> window will update the information in the <b>'Tracks'</b> window appropriately.</p>
<p>Once the appropriate album has been selected, pressing <b>c</b> will copy the tags for that album into the <b>'Tags'</b> window. These tags can then be saved to the FLAC file by pressing the <b>w</b> key.</p>
<p>Pressing <b>r</b> will rename the file based on the settings in the configuration file (~/.flactag - this file is created automatically the first time you run <b>flactag</b>). Note that this facility uses the tags that are actually written to the file, so should generally be performed after the new tags have been written. This option will be unavailable if the filename and location are already correct.</p>
<p>Pressing <b>q</b> will move to the next file specified on the command line. If all files have been processed, the application will exit.</p> <h2>FILE RENAMING DETAILS</h2>
<p>The following configuration file (~/.flactag) entries affect file renaming:</p>

<p>•<b>BasePath</b> - This is the <i>root</i> directory of where your music files should be stored. (e.g. /var/spool/music)</p>

<p>•<b>SingleDiskFileName</b> - This template is used to rename disks that are not part of a multi-disk set.</p>

<p>•<b>MultiDiskFileName</b> - This template is used to rename disks that are part of a multi-disk set.</p>

<p>•<b>DirectoryCreatePermissions</b> - The permissions to be set on any directory that is created (e.g. 0755).</p>

<p>•<b>CreateCuesheetAfterRename</b> - If set to true, flactag will generate a cuesheet file to accompany the renamed FLAC file.</p>
<p>The FileName templates can accept the following parameters:</p>

<p>•<b>%A</b> - This will be replaced with the artist name</p>

<p>•<b>%S</b> - This will be replaced with the artist sort name</p>

<p>•<b>%T</b> - This will be replaced with the album title</p>

<p>•<b>%D</b> - This will be replaced with the disk number</p>

<p>•<b>%Y</b> - This will be replaced with the year</p>

<p>•<b>%G</b> - This will be replaced with the genre</p>

<p>•<b>%1</b> - This will be replaced with the first character of the artist sort name</p>

<p>•<b>%E</b> - This will be replaced by the appropriate filename extension (flac or cue)</p>
<p>If any item is used but does not have a value, then it will be stored as (for example) NOGENRE (if the genre tag is empty).</p> <h2>USING A DIFFERENT MUSICBRAINZ SERVER</h2>
<p>To use a different MusicBrainz server (for example if you have a local mirror) you can set the <i>Server</i> and <i>Port</i> parameters in the configuration file.</p>
<p>e.g.</p>
<p>Server=mbserver.localdomain</p>
<p>Port=5000</p> <h2>BUGS / LIMITATIONS / FUTURE ENHANCEMENTS</h2>
<p>•Once changes are written to the FLAC file, there is no way of reverting back to the original tags.</p> <h2>AUTHOR</h2>
<p>Written by</p>
<p>Andy Hawkins, &lt;andy@gently.org.uk&gt;</p>
<p>Daniel Pocock, &lt;daniel@pocock.com.au&gt;</p> <h2>RESOURCES</h2>
<p>Main web site: http://flactag.sourceforge.net</p> <h2>COPYING</h2>
<p>Copyright (C) 2007-2012 Andy Hawkins Copyright (C) 2011-2012 Daniel Pocock</p>
<p>Use of this software is granted under the terms of the GNU General Public License (GPL) v3.</p> <h2>AUTHOR</h2>
<p><b>Andy Hawkins</b> &lt;andy@gently.org.uk&gt;</p>
<p>Author.</p>
