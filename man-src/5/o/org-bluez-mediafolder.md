---
title: "org.bluez.MediaFolder(5)"
name: "org-bluez-mediafolder"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediafolder/"
description: "org.bluez.MediaFolder – BlueZ D-Bus MediaFolder API documentation"
---

<p>org.bluez.MediaFolder - BlueZ D-Bus MediaFolder API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name (Target role) org.bluez (Controller role)</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaFolder1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable (Target role) [variable prefix]/{hci0,hci1,...}/dev_{BDRADDR}/player# (Controller role)</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-player(1)</b></dd>
</dl><h3>Methods</h3> <h3>object Search(string value, dict filter)</h3>
<p>Return a folder object containing the search result.</p>
<p>To list the items found use the folder object returned and pass to <b>ChangeFolder</b>.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; search &lt;string&gt;</dd>
</dl><h3>array{objects, properties} ListItems(dict filter)</h3>
<p>Return a list of items found</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; list-items [start] [end]</dd>
</dl><h3>void ChangeFolder(object folder)</h3>
<p>Change current folder.</p>
<p>Note: By changing folder the items of previous folder might be destroyed and have to be listed again, the exception is NowPlaying folder which should be always present while the player is active.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[player] &gt; change-folder &lt;item&gt;</dd>
</dl><h3>Properties</h3> <h3>uint32 NumberOfItems [readonly]</h3>
<p>Number of items in the folder</p> <h3>string Name [readonly]</h3>
<p>Folder name:</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;/Filesystem/...&quot;</b></dt> 
<dd>Filesystem scope</dd> 
<dt><b>&quot;/NowPlaying/...&quot;</b></dt> 
<dd>NowPlaying scope</dd>
</dl><p>Note: /NowPlaying folder might not be listed if player is stopped, folders created by Search are virtual so once another Search is perform or the folder is changed using ChangeFolder it will no longer be listed.</p> <h3>Filters</h3> <dl> 
<dt><b>uint32 Start</b></dt> 
<dd>Offset of the first item. <p>Default value: 0</p> </dd> 
<dt><b>uint32 End</b></dt> 
<dd>Offset of the last item. <p>Default value: NumbeOfItems</p> </dd> 
<dt><b>array{string} Attributes</b></dt> 
<dd>Item properties that should be included in the list. <p>Possible Values:</p> </dd>
</dl> <p>&quot;title&quot;, &quot;artist&quot;, &quot;album&quot;, &quot;genre&quot;, &quot;number-of-tracks&quot;, &quot;number&quot;, &quot;duration&quot;</p><p>Default Value: All</p>
