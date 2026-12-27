---
title: "org.bluez.obex.Transfer(5)"
name: "org-bluez-obex-transfer"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-transfer/"
description: "org.bluez.obex.Transfer – BlueZ D-Bus OBEX Transfer API documentation"
---

<p>org.bluez.obex.Transfer - BlueZ D-Bus OBEX Transfer API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Transfer1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]/transfer{#}</dd>
</dl><h3>Methods</h3> <h3>void Cancel()</h3>
<p>Cancels the current transference.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.obex.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void Suspend()</h3>
<p>Suspends transference.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.obex.Error.NotInProgress</b></dt> 
<dd>If transfer is still in with <b>Status</b> <b>&quot;queued&quot;</b>.</dd>
</dl><h3>void Resume()</h3>
<p>Resumes transference previously suspended with use of <b>Suspend()</b> method.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.obex.Error.NotInProgress</b></dt> 
<dd>If transfer is still in with <b>Status</b> <b>&quot;queued&quot;</b>.</dd>
</dl><h3>Properties</h3> <h3>string Status [readonly]</h3>
<p>Indicates the current status of the transfer.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;queued&quot;</b></dt> 
 
<dt><b>&quot;active&quot;</b></dt> 
 
<dt><b>&quot;suspended&quot;</b></dt> 
 
<dt><b>&quot;complete&quot;</b></dt> 
 
<dt><b>&quot;error&quot;</b></dt> 

</dl>
<h3>object Session [readonly]</h3>
<p>The object path of the session the transfer belongs to.</p> <h3>string Name [readonly, optional]</h3>
<p>Name of the object being transferred.</p>
<p>Either Name or Type or both will be present.</p> <h3>string Type [readonly, optional]</h3>
<p>Type of the object transferred being transferred.</p>
<p>Either Name or Type or both will be present.</p> <h3>uint64 Time [readonly, optional]</h3>
<p>Time of the object being transferred if this is provided by the remote party.</p> <h3>uint64 Size [readonly, optional]</h3>
<p>Size of the object being transferred.</p>
<p>If the size is unknown, then this property will not be present.</p> <h3>uint64 Transferred [readonly, optional]</h3>
<p>Number of bytes transferred.</p>
<p>For transfers with <b>Status</b> set to <b>&quot;queued&quot;</b>, this value will not be present.</p> <h3>string Filename [readonly, optional]</h3>
<p>Complete name of the file being received or sent.</p>
<p>For incoming object push transaction, this will be the proposed default location and name. It can be overwritten by the <b>AuthorizePush()</b> in <b>org.bluez.obex.Agent(5)</b> and will be then updated accordingly.</p>
