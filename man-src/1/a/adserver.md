---
title: "adserver(1)"
name: "adserver"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adserver/"
description: "ADSERVERR – Simple address book server"
---

<p>ADSERVERR – Simple address book server</p> <h2>SYNOPSIS</h2>
<pre><code>adserver [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>adserver</b> is a simple address book server for allowing remote access.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ab LOC</b></dt> 
<dd>Serve address book at the given location</dd> 
<dt><b>--ro PWD</b></dt> 
<dd>Use PASS as read-only access password</dd> 
<dt><b>--rw PWD</b></dt> 
<dd>Use PASS as read-write access password</dd> 
<dt><b>--rp PORT</b></dt> 
<dd>Use PORT as receive port number</dd> 
<dt><b>--sp PORT</b></dt> 
<dd>Use PORT as send port number</dd> 
<dt><b>--sock PORT</b></dt> 
<dd>Use PORT as socket port number (default: 5000)</dd> 
<dt><b>--conf CFILE</b></dt> 
<dd>Read values for AddressBookLocation, ReadOnlyPassword, ReadWritePassword, SendPort, ReceivePort from CONFIGFILE (proplist dictionary). Values given on the command line override these.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://giesler.biz/bjoern/English/Software.html</b> <br/> <b>http://www.gnustep.org/</b></p> <h2>AUTHOR</h2>
<p>Addresses for GNUstep was written by Bjoern Giesler.</p>
<p>This manual page was written by Hubert Chan for the Debian project (but may be used by others).</p>
