---
title: "himdcli(1)"
name: "himdcli"
section: "1"
letter: "h"
url: "/docs/linux/man/1-himdcli/"
description: "himdcli – Command line interface for accessing HiMD Walkman"
---

<p>himdcli – Command line interface for accessing HiMD Walkman</p> <h2>SYNOPSIS</h2>
<pre><code>himdcli &lt;HiMD path&gt; &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>himdcli</b> is a command line interface for accessing HiMD Walkman. It uses the libhimd library to read and write audio tracks from a HiMD filesystem which can be mounted directly from a physical HiMD Walkman or a previously created image file of a HiMD. The mount point of the HiMD filesystem must be provided as an argument to <b>himdcli</b> together with the command to be performed.</p>
<p>Currently libhimd and therefore <b>himdcli</b> implements full read access for PCM, ATRAC-3+ and MP3 tracks as well as experimental write support for MP3 tracks (MP3 playback is supported by second and third generation of HiMD Walkman only). Non-MP3 tracks are protected by Sony's DRM software stack OpenMG, which require a sophisticated calculation of keys and access control lists. Writing of non-MP3 tracks is therefore currently not yet supported.</p>
<p>In addition to transfer capabilities, <b>himdcli</b> provides some commands for debugging purposes. These include <b>strings</b> to display all strings found in the track list file (TRKIDX##.HMA), <b>tracks</b> and <b>tracks</b> <b>verbose</b> to display (detailed technical) track information, <b>discid</b> to display the disc id (comparable to the filesystem ID of FAT formatted volumes) which is used by the OpenMG encryption, <b>mp3key</b> to display the MP3 encryption key for a given MP3 track on disc as well as <b>holes</b> to display the holes in a non-contiguous ATDATA##.HMA file (a container file where all tracks are stored on a HiMD filesystem).</p>
 <h2>COMMANDS</h2>
<p>himdcli currently accepts the following commands:</p>
<dl> 
<dt><b>help</b></dt> 
<dd>Show command overview list. <b>strings</b> Dumps all strings found in the tracklist file.</dd> 
<dt><b>tracks</b></dt> 
<dd>Lists all tracks on disc.</dd> 
<dt><b>tracks verbose</b></dt> 
<dd>Lists details of all tracks on disc.</dd> 
<dt><b>discid</b></dt> 
<dd>Reads the disc id of the inserted medium.</dd> 
<dt><b>holes</b></dt> 
<dd>Lists all holes on disc.</dd> 
<dt><b>mp3key &lt;TRK&gt;</b></dt> 
<dd>Shows the MP3 encryption key for track #&lt;TRK&gt;.</dd> 
<dt><b>dumptrack &lt;TRK&gt;</b></dt> 
<dd>Dumps track #&lt;TRK&gt;.</dd> 
<dt><b>dumpmp3 &lt;TRK&gt;</b></dt> 
<dd>Dumps MP3 track #&lt;TRK&gt;.</dd> 
<dt><b>dumpnonmp3 &lt;TRK&gt;</b></dt> 
<dd>Dumps non-MP3 track #&lt;TRK&gt;.</dd> 
<dt><b>writemp3 &lt;FILE&gt;</b></dt> 
<dd>Writes the MP3 file &lt;FILE&gt; to disc.</dd>
</dl>
<p>When invoked without any arguments, himdcli outputs a short message with usage information.</p> <h2>SEE ALSO</h2>
<p><i>netmdcli</i>(1), <i>qhimdtransfer</i>(1)</p> <h2>AUTHOR</h2>
<p>The linux-minidisc project - &lt;https://wiki.physik.fu-berlin.de/linux-minidisc&gt;.</p>
<p>This manual page was written by John Paul Adrian Glaubitz &lt;glaubitz@physik.fu-berlin.de&gt;.</p>
