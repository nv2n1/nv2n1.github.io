---
title: "thumbnailer-service(1)"
name: "thumbnailer-service"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thumbnailer-service/"
description: "thumbnailer-service – Thumbnailer service"
---

<p>thumbnailer-service – Thumbnailer service</p>
 <h2>SYNOPSIS</h2>
<pre><code>thumbnailer-service</code></pre><h2>DESCRIPTION</h2>
<p>The <b>thumbnailer-service</b> program provides a DBus service for creating thumbnail images from local media files (photos, audio, and video files), as well as album cover artwork and artist images for many musicians and bands.</p>
<p>Original images and scaled thumbnails are cached on disk, so requests for a thumbnail for a previously retrieved image (whether in the same size or a different size) are delivered as efficiently as possible.</p>
<p>The service is fast and scalable, and it guarantees the integrity of on-disk data structures even in the face of a crash or power loss.</p>
<p>The service is activated on demand by DBus and, by default, shuts down after 30 seconds of idle time.</p>
<p>The service connects to the DBus session bus as <b>com.lomiri.Thumbnailer</b>. The interface to retrieve thumbnails is provided at the path <b>/com/lomiri/Thumbnailer</b>, and the administrative interface (see <b>lomiri-thumbnailer-admin</b>(1)) is provided at the path <b>/com/lomiri/ThumbnailerAdmin</b>.</p>
 <h2>CONFIGURATION</h2>
<p>The service uses <b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7) for its configuration. See <b>thumbnailer-settings</b>(5) for details.</p>
 <h2>ENVIRONMENT</h2>
<p>The service reads the following environment variables:</p>
<dl> 
<dt><b>THUMBNAILER_UTIL_DIR</b></dt> 
<dd>The directory in which to look for the <b>vs-thumb</b> executable, which is used to extract images from streaming media. If not set, the program is expected to be in <b>/usr/lib/</b><i>&lt;arch&gt;</i><b>/thumbnailer</b>.</dd> 
<dt><b>THUMBNAILER_MAX_IDLE</b></dt> 
<dd>The service exits once it has been idle for the number of milliseconds specified by this variable. If not set, a default value of 30000 is assumed.</dd> 
<dt><b>THUMBNAILER_UBUNTU_SERVER_URL</b></dt> 
<dd>This variable overrides the URI of the remote image server. If not set, the default URI <b>https://dash.ubuntu.com</b> is used.</dd> 
<dt><b>THUMBNAILER_LOG_LEVEL</b></dt> 
<dd>This variable overrides the value of the <b>log-level</b> setting.</dd> 
<dt><b>XDG_CACHE_HOME</b></dt> 
<dd>This variable determines the location of the on-disk caches. Caches are written to subdirectories of <b>$XDG_CACHE_HOME/lomiri-thumbnailer</b>. If <b>XDG_CACHE_HOME</b> is not set, <b>$HOME/.cache/lomiri-thumbnailer</b> is used. If <b>$HOME</b> is also not set, the home directory is determined by its setting in <b>/etc/passwd</b> and <i>home-dir</i><b>/.cache/lomiri-thumbnailer</b> is used.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lomiri-thumbnailer-admin(1), thumbnailer-settings(5), <a href="/docs/linux/man/7-dconf/">dconf</a>(7), <a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b></p>
