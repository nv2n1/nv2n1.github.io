---
title: "org.bluez.Call(5)"
name: "org-bluez-call"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-call/"
description: "org.bluez.Call1 – BlueZ D-Bus Telephony Call API documentation"
---

<p>org.bluez.Call1 - BlueZ D-Bus Telephony Call API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Call1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/telephony#/call#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-telephony(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Answer()</h3>
<p>Answers an incoming call. Only valid if the state of the call is &quot;incoming&quot;.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; telephony.answer &lt;call&gt;</dd>
</dl><h3>void Hangup()</h3>
<p>Hangs up the call.</p>
<p>For an incoming call, the call is hung up using ATH or equivalent. For a waiting call, the remote party is notified by using the User Determined User Busy (UDUB) condition. This is generally implemented using CHLD=0.</p>
<p>Please note that the GSM specification does not allow the release of a held call when a waiting call exists. This is because 27.007 allows CHLD=1X to operate only on active calls. Hence a held call cannot be hung up without affecting the state of the incoming call (e.g. using other CHLD alternatives). Most manufacturers provide vendor extensions that do allow the state of the held call to be modified using CHLD=1X or equivalent. It should be noted that Bluetooth HFP specifies the classic 27.007 behavior and does not allow CHLD=1X to modify the state of held calls.</p>
<p>Based on the discussion above, it should also be noted that releasing a particular party of a held multiparty call might not be possible on some implementations. It is recommended for the applications to structure their UI accordingly.</p>
<p>NOTE: Releasing active calls does not produce side-effects. That is the state of held or waiting calls is not affected. As an exception, in the case where a single active call and a waiting call are present, releasing the active call will result in the waiting call transitioning to the 'incoming' state.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; telephony.hangup &lt;call&gt;</dd>
</dl><h3>Properties</h3> <h3>string LineIdentification [readonly]</h3>
<p>Contains the Line Identification information returned by the network, if present. For incoming calls this is effectively the CLIP. For outgoing calls this attribute will hold the dialed number, or the COLP if received by the audio gateway.</p>
<p>Please note that COLP may be different from the dialed number. A special &quot;withheld&quot; value means the remote party refused to provide caller ID and the &quot;override category&quot; option was not provisioned for the current subscriber.</p> <h3>string IncomingLine [readonly, optional]</h3>
<p>Contains the Called Line Identification information returned by the network. This is only available for incoming calls and indicates the local subscriber number which was dialed by the remote party. This is useful for subscribers which have a multiple line service with their network provider and would like to know what line the call is coming in on.</p> <h3>string Name [readonly]</h3>
<p>Contains the Name Identification information returned by the network, if present.</p> <h3>boolean Multiparty [readonly]</h3>
<p>Contains the indication if the call is part of a multiparty call or not.</p>
<p>Notifications if a call becomes part or leaves a multiparty call are sent.</p> <h3>string State [readonly]</h3>
<p>Contains the state of the current call.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;active&quot;</b></dt> 
<dd>The call is active</dd> 
<dt><b>&quot;held&quot;</b></dt> 
<dd>The call is on hold</dd> 
<dt><b>&quot;dialing&quot;</b></dt> 
<dd>The call is being dialed</dd> 
<dt><b>&quot;alerting&quot;</b></dt> 
<dd>The remote party is being alerted</dd> 
<dt><b>&quot;incoming&quot;</b></dt> 
<dd>Incoming call in progress</dd> 
<dt><b>&quot;waiting&quot;</b></dt> 
<dd>Call is waiting</dd> 
<dt><b>&quot;response_and_hold&quot;</b></dt> 
<dd>Incoming call has been set on hold</dd> 
<dt><b>&quot;disconnected&quot;</b></dt> 
<dd>No further use of this object is allowed, it will be destroyed shortly</dd>
</dl>
