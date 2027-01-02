---
title: "lomiri-thumbnailer-admin(1)"
name: "lomiri-thumbnailer-admin"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lomiri-thumbnailer-admin/"
description: "lomiri-thumbnailer-admin – Thumbnailer administrative tool"
---

<p>lomiri-thumbnailer-admin – Thumbnailer administrative tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>lomiri-thumbnailer-admin command [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lomiri-thumbnailer-admin</b> program provides a simple administrative tool to access the <b>thumbnailer-service</b>(1), for example, to retrieve a thumbnail, display statistics, or selectively clear one ore more of the service's internal caches.</p> <h3>Internal caches</h3>
<p>The thumbnailer service maintains three internal caches:</p>
<dl> 
<dt>Image cache</dt> 
<dd>The image cache stores images that are expensive to retrieve (namely images downloaded from the image server (dash.ubuntu.com) or extracted from video files). Images in this cache are kept at high resolution, up to a limit of <b>max-thumbnail-size</b> (usually 1920) pixels in the larger dimension (see <b>thumbnailer-settings</b>(5)). The image cache is used to create thumbnails at smaller sizes that are then inserted into the thumbnail cache (to avoid repeated download or extraction of the original images).</dd> 
<dt>Thumbnail cache</dt> 
<dd>The thumbnail cache stores images that are scaled to a size that was previously requested by a client. If a client asks for a thumbnail that was previously generated at the same size, it is returned from this cache.</dd> 
<dt>Failure cache</dt> 
<dd>The failure cache contains the keys for media (local or remote) for which no thumbnail could be generated, either because a local file does not contain artwork, or because the image server has returned an authoritative answer that no image is available. If a client asks for an image that is in the failure cache, the service does not try to create a thumbnail for some period of time, to avoid expensive repeated attempts to retrieve artwork that does not exist.</dd>
</dl>
<p>Commands that can selectively be applied to these caches use the following <i>cache-id</i>:</p>
<dl> 
<dt><b>i</b></dt> 
<dd>Image cache</dd> 
<dt><b>t</b></dt> 
<dd>Thumbnail cache</dd> 
<dt><b>f</b></dt> 
<dd>Failure cache</dd>
</dl> <h3>Sizes and scaling</h3>
<p>Thumbnails are never larger than <b>max-thumbnail-size</b> in the larger dimension (usually 1920, see <b>thumbnailer-settings</b>(5)), even if a larger size is requested.</p>
<p>Commands that create thumbnails expect a size in pixels to be specified as follows:</p>
<dl> 
<dt><i>width</i><b>x</b><i>height</i></dt> 
<dd>Create a thumbnail scaled to fit a bounding box of <i>width</i> and <i>height</i>, for example, <b>--size 640x480</b>. If only a single dimension is provided, the thumbnail is scaled to fit into a square bounding box of the specified size, for example, <b>-s 256</b>.</dd>
<dd>Specifying a size with one dimension explicitly set to zero leaves that dimension unconstrained. For example, <b>--size 0x480</b> produces a thumbnail no taller than 480 pixels of any width, (subject to the <b>max-thumbnail-size</b> limit).</dd> 
 
<dd>Specifying a size of zero (or not specifying any size) is equivalent to specifying <b>max-thumbnail-size</b> in both dimensions.</dd> 
 
<dd>Scaling always maintains the aspect ratio of the original image, and ensures that a thumbnail has a size of at least one pixel in the smaller dimension.</dd> 
 
<dd>Requests for thumbnails that are larger than the original image are automatically reduced to the original image size, that is, original artwork is never scaled up.</dd></dl> <h3>Media formats and output files</h3>
<p>Most common image formats, such as PNG, JPEG, BMP, and so on, are recognized. For streaming media, the recognized formats depend on the installed gstreamer codecs.</p>
<p>Thumbnails are always returned in PNG format, regardless of the encoding of the original image. The generated thumbnail file is tagged with the requested (not actual) image size. For example,</p>
<p><b>lomiri-thumbnailer-admin get --size=320x240 screen.jpg</b></p>
<p>creates a file named <b>screen_320x480.png</b>.</p>
 <h2>COMMAND OVERVIEW</h2>
<dl> 
<dt><b>lomiri-thumbnailer-admin clear [<i>cache-id</i>]</b></dt> 
<dd>Clear all internal caches.</dd> 
<dt><b>lomiri-thumbnailer-admin stats [<i>cache-id</i>]</b></dt> 
<dd>Display cache statistics.</dd> 
<dt><b>lomiri-thumbnailer-admin zero-stats [<i>cache-id</i>]</b></dt> 
<dd>Zero statistics counters.</dd> 
<dt><b>lomiri-thumbnailer-admin get file [<i>dir</i>]</b></dt> 
<dd>Get a thumbnail from a file.</dd> 
<dt><b>lomiri-thumbnailer-admin get-artist artist album [<i>dir</i>]</b></dt> 
<dd>Get an artist thumbnail from the image server.</dd> 
<dt><b>lomiri-thumbnailer-admin get-album artist album [<i>dir</i>]</b></dt> 
<dd>Get an album thumbnail from the image server.</dd> 
<dt><b>lomiri-thumbnailer-admin compact</b></dt> 
<dd>Compact internal caches.</dd> 
<dt><b>lomiri-thumbnailer-admin shutdown</b></dt> 
<dd>Shut down the thumbnailer service.  </dd>
</dl> <h2>COMMAND REFERENCE</h2>
<p><b>lomiri-thumbnailer-admin --help</b> <br/> <b>lomiri-thumbnailer-admin -h</b></p>
<p>Display a general help message for all commands.</p>

<p><b>lomiri-thumbnailer-admin clear [<i>cache-id</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p>Clear all three internal caches. If <i>cache-id</i> is provided, clear only the selected cache.</p> 
<p><b>lomiri-thumbnailer-admin stats [<i>cache-id</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p><b>--verbose</b>
<br/>
<b>-v</b></p><p>Show histogram of entry sizes.</p> <p>Display detailed cache statistics. If <i>cache-id</i> is provided, limit the display to the selected cache.</p> 
<p><b>lomiri-thumbnailer-admin zero-stats [<i>cache-id</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p>Reset the statistics counters and timestamps to zero. If <i>cache-id</i> is provided, reset the statistics only for the selected cache.</p> 
<p><b>lomiri-thumbnailer-admin get file [<i>dir</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p><b>--size <i>pixels</i></b>
<br/>
<b>--s <i>pixels</i></b></p><p>Set the thumbnail size.</p> <p>Extract a thumbnail from the specified media <b>file</b>.</p>
<p>If <i>dir</i> is specified, place the thumbnail into the specified directory (default: current directory).</p>
<p>The output file name is <i>basename</i><b>_</b><i>size</i><b>.png</b>. For example, for a file <b>song.mp3</b>, the output file name is <b>song_0x0.png</b> if no specific size was provided.</p> 
<p><b>lomiri-thumbnailer-admin get-artist artist album [<i>dir</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p><b>--size <i>pixels</i></b>
<br/>
<b>--s <i>pixels</i></b></p><p>Set the thumbnail size.</p> <p>Retrieve artist artwork for the specified <b>artist</b> and <b>album</b>. The album can be an empty string but, because artist names alone can be ambiguous, specifying an album as well may yield a better result.</p>
<p>If <i>dir</i> is specified, place the thumbnail into the specified directory (default: current directory).</p>
<p>The output file name is <i>artist</i><b>_</b><i>album</i><b>_artist_</b><i>size</i><b>.png</b>. For example, for Jethro Tull's &quot;Aqualung&quot;, the file name is <b>Jethro Tull_Aqualung_artist_0x0.png</b> if no specific size was provided.</p> 
<p><b>lomiri-thumbnailer-admin get-album artist album [<i>dir</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p><b>--size <i>pixels</i></b>
<br/>
<b>--s <i>pixels</i></b></p><p>Set the thumbnail size.</p> <p>Retrieve album cover artwork for the specified <b>artist</b> and <b>album</b>. The artist can be an empty string but, because album titles alone can be ambiguous, specifying an artist as well may yield a better result.</p>
<p>If <i>dir</i> is specified, place the thumbnail into the specified directory (default: current directory).</p>
<p>The output file name is <i>artist</i><b>_</b><i>album</i><b>_album_</b><i>size</i><b>.png</b>. For example, for Jethro Tull's &quot;Aqualung&quot;, the file name is <b>Jethro Tull_Aqualung_album_0x0.png</b> if no specific size was provided.</p> 
<p><b>lomiri-thumbnailer-admin compact [<i>cache-id</i>]</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p>Compact all three internal caches so the take up the smallest possible amount of disk space. If <i>cache-id</i> is provided, clear only the selected cache.</p>
<p>After some time of use, the on-disk size of a cache can be 25–30% larger than its nominal size. Compaction reclaims the wasted space, but is slow and, while in progress, other thumbnail requests are delayed until compaction completes. (It can take tens of seconds to compact a cache with a nominal size of 100 MB, depending on the speed of the hardware.)</p> 
<p><b>lomiri-thumbnailer-admin shutdown</b></p>
<p>Options:</p><p><b>--help</b>
<br/>
<b>-h</b></p><p>Show help message.</p> <p>Shut down the thumbnailer service. This is useful mainly after changing settings (which are read only once when the service starts).</p>  <h2>SEE ALSO</h2>
<p><b>thumbnailer-service(1), thumbnailer-settings(5)</b></p>
