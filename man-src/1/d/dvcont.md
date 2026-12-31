---

title: "dvcont(1)"
name: "dvcont"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvcont/"
description: "dvcont – send control commands to DV cameras"
---

<p>dvcont – send control commands to DV cameras</p> <h2>SYNOPSIS</h2>
<pre><code>dvcont &lt;command1&gt; [ &lt;command2&gt; ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvcont</b> is a command line tool to send control commands via an IEEE1394 link to a device that implements the AV/C specifications by the 1394 Trade Association. Or for the non-techies: <b>dvcont</b> lets you remote control your DV camera via a Firewire cable. The following <i>command</i>s are understood:</p>
<dl> 
<dt><b>dev </b><i>&lt;number&gt;</i></dt> 
<dd>Select device <i>number</i> on chain to use. (dvcont tries to automatically detect the camera. Use the <b>dev</b> command BEFORE any other commands for manual control.)</dd> 
<dt><b>play</b></dt> 
<dd>Tell the camera to play. If already playing, it toggles slow-motion.</dd> 
<dt><b>reverse</b></dt> 
<dd>Tell the camera to play in reverse. If already playing, it toggles slow-motion.</dd> 
<dt><b>trickplay &lt; -14 to +14 &gt;</b></dt> 
<dd>Tell the camera to play at various speeds. 0 = forward play, -14 = fastest reverse, -8 = 1X reverse, -1 = slowest reverse, 1 = slowest forward, 8 = 1X forward, 14 = fastest forward. (Not supported by all cameras.)</dd> 
<dt><b>stop</b></dt> 
<dd>Tell the camera to stop playing.</dd> 
<dt><b>rewind</b></dt> 
<dd>Tell the camera to rewind. (Use in stop or play mode.)</dd> 
<dt><b>ff</b></dt> 
<dd>Tell the camera to fast forward. (Use in stop or play mode.)</dd> 
<dt><b>pause</b></dt> 
<dd>Tell the camera to toggle pause play.</dd> 
<dt><b>next</b></dt> 
<dd>Tell the camera to go to the next frame. (Use in pause mode.)</dd> 
<dt><b>nextindex</b></dt> 
<dd>Tell the camera to search for the next scene. (Use in pause or play mode.)</dd> 
<dt><b>prev</b></dt> 
<dd>Tell the camera to go to the previous frame. (Use in pause mode)</dd> 
<dt><b>previndex</b></dt> 
<dd>Tell the camera to search for the previous scene. (Use in pause or play mode)</dd> 
<dt><b>record</b></dt> 
<dd>Tell the camera to record. (Use with caution!)</dd> 
<dt><b>eject</b></dt> 
<dd>Tell the camera to eject the tape. (Not supported by all cameras.)</dd> 
<dt><b>timecode</b></dt> 
<dd>Report the timecode on tape in the format HH:MM:SS:FF (hours, minutes, seconds, intra-second frames).</dd> 
<dt><b>seek </b><i>&lt;timecode&gt;</i></dt> 
<dd>Tell the camera to go to the <i>timecode</i>, given in format HH:MM:SS:FF as above.</dd> 
<dt><b>status</b></dt> 
<dd>Report the status of the device.</dd> 
<dt><b>pluginfo</b></dt> 
<dd>Report available plugs. (This option is mainly intended for internal development.)</dd> 
<dt><b>verbose</b></dt> 
<dd>Tell the program to tell you debug info.</dd> 
<dt><b>version</b></dt> 
<dd>Tell the program to tell you the program version.</dd> 
<dt><b>help</b></dt> 
<dd>Tell the program to show you a help screen.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>dvcont</b> was written by Jason Howard &lt;jason@spectsoft.com&gt; and Dan Dennedy &lt;dan@dennedy.org&gt;. This man page was written with the help of <b>help2man</b> by Daniel Kobras &lt;kobras@debian.org&gt; for the Debian GNU/Linux distribution (but may be used by others). Updated by Dan Dennedy &lt;dan@dennedy.org&gt;.</p>
