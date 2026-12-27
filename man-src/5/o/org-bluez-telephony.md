---
title: "org.bluez.Telephony(5)"
name: "org-bluez-telephony"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-telephony/"
description: "org.bluez.Telephony1 – BlueZ D-Bus Telephony Audio Gateway API documentation"
---

<p>org.bluez.Telephony1 - BlueZ D-Bus Telephony Audio Gateway API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Telephony1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/telephony#</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl-telephony/">bluetoothctl-telephony</a>(1)</b></dd>
</dl><h3>Methods</h3> <h3>object Dial(string uri)</h3>
<p>The uri is comprised of the URI scheme followed by the Caller ID (this could be a telephone number or username), separated by a colon.</p>
<p>Examples of common URI schemes can be found in Internet Assigned Numbers Authority (IANA) URI Schemes: &lt;https://iana.org/assignments/uri-schemes/uri-schemes.xhtml&gt;</p>
<p>This initiates a new outgoing call. Returns the object path to the newly created call.</p>
<p>For HFP the URI is &quot;tel:&quot; followed by the telephone number.</p>
<p>The telephone number must be a string containing the following characters: <i>[0-9+*#,ABCD]{1,80}</i> The character set can contain numbers, <i>+</i>, <i>*</i>, <i>#</i>, <i>,</i> and the letters <i>A</i> to <i>D</i>. Besides this sanity checking no further number validation is performed. It is assumed that the gateway and/or the network will perform further validation.</p>
<p>If telephone number is an empty string, it will try to call last dialed number.</p>
<p>NOTE: If an active call (single or multiparty) exists, then it is automatically put on hold if the dial procedure is successful.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidState</b></dt> 
 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; telephony.dial &lt;number&gt; [telephony]</dd>
</dl><h3>void SwapCalls()</h3>
<p>Swaps Active and Held calls. The effect of this is that all calls (0 or more including calls in a multi-party conversation) that were Active are now Held, and all calls (0 or more) that were Held are now Active.</p>
<p>GSM specification does not allow calls to be swapped in the case where Held, Active and Waiting calls exist. Some modems implement this anyway, thus it is manufacturer specific whether this method will succeed in the case of Held, Active and Waiting calls.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void ReleaseAndAnswer()</h3>
<p>Releases currently active call (0 or more) and answers the currently waiting call. Please note that if the current call is a multiparty call, then all parties in the multi-party call will be released.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void ReleaseAndSwap()</h3>
<p>Releases currently active call (0 or more) and activates any currently held calls. Please note that if the current call is a multiparty call, then all parties in the multi-party call will be released.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void HoldAndAnswer()</h3>
<p>Puts the current call (including multi-party calls) on hold and answers the currently waiting call. Calling this function when a user already has a both Active and Held calls is invalid, since in GSM a user can have only a single Held call at a time.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void HangupAll()</h3>
<p>Releases all calls except waiting calls. This includes multiparty calls.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; telephony.hangup-all [telephony]</dd>
</dl><h3>void HangupActive()</h3>
<p>Releases active calls. This includes multiparty active calls.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void HangupHeld()</h3>
<p>Releases held calls except waiting calls. This includes multiparty held calls.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>array{object} CreateMultiparty()</h3>
<p>Joins active and held calls together into a multi-party call. If one of the calls is already a multi-party call, then the other call is added to the multiparty conversation. Returns the new list of calls participating in the multiparty call.</p>
<p>There can only be one subscriber controlled multi-party call according to the GSM specification.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.Failed</p> <h3>void SendTones(string tones)</h3>
<p>Sends the DTMF tones to the network. The tones have a fixed duration. Tones can be one of: '0' - '9', '*', '#', 'A', 'B', 'C', 'D'. The last four are typically not used in normal circumstances.</p>
<p>Possible Errors: :org.bluez.Error.InvalidState :org.bluez.Error.InvalidArgs :org.bluez.Error.Failed</p> <h3>Properties</h3> <h3>string UUID [readonly]</h3>
<p>UUID of the profile which the Telephony Audio Gateway is for.</p> <h3>array{string} SupportedURISchemes [readonly]</h3>
<p>Contains the list of supported URI schemes.</p> <h3>string State [readonly]</h3>
<p>Contains the state of the current connection.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;connecting&quot;</b></dt> 
<dd>RFComm connection in progress</dd> 
<dt><b>&quot;slc_connecting&quot;</b></dt> 
<dd>Service Level Connection in progress</dd> 
<dt><b>&quot;connected&quot;</b></dt> 
<dd>RFComm and Service Level Connection are connected</dd> 
<dt><b>&quot;disconnecting&quot;</b></dt> 
<dd>No further use of this object is allowed, it will be destroyed shortly</dd>
</dl><h3>boolean Service [readonly]</h3>
<p>Network service availability.</p> <h3>byte Signal [readonly]</h3>
<p>Network level signal from 0 to 5.</p> <h3>boolean Roaming [readonly]</h3>
<p>Network roaming usage.</p> <h3>byte BattChg [readonly]</h3>
<p>Battery level from 0 to 5.</p> <h3>string OperatorName [readonly, optional]</h3>
<p>Operator name</p> <h3>boolean InbandRingtone [readonly]</h3>
<p>In-band Ringtone availability.</p>
