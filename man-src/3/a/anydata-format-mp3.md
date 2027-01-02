---
title: "AnyData::Format::Mp3(3)"
name: "anydata-format-mp3"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-mp3/"
description: "AnyData::Format::Mp3 – tied hash and DBI access to Mp3 files"
---

<p>AnyData::Format::Mp3 – tied hash and DBI access to Mp3 files</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $playlist = adTie( 'Passwd', ['c:/My Music/'] );
 while (my $song = each %$playlist){
    print $song-&gt;{artist} if $song-&gt;{genre} eq 'Reggae'
 }
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('playlist','Mp3,['c:/My Music'],'ad_catalog');
 my $playlist = $dbh-&gt;selectall_arrayref( qq{
     SELECT artist, title FROM playlist WHERE genre = 'Reggae'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a tied hash interface and a DBI/SQL interface to MP files. It creates an in-memory database or hash from the Mp3 files themselves without actually creating a separate database file. This means that the database is automatically updated just by moving files in or out of the directories.</p>
<p>Many mp3 (mpeg three) music files contain a header describing the song name, artist, and other information about the music.</p>
<p>Simply choose 'Mp3' as the format and give a reference to an array of directories containing mp3 files. Each file in those directories will become a record containing the fields:</p>

<pre> song
 artist
 album
 year
 genre
 filename
 filesize
</pre>
<p>This module is a submodule of the AnyData.pm and DBD::AnyData.pm modules. Refer to their documentation for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
