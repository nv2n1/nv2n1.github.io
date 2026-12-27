---
title: "org.bluez.obex.Message(5)"
name: "org-bluez-obex-message"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-message/"
description: "org.bluez.obex.Message – BlueZ D-Bus OBEX Message API documentation"
---

<p>org.bluez.obex.Message - BlueZ D-Bus OBEX Message API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Message1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]/message{#}</dd>
</dl><h3>Methods</h3> <h3>object, dict Get(string targetfile, boolean attachment)</h3>
<p>Download message and store it in the target file.</p>
<p>If an empty target file is given, a temporary file will be automatically generated.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>Properties</h3> <h3>string Folder [readonly]</h3>
<p>Folder which the message belongs to</p> <h3>string Subject [readonly]</h3>
<p>Message subject</p> <h3>string Timestamp [readonly]</h3>
<p>Message timestamp</p> <h3>string Sender [readonly]</h3>
<p>Message sender name</p> <h3>string SenderAddress [readonly]</h3>
<p>Message sender address</p> <h3>string ReplyTo [readonly]</h3>
<p>Message Reply-To address</p> <h3>string Recipient [readonly]</h3>
<p>Message recipient name</p> <h3>string RecipientAddress [readonly]</h3>
<p>Message recipient address</p> <h3>string Type [readonly]</h3>
<p>Message type</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;email&quot;</b></dt> 
 
<dt><b>&quot;sms-gsm&quot;</b></dt> 
 
<dt><b>&quot;sms-cdma&quot;</b></dt> 
 
<dt><b>&quot;mms&quot;</b></dt> 

</dl><h3>uint64 Size [readonly]</h3>
<p>Message size in bytes</p> <h3>string Status [readonly]</h3>
<p>Message reception status</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;complete&quot;</b></dt> 
 
<dt><b>&quot;fractioned&quot;</b></dt> 
 
<dt><b>&quot;notification&quot;</b></dt> 

</dl><h3>boolean Priority [readonly]</h3>
<p>Message priority flag</p> <h3>boolean Read [read/write]</h3>
<p>Message read flag</p> <h3>boolean Deleted [writeonly]</h3>
<p>Message deleted flag</p> <h3>boolean Sent [readonly]</h3>
<p>Message sent flag</p> <h3>boolean Protected [readonly]</h3>
<p>Message protected flag</p> <h3>string DeliveryStatus [readonly] [optional]</h3>
<p>Message delivery status</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;delivered&quot;</b></dt> 
 
<dt><b>&quot;sent&quot;</b></dt> 
 
<dt><b>&quot;unknown&quot;</b></dt> 

</dl><h3>uint64 ConversationId [readonly] [required]</h3>
<p>Message conversation id sent by Server which servers as Unique identification of the conversation.</p> <h3>string ConversationName [readonly] [optional]</h3>
<p>Human readable name of the conversation</p> <h3>string Direction [readonly] [required]</h3>
<p>Indicate the direction of the message</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;incoming&quot;</b></dt> 
 
<dt><b>&quot;outgoing&quot;</b></dt> 
 
<dt><b>&quot;outgoingdraft&quot;</b></dt> 
 
<dt><b>&quot;outgoingpending&quot;</b></dt> 

</dl><h3>string AttachmentMimeTypes [readonly] [optional]</h3>
<p>MIME type of the attachment</p>
