---
title: "org.bluez.MediaItem(5)"
name: "org-bluez-mediaitem"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediaitem/"
description: "org.bluez.MediaItem – BlueZ D-Bus MediaItem API documentation"
---

<p>org.bluez.MediaItem - BlueZ D-Bus MediaItem API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name (Target role) org.bluez (Controller role)</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaItem1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable (Target role) [variable prefix]/{hci0,hci1,...}/dev_{BDRADDR}/player#/item# (Controller role)</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-player(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Play()</h3>
<p>Play item</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; play [item]</dd>
</dl><h3>void AddtoNowPlaying()</h3>
<p>Add item to now playing list</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; queue &lt;item&gt;</dd>
</dl><h3>Properties</h3> <h3>object Player [readonly]</h3>
<p>Player object path the item belongs to</p> <h3>string Name [readonly]</h3>
<p>Item displayable name</p> <h3>string Type [readonly]</h3>
<p>Item type</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;video&quot;</b></dt> 
 
<dt><b>&quot;audio&quot;</b></dt> 
 
<dt><b>&quot;folder&quot;</b></dt> 

</dl><h3>string FolderType [readonly, optional]</h3>
<p>Folder type.</p>
<p>Available if property Type is &quot;Folder&quot;</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;mixed&quot;</b></dt> 
 
<dt><b>&quot;titles&quot;</b></dt> 
 
<dt><b>&quot;albums&quot;</b></dt> 
 
<dt><b>&quot;artists&quot;</b></dt> 

</dl><h3>boolean Playable [readonly, optional]</h3>
<p>Indicates if the item can be played</p>
<p>Available if property Type is &quot;folder&quot;</p> <h3>dict Metadata [readonly]</h3>
<p>Item metadata.</p>
<p>Possible values:</p> <dl> 
<dt><b>string Title</b></dt> 
<dd>Item title name <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>string Artist</b></dt> 
<dd>Item artist name <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>string Album</b></dt> 
<dd>Item album name <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>string Genre</b></dt> 
<dd>Item genre name <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>uint32 NumberOfTracks</b></dt> 
<dd>Item album number of tracks in total <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>uint32 Number</b></dt> 
<dd>Item album number <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd> 
<dt><b>uint32 Duration</b></dt> 
<dd>Item duration in milliseconds <p>Available if property Type is &quot;audio&quot; or &quot;video&quot;</p> </dd>
</dl>
