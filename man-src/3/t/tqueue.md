---
title: "tqueue(3)"
name: "tqueue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tqueue/"
description: "transfer::copy::queue – Queued transfers"
---

<p>transfer::copy::queue – Queued transfers</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit ?1.0?</p><p>package require struct::queue ?1.4?</p><p>package require transfer::copy ?0.3?</p><p>package require transfer::copy::queue ?0.2?</p><p>transfer::copy::queue objectName outchannel ?options...?</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName busy</p><p>objectName pending</p><p>objectName put request</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides objects which serialize transfer requests for a single channel by means of a fifo queue. Accumulated requests are executed in order of entrance, with the first request reaching an idle object starting the execution in general. New requests can be added while the object is active and are defered until all requests entered before them have been completed successfully.</p>
<p>When a request causes a transfer error execution stops and all requests coming after it are not served. Currently this means that their completion callbacks are never triggered at all.</p>
<p><i>NOTE</i>: Not triggering the completion callbacks of the unserved requests after an error stops the queue object is something I am not fully sure that it makes sense. It forces the user of the queue to remember the callbacks as well and run them. Because otherwise everything in the system which depends on getting a notification about the status of a request will hang in the air. I am slowly convincing myself that it is more sensible to trigger the relevant completion callbacks with an error message about the queue abort, and 0 bytes transfered.</p>
<p>All transfer requests are of the form</p>
 <pre>	{type data options...}
</pre> <p>where <i>type</i> is in {<b>chan</b>, <b>string</b>}, and <i>data</i> specifies the information to transfer. For <b>chan</b> the data is the handle of the channel containing the actual information to transfer, whereas for <b>string</b> <i>data</i> contains directly the information to transfer. The <i>options</i> are a list of them and their values, and are the same as are accepted by the low-level copy operations of the package <b>transfer::copy</b>. Note how just prepending the request with <b>transfer::copy::do</b> and inserting a channel handle in between <i>data</i> and <i>options</i> easily transforms it from a pure data structure into a command whose evaluation will perform the request.</p> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>transfer::copy::queue</b> <i>objectName</i> <i>outchannel</i> ?<i>options</i>...?</dt> 
<dd>This command creates a new queue object for the management of the channel <i>outchannel</i>, with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The set of supported <i>options</i> is explained in section <b>Options</b>. <p>The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. The fully qualified name of the object command is returned as the result of the command.</p> </dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::transfer::copy::queue</b> command have the following general form:</p>
<dl> 
<dt><i>objectName</i> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object. Doing so while the object is busy will cause errors later on, when the currently executed request completes and tries to access the now missing data structures of the destroyed object.</dd> 
<dt><i>objectName</i> <b>busy</b></dt> 
<dd>This method returns a boolean value telling us if the object is currently serving a request (i.e. <i>busy</i>, value <b>True</b>), or not (i.e. <i>idle</i>, value <b>False</b>).</dd> 
<dt><i>objectName</i> <b>pending</b></dt> 
<dd>This method returns the number of requests currently waiting in the queue for their execution. A request currently served is not counted as waiting.</dd> 
<dt><i>objectName</i> <b>put</b> <i>request</i></dt> 
<dd>This method enters the transfer <i>request</i> into the object's queue of waiting requests. If the object is <i>idle</i> it will become <i>busy</i>, immediately servicing the request. Otherwise servicing the new request will be defered until all preceding requests have been served.</dd>
</dl> <h2>OPTIONS</h2>
<p>The only option known is <b>-on-status-change</b>. It is optional and defaults to the empty list, disabling the reporting of status changes. Otherwise its argument is a command prefix which is invoked whenever the internal status of the object changed. The callback is invoked with two additional arguments, the result of the methods <b>pending</b> and <b>busy</b>, in this order. This allows any user to easily know, for example, when the object has processed all outstanding requests.</p> <h2>USE</h2>
<p>A possible application of this package and class is within a HTTP 1.1 server, managing the results waiting for transfer to the client.</p>
<p>It should be noted that in this application the system also needs an additional data structure which keeps track of outstanding results as they may come back in a different order than the requests from the client, and releases them to the actual queue in the proper order.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>transfer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel, copy, queue, transfer</p> <h2>CATEGORY</h2>
<p>Transfer module</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
