---

title: "cd-discid(1)"
name: "cd-discid"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-discid/"
description: "cd-discid – read CD and get CDDB discid information"
---

<p>cd-discid – read CD and get CDDB discid information</p> <h2>SYNOPSIS</h2>
<pre><code>cd-discid [option...]</code></pre><h2>DESCRIPTION</h2>
<p>In order to do CDDB queries over the Internet, you must know the DiscID of the CD you are querying. <b>cd-discid</b> provides you with that information. It outputs the discid, the number of tracks, the frame offset of all of the tracks, and the total length of the CD in seconds, on one line in a space-delimited format. <b>cd-discid</b> was designed as a backend tool for cdgrab (now <b>abcde</b>) but will work independently of it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--musicbrainz</b></dt> 
<dd>Output a TOC that is suitable for calculating the MusicBrainz disc id.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version.</dd> 
<dt><b>devicename</b></dt> 
<dd>CD-ROM block device name that contains the CD to be queried. If this option is omitted, the following device name is assumed:</dd>
</dl> <dl> 
<dt><i>/dev/cdrom</i></dt> 
<dd>Linux and FreeBSD</dd> 
<dt><i>/dev/cd0a</i></dt> 
<dd>OpenBSD and NetBSD</dd> 
<dt><i>/dev/vol/aliases/cdrom0</i></dt> 
<dd>Solaris</dd> 
<dt><i>/dev/disk1</i></dt> 
<dd>MacOS X</dd> 
<dt><i>/dev/cd0</i></dt> 
<dd>Hurd</dd>
</dl> <h2>AUTHOR</h2>
<p>Robert Woodcock &lt;rcw@debian.org&gt;. Updates by Timur Bish &lt;taem@linukz.org&gt;.</p>
