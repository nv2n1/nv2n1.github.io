---
title: "org.bluez.ProfileManager(5)"
name: "org-bluez-profilemanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-profilemanager/"
description: "org.bluez.ProfileManager – BlueZ D-Bus ProfileManager API documentation"
---

<p>org.bluez.ProfileManager - BlueZ D-Bus ProfileManager API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.ProfileManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez</dd>
</dl><h3>Methods</h3> <h3>void RegisterProfile(object profile, string uuid, dict options)</h3>
<p>Registers profile agent.</p>
<p>The object path defines the path of the profile that will be called when there is a connection and must implement <b>org.bluez.Profile(5)</b> interface.</p>
<p>If an application disconnects from the bus all its registered profiles will be removed.</p>
<p>Possible uuid values:</p> <dl> 
<dt><b>&quot;0000111f-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>HFP AG, default profile Version is 1.7, profile Features is 0b001001 and RFCOMM channel is 13. Authentication is required.</dd> 
<dt><b>&quot;0000111e-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>HFP HS, default profile Version is 1.7, profile Features is 0b000000 and RFCOMM channel is 7. Authentication is required.</dd> 
<dt><b>&quot;00001112-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>HSP AG, default profile Version is 1.2, RFCOMM channel is 12 and Authentication is required. Does not support any Features, option is ignored.</dd> 
<dt><b>&quot;00001108-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>HSP HS, default profile Version is 1.2, profile Features is 0b0 and RFCOMM channel is 6. Authentication is required. <p>Features is one bit value, specify capability of Remote Audio Volume Control (by default turned off).</p> </dd> 
<dt><b>&quot;&lt;vendor UUID&gt;&quot;</b></dt> 
<dd>Vendor defined UUID, no defaults, must set options.</dd>
</dl><p>Possible options values:</p> <dl> 
<dt><b>string Name</b></dt> 
<dd>Human readable name for the profile</dd> 
<dt><b>string Service</b></dt> 
<dd>The primary service class UUID (if different from the actual profile UUID).</dd> 
<dt><b>string Role</b></dt> 
<dd>For asymmetric profiles that do not have UUIDs available to uniquely identify each side this parameter allows specifying the precise local role. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;client&quot;</b></dt> 
 
<dt><b>&quot;server&quot;</b></dt> 

</dl>
<dl> 
<dt><b>uint16 Channel</b></dt> 
<dd>RFCOMM channel number that is used for client and server UUIDs. <p>If applicable it will be used in the SDP record as well.</p> </dd> 
<dt><b>uint16 PSM</b></dt> 
<dd>PSM number that is used for client and server UUIDs. <p>If applicable it will be used in the SDP record as well.</p> </dd> 
<dt><b>boolean RequireAuthentication</b></dt> 
<dd>Pairing is required before connections will be established. <p>No devices will be connected if not paired.</p> </dd> 
<dt><b>boolean RequireAuthorization</b></dt> 
<dd>Request authorization before any connection will be established.</dd> 
<dt><b>boolean AutoConnect</b></dt> 
<dd>In case of a client UUID this will force connection of the RFCOMM or L2CAP channels when a remote device is connected.</dd> 
<dt><b>string ServiceRecord</b></dt> 
<dd>Provide a manual SDP record.</dd> 
<dt><b>uint16 Version</b></dt> 
<dd>Profile version (for SDP record)</dd> 
<dt><b>uint16 Features</b></dt> 
<dd>Profile features (for SDP record)</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 

</dl><h3>void UnregisterProfile(object profile)</h3>
<p>Unregisters profile object that has been previously registered using <b>RegisterProfile</b>.</p>
<p>The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl>
