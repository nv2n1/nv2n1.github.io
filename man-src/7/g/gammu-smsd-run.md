---
title: "gammu-smsd-run(7)"
name: "gammu-smsd-run"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-run/"
description: "gammu-smsd-run – documentation for RunOnReceive directive"
---

<p>gammu-smsd-run – documentation for RunOnReceive directive</p> <h2>DESCRIPTION</h2>
<p>Gammu SMSD can be configured by <b>RunOnReceive</b> directive (see SMSD Configuration File for details) to run defined program after receiving every message. It can receive single message or more messages, which are parts of one multipart message.</p>
<p>This parameter is executed through shell, so you might need to escape some special characters and you can include any number of parameters. Additionally parameters with identifiers of received messages are appended to the command line. The identifiers depend on used service backend, typically it is ID of inserted row for database backends or file name for file based backends.</p>
<p>Gammu SMSD waits for the script to terminate. If you make some time consuming there, it will make SMSD not receive new messages. However to limit breakage from this situation, the waiting time is limited to two minutes. After this time SMSD will continue in normal operation and might execute your script again.</p>
<p><b>Note:</b></p> <p>All input and output file descriptors are closed when this program is invoked, so you have to ensure to open files on your own.</p><h2>ENVIRONMENT</h2>
<p>Added in version 1.28.0.</p>

<p>Program is executed with environment which contains lot of information about the message. You can use it together with NULL service (see Null Backend) to implement completely own processing of messages.</p> <h3>Global variables</h3> <dl> 
<dt><b>SMS_MESSAGES</b></dt> 
<dd>Number of physical messages received.</dd>
</dl><dl> 
<dt><b>DECODED_PARTS</b></dt> 
<dd>Number of decoded message parts.</dd>
</dl><dl> 
<dt><b>PHONE_ID</b></dt> 
<dd>Added in version 1.38.2.  <p>Value of <b>PhoneID</b>. Useful when running multiple instances (see Multiple modems). This variable is available to all <b>RunOn</b> directives, including calls which do not provide message details.</p> </dd>
</dl><h3>Per message variables</h3>
<p>The variables further described as <b>SMS_1_...</b> are generated for each physical message, where 1 is replaced by current number of message.</p> <dl> 
<dt><b>SMS_1_CLASS</b></dt> 
<dd>Class of message.</dd>
</dl><dl> 
<dt><b>SMS_1_NUMBER</b></dt> 
<dd>Sender number.</dd>
</dl><dl> 
<dt><b>SMS_1_TEXT</b></dt> 
<dd>Message text. Text is not available for 8-bit binary messages.</dd>
</dl><dl> 
<dt><b>SMS_1_REFERENCE</b></dt> 
<dd>Added in version 1.38.5.  <p>Message Reference. If delivery status received, this variable contains TPMR of original message</p> </dd>
</dl><dl> 
<dt><b>SMS_1_SENT_ID</b></dt> 
<dd>For a delivery report matched by a database backend, the ID of the corresponding row in the <b>sentitems</b> table. The value is empty for other messages, when no matching sent message was found, and for non-database backends.</dd>
</dl><dl> 
<dt><b>SMS_1_TIMESTAMP</b></dt> 
<dd>Message date and time as seconds since the Unix epoch. For a received message this is the service center timestamp. For a delivery report this is the time when the service center received the original message. The value is empty when the message does not contain a valid date and time.</dd>
</dl><dl> 
<dt><b>SMS_1_DATETIME</b></dt> 
<dd>The same value as <b>SMS_1_TIMESTAMP</b>, formatted as ISO 8601 with a timezone offset, for example <b>2024-01-02T03:04:05+01:30</b>.</dd>
</dl><dl> 
<dt><b>SMS_1_SMSC_TIMESTAMP</b></dt> 
<dd>For a delivery report, the discharge time as seconds since the Unix epoch. The value is empty for other messages or when the report does not contain a valid discharge time.</dd>
</dl><dl> 
<dt><b>SMS_1_SMSC_DATETIME</b></dt> 
<dd>The same value as <b>SMS_1_SMSC_TIMESTAMP</b>, formatted as ISO 8601 with a timezone offset.</dd>
</dl><h3>Per part variables</h3>
<p>The variables further described as <b>DECODED_1_...</b> are generated for each message part, where 1 is replaced by current number of part. Set are only those variables whose content is present in the message.</p> <dl> 
<dt><b>DECODED_1_TEXT</b></dt> 
<dd>Decoded long message text.</dd>
</dl><dl> 
<dt><b>DECODED_1_MMS_SENDER</b></dt> 
<dd>Sender of MMS indication message.</dd>
</dl><dl> 
<dt><b>DECODED_1_MMS_TITLE</b></dt> 
<dd>title of MMS indication message.</dd>
</dl><dl> 
<dt><b>DECODED_1_MMS_ADDRESS</b></dt> 
<dd>Address (URL) of MMS from MMS indication message. <p><b>See also:</b></p> </dd>
</dl> <p>Can I use Gammu to receive MMS?</p><dl> 
<dt><b>DECODED_1_MMS_SIZE</b></dt> 
<dd>Size of MMS as specified in MMS indication message.</dd>
</dl><h2>EXAMPLES</h2> <h3>Activating RunOnReceive</h3>
<p>To activate this feature you need to set <b>RunOnReceive</b> in the SMSD Configuration File.</p> 
<pre>[smsd]
RunOnReceive = /path/to/script.sh
</pre>
<h3>Processing messages from the files backend</h3>
<p>Following script (if used as <b>RunOnReceive</b> handler) passes message data to other program. This works only with the Files backend.</p> 
<pre>#!/bin/sh
INBOX=/path/to/smsd/inbox
PROGRAM=/bin/cat
for ID in &quot;$@&quot; ; do
    $PROGRAM &lt; $INBOX/$ID
done
</pre>
<h3>Invoking commands based on message text</h3>
<p>Following script (if used as <b>RunOnReceive</b> handler) executes given programs based on message text.</p> 
<pre>#!/bin/sh
# Check for sender number
if [ &quot;$SMS_1_NUMBER&quot; != &quot;+420123456789&quot; ] ; then
    exit
fi
# Handle commands
case &quot;$SMS_1_TEXT&quot; in
    &quot;DMS A&quot;)
        /usr/bin/dms-a
        ;;
    &quot;DMS B&quot;)
        /usr/bin/dms-b
        ;;
esac
</pre>
<h3>Passing message text to program</h3>
<p>Following script (if used as <b>RunOnReceive</b> handler) passes message text and sender to external program.</p> 
<pre>#!/bin/sh
PROGRAM=/bin/echo
for i in `seq $SMS_MESSAGES` ; do
    eval &quot;$PROGRAM \&quot;\${SMS_${i}_NUMBER}\&quot; \&quot;\${SMS_${i}_TEXT}\&quot;&quot;
done
</pre>
<h3>Passing MMS indication parameters to external program</h3>
<p>Following script (if used as <b>RunOnReceive</b> handler) will write information about each received MMS indication to the log file. Just replace echo command with your own program to do custom processing.</p> 
<pre>#!/bin/sh
if [ $DECODED_PARTS -eq 0 ] ; then
    # No decoded parts, nothing to process
    exit
fi
if [ &quot;$DECODED_1_MMS_ADDRESS&quot; ] ; then
    echo &quot;$DECODED_1_MMS_ADDRESS&quot; &quot;$DECODED_1_MMS_SENDER&quot; &quot;$DECODED_1_MMS_TITLE&quot; &gt;&gt; /tmp/smsd-mms.log
fi
</pre>
<h3>Processing message text in Python</h3>
<p>Following script (if used as <b>RunOnReceive</b> handler) written in Python will concatenate all text from received message:</p> 
<pre>#!/usr/bin/env python
import os
numparts = int(os.environ[&quot;DECODED_PARTS&quot;])
text = &quot;&quot;
# Are there any decoded parts?
if numparts == 0:
    text = os.environ[&quot;SMS_1_TEXT&quot;]
# Get all text parts
else:
    for i in range(1, numparts + 1):
        varname = &quot;DECODED_%d_TEXT&quot; % i
        if varname in os.environ:
            text = text + os.environ[varname]
# Do something with the text
print(&quot;Number {} have sent text: {}&quot;.format(os.environ[&quot;SMS_1_NUMBER&quot;], text))
</pre>
<h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
