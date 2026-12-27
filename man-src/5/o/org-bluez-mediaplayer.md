---
title: "org.bluez.MediaPlayer(5)"
name: "org-bluez-mediaplayer"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediaplayer/"
description: "org.bluez.MediaPlayer – BlueZ D-Bus MediaPlayer API documentation"
---

<p>org.bluez.MediaPlayer - BlueZ D-Bus MediaPlayer API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez (Controller role)</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaPlayer1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/player#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-player(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Play()</h3>
<p>Resume playback.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.play [item]</dd>
</dl><h3>void Pause()</h3>
<p>Pause playback.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.pause</dd>
</dl><h3>void Stop()</h3>
<p>Stop playback.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.stop</dd>
</dl><h3>void Next()</h3>
<p>Next item.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.next</dd>
</dl><h3>void Previous()</h3>
<p>Previous item.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.previous</dd>
</dl><h3>void FastForward()</h3>
<p>Fast forward playback, this action is only stopped when another method in this interface is called.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.fast-forward</dd>
</dl><h3>void Rewind()</h3>
<p>Rewind playback, this action is only stopped when another method in this interface is called.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; player.rewind</dd>
</dl><h3>void Press(byte avc_key)</h3>
<p>Press a specific key to send as passthrough command.</p>
<p>The key will be released automatically. Use Hold() instead if the intention is to hold down the key.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>void Hold(byte avc_key)</h3>
<p>Press and hold a specific key to send as passthrough command. It is the responsibility of the caller to make sure that Release() is called after calling this method.</p>
<p>The held key will also be released when any other method in this interface is called.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>void Release()</h3>
<p>Release the previously held key invoked using Hold().</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>Properties</h3> <h3>string Equalizer [readwrite]</h3>
<p>Indicates Player Equalizer setting.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;off&quot;</b></dt> 
 
<dt><b>&quot;on&quot;</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; equalizer &lt;on/off&gt;</dd>
</dl><h3>string Repeat [readwrite]</h3>
<p>Indicates Player Repeat setting.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;off&quot;</b></dt> 
 
<dt><b>&quot;singletrack&quot;</b></dt> 
 
<dt><b>&quot;alltracks&quot;</b></dt> 
 
<dt><b>&quot;group&quot;</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; repeat &lt;singletrack/alltracks/group/off&gt;</dd>
</dl><h3>string Shuffle [readwrite]</h3>
<p>Indicates Player Suffle setting.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;off&quot;</b></dt> 
 
<dt><b>&quot;alltracks&quot;</b></dt> 
 
<dt><b>&quot;group&quot;</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; shuffle &lt;alltracks/group/off&gt;</dd>
</dl><h3>string Scan [readwrite]</h3>
<p>Indicates Player Scan setting.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;off&quot;</b></dt> 
 
<dt><b>&quot;alltracks&quot;</b></dt> 
 
<dt><b>&quot;group&quot;</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; scan &lt;alltracks/group/off&gt;</dd>
</dl><h3>string Status [readonly]</h3>
<p>Indicates Player Status setting.</p>
<p>Possible status:</p> <dl> 
<dt><b>&quot;playing&quot;</b></dt> 
 
<dt><b>&quot;stopped&quot;</b></dt> 
 
<dt><b>&quot;paused&quot;</b></dt> 
 
<dt><b>&quot;forward-seek&quot;</b></dt> 
 
<dt><b>&quot;reverse-seek&quot;</b></dt> 
 
<dt><b>&quot;error&quot;</b></dt> 

</dl><h3>uint32 Position [readonly]</h3>
<p>Playback position in milliseconds.</p>
<p>Changing the position may generate additional events that will be sent to the remote device. When position is 0 it means the track is starting and when it's greater than or equal to track's duration the track has ended.</p>
<p>Note that even if duration is not available in metadata it's possible to signal its end by setting position to the maximum uint32 value.</p> <h3>dict Track [readonly]</h3>
<p>Track metadata.</p>
<p>Possible values:</p> <dl> 
<dt><b>string Title</b></dt> 
<dd>Track title name</dd> 
<dt><b>string Artist</b></dt> 
<dd>Track artist name</dd> 
<dt><b>string Album</b></dt> 
<dd>Track album name</dd> 
<dt><b>string Genre</b></dt> 
<dd>Track genre name</dd> 
<dt><b>uint32 NumberOfTracks</b></dt> 
<dd>Number of tracks in total</dd> 
<dt><b>uint32 TrackNumber</b></dt> 
<dd>Track number</dd> 
<dt><b>uint32 Duration</b></dt> 
<dd>Track duration in milliseconds</dd> 
<dt><b>string ImgHandle</b></dt> 
<dd>[experimental] <p>Track image handle, available and valid only during the lifetime of an OBEX BIP connection to the ObexPort.</p> </dd>
</dl><h3>object Device [readonly]</h3>
<p>Device object path.</p> <h3>string Name [readonly]</h3>
<p>Player name.</p> <h3>string Type [readonly]</h3>
<p>Player type.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;Audio&quot;</b></dt> 
 
<dt><b>&quot;Video&quot;</b></dt> 
 
<dt><b>&quot;Audio Broadcasting&quot;</b></dt> 
 
<dt><b>&quot;Video Broadcasting&quot;</b></dt> 

</dl><h3>string Subtype [readonly]</h3>
<p>Player subtype.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;Audio Book&quot;</b></dt> 
 
<dt><b>&quot;Podcast&quot;</b></dt> 

</dl><h3>boolean Browsable [readonly]</h3>
<p>If present indicates the player can be browsed using MediaFolder interface.</p>
<p>Possible values:</p> <dl> 
<dt><b>True</b></dt> 
<dd>Supported and active</dd> 
<dt><b>False</b></dt> 
<dd>Supported but inactive</dd>
</dl><p>Note: If supported but inactive clients can enable it by using <b>org.bluez.MediaFolder(5)</b> interface but it might interfere in the playback of other players.</p> <h3>boolean Searchable [readonly]</h3>
<p>If present indicates the player can be searched using MediaFolder interface.</p>
<p>Possible values:</p> <dl> 
<dt><b>True</b></dt> 
<dd>Supported and active</dd> 
<dt><b>False</b></dt> 
<dd>Supported but inactive</dd>
</dl><p>Note: If supported but inactive clients can enable it by using <b>org.bluez.MediaFolder(5)</b> interface but it might interfere in the playback of other players.</p> <h3>object Playlist</h3>
<p>Playlist object path.</p> <h3>uint16 ObexPort [readonly, experimental]</h3>
<p>If present indicates the player can get cover art using BIP over OBEX on this PSM port.</p>
