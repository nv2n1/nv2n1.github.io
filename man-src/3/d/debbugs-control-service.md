---
title: "Debbugs::Control::Service(3)"
name: "debbugs-control-service"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-control-service/"
description: "Debbugs::Control::Service – Handles the modification parts of scripts/service by calling Debbugs::Control"
---

<p>Debbugs::Control::Service -- Handles the modification parts of scripts/service by calling Debbugs::Control</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Control::Service;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the code to implement the grammar of control@. It is abstracted here so that it can be called from process at submit time.</p>
<p>All of the public functions take the following options:</p>
<dl> 
<dt>debug -- scalar reference to which debbuging information is appended</dt> 
 
<dt>transcript -- scalar reference to which transcript information is appended</dt> 
 
<dt>affected_bugs -- hashref which is updated with bugs affected by this function</dt> 

</dl>
<p>Functions which should (probably) append to the .log file take the following options:</p>
<dl> 
<dt>requester -- Email address of the individual who requested the change</dt> 
 
<dt>request_addr -- Address to which the request was sent</dt> 
 
<dt>request_nn -- Name of queue file which caused this request</dt> 
 
<dt>request_msgid -- Message id of message which caused this request</dt> 
 
<dt>location -- Optional location; currently ignored but may be supported in the future for updating archived bugs upon archival</dt> 
 
<dt>message -- The original message which caused the action to be taken</dt> 
 
<dt>append_log -- Whether or not to append information to the log.</dt> 

</dl>
<p><b>append_log</b> (for most functions) is a special option. When set to false, no appending to the log is done at all. When it is not present, the above information is faked, and appended to the log file. When it is true, the above options must be present, and their values are used.</p>
