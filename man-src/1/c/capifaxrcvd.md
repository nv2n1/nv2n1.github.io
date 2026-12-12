---

title: "capifaxrcvd(1)"
name: "capifaxrcvd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-capifaxrcvd/"
description: "capifaxrcvd — a FAX receive daemon for CAPI"
---

capifaxrcvd — a FAX receive daemon for CAPI

<h2>SYNOPSIS</h2>

 capifaxrcvd [-i stationID] [-h header] [-l listenNumber] [-n notifyCmd] rcvDirectory

<h2>DESCRIPTION</h2>

 capifaxrcvd is a daemon to receive faxes via CAPI; you need a CAPI capable ISDN card with the appropriate drivers. 

 The final argument must be the directory in which the received faxes are to be placed. The filenames of the received faxes are of the form: f[fn]xxxtttttttt [fn] indicates the resolution (fine or normal), xxx indicated the number of pages, tttttttt is the (hexadecimal) timestamp of the fax (seconds since the Unix epoch, 00:00 on January 1st, 1970 UTC). 

 The daemon will fork itself into the background. 

 This stuff is based heavily on AVM's CAPI-adk for linux.

<h2>OPTIONS</h2>

<dl>
<dt>-i station_ID
</dt><dd> 
&nbsp;the station ID. Typically the company name or similar.
</dd><dt>-h headline
</dt><dd> 
&nbsp;title of sent document.&nbsp;(?)
</dd><dt>-l listenNumber
</dt><dd> 
&nbsp;the phone number on which to receive faxes, i.e. the number to listen on.
</dd><dt>-n notifyCmd
</dt><dd> 
&nbsp;command to execute when a fax has been received. It will be called with one argument, namely the filename of the received fax&nbsp;(without the directory name).</dd></dl>

<h2>AUTHOR</h2>

 manpage written from C source by Paul Slootman &lt;paul [at] debian.org&gt;.
