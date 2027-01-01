---
title: "smsq(8)"
name: "smsq"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smsq/"
description: "smsq – helper to send SMS messages"
---

<p>smsq – helper to send SMS messages</p> <h2>SYNOPSIS</h2>
<pre><code>smsq &lt;oa/da&gt; &lt;message&gt;</code></pre><h2>DESCRIPTION</h2>
<p>smsq is a simple helper application designed to make it easy to send messages from a command line. it is intended to run on the Asterisk box and have direct access to the queue directories for SMS and for Asterisk.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--queue</b>=<i>number[-X]</i></dt> 
<dd>Queue [inc sub address] (default: &quot;&quot;)</dd> 
<dt><b>-d</b>, <b>--da</b>=<i>number</i></dt> 
<dd>Destination address</dd> 
<dt><b>-o</b>, <b>--oa</b>=<i>number</i></dt> 
<dd>Origination address</dd> 
<dt><b>-m</b>, <b>--ud</b>=<i>text</i></dt> 
<dd>Message</dd> 
<dt><b>-f</b>, <b>--ud-file</b>=<i>filename</i></dt> 
<dd>Message file</dd> 
<dt><b>--UTF-8</b></dt> 
<dd>File treated as null terminated UTF-8 (default)</dd> 
<dt><b>--UCS-1</b></dt> 
<dd>File treated as UCS-1</dd> 
<dt><b>--UCS-2</b></dt> 
<dd>File treated as UCS-2</dd> 
<dt><b>-t</b>, <b>--mt</b></dt> 
<dd>Mobile Terminated</dd> 
<dt><b>--mo</b></dt> 
<dd>Mobile Originated</dd> 
<dt><b>--tx</b></dt> 
<dd>Send message</dd> 
<dt><b>-r</b>, <b>--rx</b></dt> 
<dd>Queue for receipt</dd> 
<dt><b>-e</b>, <b>--process</b>=<i>command</i></dt> 
<dd>Rx queue process command</dd> 
<dt><b>-x</b>, <b>--no-dial</b></dt> 
<dd>Do not dial</dd> 
<dt><b>--no-wait</b></dt> 
<dd>Do not wait if already calling</dd> 
<dt><b>--concurrent</b>=<i>n</i></dt> 
<dd>Number of concurrent calls to allow (default: 1)</dd> 
<dt><b>--motx-channel</b>=<i>channel</i></dt> 
<dd>Channel for motx calls (default: &quot;Local/1709400X&quot;)</dd> 
<dt><b>--motx-callerid</b>=<i>number</i></dt> 
<dd>Caller ID for motx calls (default is queue name without sub address)</dd> 
<dt><b>--motx-wait</b>=<i>seconds</i></dt> 
<dd>Time to wait for motx call to answer (default: 10)</dd> 
<dt><b>--motx-delay</b>=<i>seconds</i></dt> 
<dd>Time between motx call retries (default: 1)</dd> 
<dt><b>--motx-retries</b>=<i>n</i></dt> 
<dd>Number of retries for motx call (default: 10)</dd> 
<dt><b>--mttx-channel</b>=<i>channel</i></dt> 
<dd>Channel for mttx calls (default is Local/ and queue name without sub address)</dd> 
<dt><b>--mttx-callerid</b>=<i>number</i></dt> 
<dd>Caller ID for mttx calls (default is queue name without sub address) (default: &quot;080058752X0&quot;)</dd> 
<dt><b>--mttx-wait</b>=<i>seconds</i></dt> 
<dd>Time to wait for mttx call to answer (default: 10)</dd> 
<dt><b>--mttx-delay</b>=<i>seconds</i></dt> 
<dd>Time between mttx call retries (default: 30)</dd> 
<dt><b>--mttx-retries</b>=<i>n</i></dt> 
<dd>Number of retries for mttx call (default: 100)</dd> 
<dt><b>-n</b>, <b>--mr</b>=<i>n</i></dt> 
<dd>Message reference</dd> 
<dt><b>-p</b>, <b>--pid</b>=<i>n</i></dt> 
<dd>Protocol ID</dd> 
<dt><b>-c</b>, <b>--dcs</b>=<i>n</i></dt> 
<dd>Data Coding Scheme</dd> 
<dt><b>--udh</b>=<i>hex</i></dt> 
<dd>User data header</dd> 
<dt><b>--srr</b></dt> 
<dd>Status Report Request</dd> 
<dt><b>--rp</b></dt> 
<dd>Return Path request</dd> 
<dt><b>--v</b>=<i>seconds</i></dt> 
<dd>Validity Period</dd> 
<dt><b>--scts</b>=<i>YYYY-MM-SSTHH</i>:MM:SS</dt> 
<dd>Timestamp</dd> 
<dt><b>--default-sub-address</b>=<i>X</i></dt> 
<dd>Default sub address (default: &quot;9&quot;)</dd> 
<dt><b>--spool-dir</b>=<i>dirname</i></dt> 
<dd>Asterisk spool dir (default: &quot;/var/spool/asterisk&quot;)</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Jeremy Lainé &lt;jeremy.laine@m4x.org&gt;.</p>
