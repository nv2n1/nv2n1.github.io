---

title: "gmpc(1)"
name: "gmpc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmpc/"
description: "GMPC – Gnome Music Player Client"
---

<p>GMPC – Gnome Music Player Client</p>
 <h2>SYNOPSIS</h2>
<pre><code>GMPC [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>GMPC is a fully featured but still very lightweight gtk client for the music player daemon (MPD).</p>
<p>It provides several different ways to browse your music. Based on the file system, tags, search and metadata.</p>

<p>GMPC can show the following types of metadata:</p>
<p>* Album covers <br/> * Artist images <br/> * Lyrics <br/> * Guitar tabs <br/> * Album information <br/> * Artist biography <br/> * Similar artist <br/> * Similar songs</p>
<p>GMPC uses plugins to fetch metadata and can be extended using plugins.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--fullscreen</b></dt> 
<dd>Start fullscreen.</dd> 
<dt><b>--start-hidden</b></dt> 
<dd>Start hidden.</dd> 
<dt><b>--quit</b></dt> 
<dd>Quit the running GMPC instance</dd> 
<dt><b>--profile=&lt;profile&gt;</b></dt> 
<dd>Start with a specific profile.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help message.</dd> 
<dt><b>--debug-level=&lt;level&gt;</b></dt> 
<dd>Make GMPC output debug information <p>0 - No output</p> <p>1 - Error Messages</p> <p>2 - Error and Warning Messages</p> <p>3 - All Messages</p> </dd> 
<dt><b>--log-filter=&lt;LogDomain&gt;</b></dt> 
<dd>Print out debug information from a certain log domain. Example domains: <b>Config,</b> <b>MetaImage,</b> <b>MpdData.Model,</b> <b>MpdData.Model.Playlist,</b> <b>MpdData.TreeView,</b> <b>Profiles,</b> <b>Gmpc,</b> <b>Playlist,</b> <b>Plugin,</b> <b>Preferences,</b> <b>TrayIcon</b></dd> 
<dt><b>--version</b></dt> 
<dd>Display version and if possible git revision.</dd> 
<dt><b>--config=&lt;file&gt;</b></dt> 
<dd>Use config file &lt;file&gt;</dd> 
<dt><b>--clean-cover-db</b></dt> 
<dd>Cleans up the cover db.</dd> 
<dt><b>--disable-plugins</b></dt> 
<dd>Don't load any plugins.</dd> 
<dt><b>--bug-information</b></dt> 
<dd>Show a dialog with useful information for a bug report.</dd> 
<dt><b>--icon-theme</b></dt> 
<dd>Change the icon theme used by GMPC. (Used for testing)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Website: http://gmpclient.org/</p>
<p>MPD Website: http://www.musicpd.org</p>
<p>Bug tracker: http://www.musicpd.org/mantis/</p>
<p><b>gmpc-remote-stream(1)</b> <b><a href="/docs/linux/man/1-gmpc-remote/">gmpc-remote</a>(1)</b> <b><a href="/docs/linux/man/1-mpd/">mpd</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>GMPC was written by Qball Cow &lt;qball@gmpclient.org&gt;</p>
<p>Special thanks to all the people that provided feedback and patches</p>
