---
title: "org.bluez.obex.MessageAccess(5)"
name: "org-bluez-obex-messageaccess"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-messageaccess/"
description: "org.bluez.obex.MessageAccess – BlueZ D-Bus OBEX MessageAccess API documentation"
---

<p>org.bluez.obex.MessageAccess - BlueZ D-Bus OBEX MessageAccess API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.MessageAccess1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>void SetFolder(string name)</h3>
<p>Set working directory for current session.</p>
<p>Possible name:</p> <p>Directory name or '..[/dir]'.</p><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>array{dict} ListFolders(dict filter)</h3>
<p>Returns a dictionary containing information about the current folder content.</p>
<p>Possible filter:</p> <dl> 
<dt><b>uint16 Offset (default 0)</b></dt> 
<dd>Offset of the first item.</dd> 
<dt><b>uint16 MaxCount (default 1024)</b></dt> 
<dd>Maximum number of items.</dd>
</dl><p>Possible return:</p> <dl> 
<dt><b>string Name</b></dt> 
<dd>Folder name</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>array{string} ListFilterFields()</h3>
<p>Return all available fields that can be used in <b>Fields</b> filter.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;subject&quot;</b></dt> 
 
<dt><b>&quot;timestamp&quot;</b></dt> 
 
<dt><b>&quot;sender&quot;</b></dt> 
 
<dt><b>&quot;sender-address&quot;</b></dt> 
 
<dt><b>&quot;recipient&quot;</b></dt> 
 
<dt><b>&quot;recipient-address&quot;</b></dt> 
 
<dt><b>&quot;type&quot;</b></dt> 
 
<dt><b>&quot;size&quot;</b></dt> 
 
<dt><b>&quot;status&quot;</b></dt> 
 
<dt><b>&quot;text&quot;</b></dt> 
 
<dt><b>&quot;attachment&quot;</b></dt> 
 
<dt><b>&quot;priority&quot;</b></dt> 
 
<dt><b>&quot;read&quot;</b></dt> 
 
<dt><b>&quot;sent&quot;</b></dt> 
 
<dt><b>&quot;protected&quot;</b></dt> 
 
<dt><b>&quot;replyto&quot;</b></dt> 

</dl><p>Possible errors: None</p> <h3>array{object, dict} ListMessages(string folder, dict filter)</h3>
<p>Returns an array containing the messages objects found in the given subfolder of the current folder, or in the current folder if folder is empty.</p>
<p>Possible Filters:</p> <dl> 
<dt><b>uint16 Offset (default 0)</b></dt> 
<dd>Offset of the first item.</dd>
</dl><p>uint16 MaxCount (default 1024):</p> <p>Maximum number of items.</p><dl> 
<dt><b>byte SubjectLength (default 256)</b></dt> 
<dd>Maximum length of the Subject property in the message.</dd> 
<dt><b>array{string} Fields</b></dt> 
<dd>Message fields, default is all values. <p>See <b>ListFilterFields()</b> for possible values.</p> </dd> 
<dt><b>array{string} Types</b></dt> 
<dd>Filter messages by type. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;sms&quot;</b></dt> 
 
<dt><b>&quot;email&quot;</b></dt> 
 
<dt><b>&quot;mms&quot;</b></dt> 

</dl>
<dl> 
<dt><b>string PeriodBegin</b></dt> 
<dd>Filter messages by starting period. <p>Possible values:</p> </dd>
</dl> <p>Date in &quot;YYYYMMDDTHHMMSS&quot; format.</p><dl> 
<dt><b>string PeriodEnd</b></dt> 
<dd>Filter messages by ending period. <p>Possible values:</p> </dd>
</dl> <p>Date in &quot;YYYYMMDDTHHMMSS&quot; format.</p><dl> 
<dt><b>boolean Read</b></dt> 
<dd>Filter messages by read flag. <p>Possible values:</p> </dd>
</dl> <p>True for read or False for unread</p><dl> 
<dt><b>string Recipient</b></dt> 
<dd>Filter messages by recipient address.</dd> 
<dt><b>string Sender</b></dt> 
<dd>Filter messages by sender address.</dd> 
<dt><b>boolean Priority</b></dt> 
<dd>Filter messages by priority flag. <p>Possible values:</p> </dd>
</dl> <p>True for high priority or False for non-high priority.</p><p>Each message is represented by an object path, which implements <b>org.bluez.obex.Message(5)</b> interface, followed by a dictionary of its properties.</p> <h3>void UpdateInbox(void)</h3>
<p>Requests remote to update its inbox.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict PushMessage(string sourcefile, string folder, dict args)</h3>
<p>Transfers a message (in bMessage format) to the remote device.</p>
<p>The message is transferred either to the given subfolder of the current folder, or to the current folder if folder is empty.</p>
<p>Possible args: Transparent, Retry, Charset</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>Properties</h3> <h3>array{string} SupportedTypes [readonly]</h3>
<p>List of supported message types.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;EMAIL&quot;</b></dt> 
<dd>Email messages.</dd> 
<dt><b>&quot;SMS_GSM&quot;</b></dt> 
<dd>GSM short messages.</dd> 
<dt><b>&quot;SMS_CDMA&quot;</b></dt> 
<dd>CDMA short messages.</dd> 
<dt><b>&quot;MMS&quot;</b></dt> 
<dd>MMS messages.</dd> 
<dt><b>&quot;IM&quot;</b></dt> 
<dd>Instant messaging.</dd>
</dl>
