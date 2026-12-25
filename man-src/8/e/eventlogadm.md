---
title: "eventlogadm(8)"
name: "eventlogadm"
section: "8"
letter: "e"
url: "/docs/linux/man/8-eventlogadm/"
description: "eventlogadm – push records into the Samba event log store"
---

<p>eventlogadm – push records into the Samba event log store</p> <h2>SYNOPSIS</h2>
<p>eventlogadm [-s] [-d] [-h] -o addsource EVENTLOG SOURCENAME MSGFILE</p><p>eventlogadm [-s] [-d] [-h] -o write EVENTLOG</p><p>eventlogadm [-s] [-d] [-h] -o dump EVENTLOG RECORD_NUMBER</p><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p>eventlogadm is a filter that accepts formatted event log records on standard input and writes them to the Samba event log store. Windows client can then manipulate these record using the usual administration tools.</p> <h2>OPTIONS</h2>
<p><b>-s</b> <i>FILENAME</i></p>
<p>The -s option causes eventlogadm to load the configuration file given as FILENAME instead of the default one used by Samba.</p>
<p><b>-d</b></p>
<p>The -d option causes eventlogadm to emit debugging information.</p>
<p><b>-o</b> addsource <i>EVENTLOG</i> <i>SOURCENAME</i> <i>MSGFILE</i></p>
<p>The -o addsource option creates a new event log source.</p>
<p><b>-o</b> write <i>EVENTLOG</i></p>
<p>The -o write reads event log records from standard input and writes them to the Samba event log store named by EVENTLOG.</p>
<p><b>-o</b> dump <i>EVENTLOG</i> <i>RECORD_NUMBER</i></p>
<p>The -o dump reads event log records from a EVENTLOG tdb and dumps them to standard output on screen.</p>
<p><b>-h</b></p>
<p>Print usage information.</p> <h2>EVENTLOG RECORD FORMAT</h2>
<p>For the write operation, eventlogadm expects to be able to read structured records from standard input. These records are a sequence of lines, with the record key and data separated by a colon character. Records are separated by at least one or more blank line.</p>
<p>The event log record field are:</p> 
<p>•LEN - This field should be 0, since eventlogadm will calculate this value.</p>

<p>•RS1 - This must be the value 1699505740.</p>

<p>•RCN - This field should be 0.</p>

<p>•TMG - The time the eventlog record was generated; format is the number of seconds since 00:00:00 January 1, 1970, UTC.</p>

<p>•TMW - The time the eventlog record was written; format is the number of seconds since 00:00:00 January 1, 1970, UTC.</p>

<p>•EID - The eventlog ID.</p>

<p>•ETP - The event type -- one of &quot;INFO&quot;, &quot;ERROR&quot;, &quot;WARNING&quot;, &quot;AUDIT SUCCESS&quot; or &quot;AUDIT FAILURE&quot;.</p>

<p>•ECT - The event category; this depends on the message file. It is primarily used as a means of filtering in the eventlog viewer.</p>

<p>•RS2 - This field should be 0.</p>

<p>•CRN - This field should be 0.</p>

<p>•USL - This field should be 0.</p>

<p>•SRC - This field contains the source name associated with the event log. If a message file is used with an event log, there will be a registry entry for associating this source name with a message file DLL.</p>

<p>•SRN - The name of the machine on which the eventlog was generated. This is typically the host name.</p>

<p>•STR - The text associated with the eventlog. There may be more than one string in a record.</p>

<p>•DAT - This field should be left unset.</p> <h2>EXAMPLES</h2>
<p>An example of the record format accepted by eventlogadm:</p>
 <pre>	LEN: 0
	RS1: 1699505740
	RCN: 0
	TMG: 1128631322
	TMW: 1128631322
	EID: 1000
	ETP: INFO
	ECT: 0
	RS2: 0
	CRN: 0
	USL: 0
	SRC: cron
	SRN: dmlinux
	STR: (root) CMD ( rm -f /var/spool/cron/lastrun/cron.hourly)
	DAT:</pre> <p>Set up an eventlog source, specifying a message file DLL:</p>
 <pre>	eventlogadm -o addsource Application MyApplication | \\
	    	%SystemRoot%/system32/MyApplication.dll</pre> <p>Filter messages from the system log into an event log:</p>
 <pre>	tail -f /var/log/messages | \\
		my_program_to_parse_into_eventlog_records | \\
	      	eventlogadm SystemLogEvents</pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
