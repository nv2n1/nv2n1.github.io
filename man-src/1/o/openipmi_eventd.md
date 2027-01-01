---
title: "openipmi_eventd(1)"
name: "openipmi_eventd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openipmi_eventd/"
description: "openipmi_eventd – An IPMI event handler"
---

<p>openipmi_eventd – An IPMI event handler</p>
 <h2>SYNOPSIS</h2>
<pre><code>openipmi_eventd &lt;domain name&gt; &lt;connection parms&gt; &lt;options&gt; &lt;program&gt; [&lt;parm1&gt; [&lt;parm2&gt; [...]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openipmi_eventd</b> program listens for IPMI events for the given connection and sends them to another program to process, or to a file.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><b>&lt;domain name&gt;</b></dt> 
<dd>The name to use for the OpenIPMI domain. This will appear in logs and some names.  </dd> 
<dt><b>&lt;connection parms&gt;</b></dt> 
<dd>The parameters for the connection depend on the connection type. These are all described in openipmi_conparms (7)  </dd> 
<dt><b>&lt;options&gt;</b></dt> 
<dd>Zero or more of the options defined in OPTIONS below.  </dd> 
<dt><b>&lt;program&gt; [&lt;parm1&gt; [&lt;parm2&gt; [...]]]</b></dt> 
<dd>The program to run. This must be the full path to the program. Any given parameters are passed to the program before any IPMI parameters.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> filename, <b>--outfile</b> filename</dt> 
<dd>Send all events to the given file  </dd> 
<dt><b>-k</b>, <b>--exec-now</b></dt> 
<dd>Immediately spawn the given program and send the event information to that program's standard input. The program should not quit, if it does then this program will exit with an error.  </dd> 
<dt><b>-i</b>, <b>--event-stdin</b></dt> 
<dd>Send the event information to the program's standard input instead of the commandline.  </dd> 
<dt><b>-e</b>, <b>--delete-events</b></dt> 
<dd>Delete events from the SEL (System Event Log) once they have been processed. Note that the program has to have handled the event without error for the event to be deleted. Otherwise the events are not deleted from the SEL.  </dd> 
<dt><b>-b</b>, <b>--dont-daemonize</b></dt> 
<dd>Do not daemonize the program, run it as a foreground process.  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Debug the program, turn on output, send all logs to stderr, and do not run the process as a daemon.  </dd>
</dl> <h2>USAGE</h2>
<p>When started, this program will connect to the given IPMI domain, ignore all existing logs, and set up to listen from logs from all sources. When an event comes in, it will handle the event depending on how it is configured.</p>
<p>By default the program will be called on each log and the event information passed on the program's command line. The first parameter (after the ones given on the <b>openipmi_eventd</b> command line) will be the event type, the rest are key-value pairs as defined below.</p>
<p>If <b>-i</b> is given on the commandline, instead of passing in the event information on the command line, it will be passed into the program's standard input. The first line will be the event type, and each line will have a key-value pair up until the last line, which will be <b>endevent.</b></p>
<p>If <b>-k</b> is given on the command line, the program will be started immediately and expected to take events on its standard input as they come in. Each event will start with an event type, contain key-value pairs, and end in <b>endevent.</b></p>
 <h2>EVENT KEY-VALUE PAIRS</h2>
<p>The first line and parameter of an event is always the event type (either <b>threshold</b> , <b>discrete</b> , or <b>unknown</b> ). Then the following then the following, in no particular order. When sending to a file, or another program via standard input, <b>endevent</b> will mark the end of an event.</p>
 <dl> 
<dt>assert true|false</dt> 
<dd>If true, the event is being asserted (the alarm present). If false, the alarm was present but has now gone away.</dd> 
<dt>eventtype &lt;num&gt;</dt> 
<dd>The event type, per the IPMI specification.</dd> 
<dt>eventtime &lt;num&gt;</dt> 
<dd>The time (in seconds) for the IPMI event. It is 64 bits.</dd> 
<dt>eventdata &lt;vals&gt;</dt> 
<dd>The raw event data, vals is a list of hex numbers.</dd> 
<dt>id &lt;name&gt;</dt> 
<dd>The OpenIPMI id of the sensor. This is in the format: <b>&lt;entity_id&gt;.&lt;entity_instance&gt;.&lt;sensor_name&gt;</b> where the entity id and instance identify the object being monitored and the sensor names comes from the sensor. Only for discrete and threshold events.</dd> 
<dt>val &lt;floatnum&gt;</dt> 
<dd>The sensor value that cause the event, in floating point format. Optional and only present for threshold sensors.</dd> 
<dt>raw &lt;hexnum&gt;</dt> 
<dd>The sensor value that cause the event, in raw (hex) format. Optional and only present for threshold sensors.</dd> 
<dt>off &lt;num&gt;</dt> 
<dd>The bit in the sensor that caused the event, only present for discrete sensors.</dd> 
<dt>severity</dt> 
<dd>The severity of the event. For discrete sensors this optional and is a number between 0 and 14. Them meaning depends on the specific sensor type. For threshold sensors this is one of:</dd>
</dl> <dl> 
<dt>lower_non_critical</dt> 
 
<dt>lower_critical</dt> 
 
<dt>lower_non_recoverable</dt> 
 
<dt>upper_non_critical</dt> 
 
<dt>upper_critical</dt> 
 
<dt>upper_non_recoverable</dt> 

</dl> <dl> 
<dt>prevseverity</dt> 
<dd>for discrete sensors.</dd> 
<dt>direction</dt> 
<dd>The direction of the event, only for threshold sensors. This can be difficult to understand and is not consistent on IPMI systems. The IPMI specifiation does define what this means. For instance, what does an assertion of an upper critcal event going low mean?</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-openipmi_conparms/">openipmi_conparms</a></b>(7)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>
