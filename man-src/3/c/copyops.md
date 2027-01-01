---
title: "copyops(3)"
name: "copyops"
section: "3"
letter: "c"
url: "/docs/linux/man/3-copyops/"
description: "transfer::copy – Data transfer foundation"
---

<p>transfer::copy – Data transfer foundation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require transfer::copy ?0.3?</p><p>transfer::copy::do chan|string data outchannel ?options...?</p><p>transfer::copy::chan channel outchannel ?options...?</p><p>transfer::copy::string string outchannel ?options...?</p><p>transfer::copy::doChan channel outchannel optvar</p><p>transfer::copy::doString string outchannel optvar</p><p>transfer::copy::options outchannel optionlist optvar</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a number of commands for the asynchronous of information contained in either a string or channel. The main point of this package is that the commands here provide a nicer callback API than the builtin command <b>fcopy</b>, making the use of these facilities simpler than the builtin.</p> <h2>API</h2>
<dl> 
<dt><b>transfer::copy::do</b> <b>chan</b>|<b>string</b> <i>data</i> <i>outchannel</i> ?<i>options</i>...?</dt> 
<dd>This command transfers the information in <i>data</i> to the <i>outchannel</i>, according to the <i>options</i>. The type of the information in <i>data</i> is determined by the first argument. <p>The options available to this command are the same as are available to the command <b>transfer::copy::options</b>, and explained there.</p> </dd>
</dl> <dl> 
<dt><b>chan</b></dt> 
<dd>The argument <i>data</i> contains the handle of a channel and the actual infomration to transfer is read from that channel.</dd> 
<dt><b>string</b></dt> 
<dd>The argument <i>data</i> contains a string and this is the information to be transfered.</dd>
</dl> <dl> 
<dt><b>transfer::copy::chan</b> <i>channel</i> <i>outchannel</i> ?<i>options</i>...?</dt> 
<dd>This command is a shorter and more direct form for the command <b>transfer::copy::do chan</b>.</dd> 
<dt><b>transfer::copy::string</b> <i>string</i> <i>outchannel</i> ?<i>options</i>...?</dt> 
<dd>This command is a shorter and more direct form for the command <b>transfer::copy::do string</b>.</dd> 
<dt><b>transfer::copy::doChan</b> <i>channel</i> <i>outchannel</i> <i>optvar</i></dt> 
<dd>This command is an alternate form of <b>transfer::copy::chan</b> which reads its options out of the array variable named by <i>optvar</i> instead of from a variable length argument list.</dd> 
<dt><b>transfer::copy::doString</b> <i>string</i> <i>outchannel</i> <i>optvar</i></dt> 
<dd>This command is an alternate form of <b>transfer::copy::string</b> which reads its options out of the array variable named by <i>optvar</i> instead of from a variable length argument list.</dd> 
<dt><b>transfer::copy::options</b> <i>outchannel</i> <i>optionlist</i> <i>optvar</i></dt> 
<dd>This command is the option processor used by all the commands above which read their options from a variable length argument list. It first reads default settings from the channel handle <i>outchannel</i>, then processes the list of options in <i>optionlist</i>, at last stores the results in the array variable named by <i>optvar</i>. The contents of that variable are in a format which is directly understood by all the commands above which read their options out of an array variable. <p>The recognized options are:</p> </dd>
</dl> <dl> 
<dt><b>-blocksize</b> <i>int</i></dt> 
<dd>This option specifies the size of the chunks to transfer in one operation. It is optional and defaults to the value of <b>-buffersize</b> as configured for the output channel. <p>If specified its value has to be an integer number greater than zero.</p> </dd> 
<dt><b>-command</b> <i>commandprefix</i></dt> 
<dd>This option specifies the completion callback of the operation. This option has to be specified. An error will be thrown if it is not, or if the empty list was specified as argument to it. <p>Its value has to be a command prefix, i.e. a list whose first word is the command to execute, followed by words containing fixed arguments. When the callback is invoked one or two additional arguments are appended to the prefix. The first argument is the number of bytes which were transfered. The optional second argument is an error message and added if and only if an error occured during the the transfer.</p> </dd> 
<dt><b>-progress</b> <i>commandprefix</i></dt> 
<dd>This option specifies the progress callback of the operation. It is optional and defaults to the empty list. This last possibility signals that no feedback was asked for and disabled it. <p>Its value has to be a command prefix, see above, <b>-command</b> for a more detailed explanation. When the callback is invoked a single additional arguments is appended to the prefix. This argument is the number of bytes which were transfered so far.</p> </dd> 
<dt><b>-size</b> <i>int</i></dt> 
<dd>This option specifies the number of bytes to read from the input data and transfer. It is optional and defaults to &quot;Transfer everything&quot;. Its value has to be an integer number and any value less than zero has the same meaning, i.e. to transfer all available data. Any other value is the amount of bytes to transfer. <p>All transfer commands will throw error an when their user tries to transfer more data than is available in the input. This happens immediately, before the transfer is actually started, should the input be a string. Otherwise the, i.e. for a channel as input, the error is thrown the moment the underflow condition is actually detected.</p> </dd> 
<dt><b>-encoding</b> <i>encodingname</i></dt> 
 
<dt><b>-eofchar</b> <i>eofspec</i></dt> 
 
<dt><b>-translation</b> <i>transspec</i></dt> 
<dd>These options are the same as are recognized by the builtin command <b>fconfigure</b> and provide the settings for the output channel which are to be active during the transfer, and only then. I.e. the settings of the output channel before the transfer are saved, and restored at the end of a transfer, regardless of its success or failure. None of these options are required, and they default to the settings of the output channel if not specified.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>transfer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel, copy, transfer</p> <h2>CATEGORY</h2>
<p>Transfer module</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
