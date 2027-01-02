---
title: "MP3::Tag::ID3v1(3)"
name: "mp3-tag-id3v1"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-id3v1/"
description: "MP3::Tag::ID3v1 – Module for reading / writing ID3v1 tags of MP3 audio files"
---

<p>MP3::Tag::ID3v1 – Module for reading / writing ID3v1 tags of MP3 audio files</p> <h2>SYNOPSIS</h2>
<p>MP3::Tag::ID3v1 is designed to be called from the MP3::Tag module.</p><pre><code>  use MP3::Tag;
  $mp3 = MP3::Tag-&gt;new($filename);
  # read an existing tag
  $mp3-&gt;get_tags();
  $id3v1 = $mp3-&gt;{ID3v1} if exists $mp3-&gt;{ID3v1};
  # or create a new tag
  $id3v1 = $mp3-&gt;new_tag("ID3v1");</code></pre><p>See MP3::Tag for information on the above used functions.</p><p>* Reading the tag</p><pre><code>    print "  Title: " .$id3v1-&gt;title . "\n";
    print " Artist: " .$id3v1-&gt;artist . "\n";
    print "  Album: " .$id3v1-&gt;album . "\n";
    print "Comment: " .$id3v1-&gt;comment . "\n";
    print "   Year: " .$id3v1-&gt;year . "\n";
    print "  Genre: " .$id3v1-&gt;genre . "\n";
    print "  Track: " .$id3v1-&gt;track . "\n";
    # or at once
    @tagdata = $mp3-&gt;all();
    foreach $tag (@tagdata) {
        print $tag;
    }</code></pre><p>* Changing / Writing the tag</p><pre><code>      $id3v1-&gt;comment("This is only a Test Tag");
      $id3v1-&gt;title("testing");
      $id3v1-&gt;artist("Artest");
      $id3v1-&gt;album("Test it");
      $id3v1-&gt;year("1965");
      $id3v1-&gt;track("5");
      $id3v1-&gt;genre("Blues");
      # or at once
      $id3v1-&gt;all("song title","artist","album","1900","comment",10,"Ska");
      $id3v1-&gt;write_tag();</code></pre><p>* Removing the tag from the file</p><pre><code>      $id3v1-&gt;remove_tag();</code></pre><h2>AUTHOR</h2>
<p>Thomas Geffert, thg@users.sourceforge.net</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>title()</b>, <b>artist()</b>, <b>album()</b>, <b>year()</b>, <b>comment()</b>, <b>track()</b>, <b>genre()</b></dt> 
<dd> <pre>  $artist  = $id3v1-&gt;artist;
  $artist  = $id3v1-&gt;artist($artist);
  $album   = $id3v1-&gt;album;
  $album   = $id3v1-&gt;album($album);
  $year    = $id3v1-&gt;year;
  $year    = $id3v1-&gt;year($year);
  $comment = $id3v1-&gt;comment;
  $comment = $id3v1-&gt;comment($comment);
  $track   = $id3v1-&gt;track;
  $track   = $id3v1-&gt;track($track);
  $genre   = $id3v1-&gt;genre;
  $genre   = $id3v1-&gt;genre($genre);
    </pre> <p>Use these functions to retrieve the date of these fields, or to set the data.</p> <p>$genre can be a string with the name of the genre, or a number describing the genre.</p> </dd> 
<dt><b>all()</b></dt> 
<dd> <pre>  @tagdata = $id3v1-&gt;all;
  @tagdata = $id3v1-&gt;all($title, $artist, $album, $year, $comment, $track, $genre);
    </pre> <p>Returns all information of the tag in a list. You can use this sub also to set the data of the complete tag.</p> <p>The order of the data is always title, artist, album, year, comment, track, and genre. genre has to be a string with the name of the genre, or a number identifying the genre.</p> </dd> 
<dt><b>fits_tag()</b></dt> 
<dd> <pre>  warn &quot;data truncated&quot; unless $id3v1-&gt;fits_tag($hash);
    </pre> <p>Check whether the info in ID3v1 tag fits into the format of the file.</p> </dd> 
<dt><b>as_bin()</b></dt> 
<dd> <pre>  $str = $id3v1-&gt;as_bin();
    </pre> <p>Returns the ID3v1 tag as a string.</p> </dd> 
<dt><b>write_tag()</b></dt> 
<dd> <pre>  $id3v1-&gt;write_tag();
  [old name: writeTag() . The old name is still available, but you should use the new name]
    </pre> <p>Writes the ID3v1 tag to the file.</p> </dd> 
<dt><b>remove_tag()</b></dt> 
<dd> <pre>  $id3v1-&gt;remove_tag();
    </pre> <p>Removes the ID3v1 tag from the file. Returns negative on failure, FALSE if no tag was found.</p> <p>(Caveat: only <i>one tag</i> is removed; some - broken - files may have many chain-loaded one after another; you may need to call <b>remove_tag()</b> in a loop to handle such beasts.)</p> <p>[old name: <b>removeTag()</b> . The old name is still available, but you should use the new name]</p> </dd> 
<dt><b>genres()</b></dt> 
<dd> <pre>  @allgenres = $id3v1-&gt;genres;
  $genreName = $id3v1-&gt;genres($genreID);
  $genreID   = $id3v1-&gt;genres($genreName);
    </pre> <p>Returns a list of all genres, or the according name or id to a given id or name.</p> </dd> 
<dt><b>new()</b></dt> 
<dd> <pre>  $id3v1 = MP3::Tag::ID3v1-&gt;new($mp3fileobj[, $create]);
    </pre> <p>Generally called from MP3::Tag, because a $mp3fileobj is needed. If $create is true, a new tag is created. Otherwise undef is returned, if now ID3v1 tag is found in the $mp3obj.</p> <p>Please use</p>  <pre>   $mp3 = MP3::Tag-&gt;new($filename);
   $id3v1 = $mp3-&gt;new_tag(&quot;ID3v1&quot;);     # Empty new tag
    </pre> <p>or</p>  <pre>   $mp3 = MP3::Tag-&gt;new($filename);
   $mp3-&gt;get_tags();
   $id3v1 = $mp3-&gt;{ID3v1};              # Existing tag (if present)
    </pre> <p>instead of using this function directly</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>MP3::Tag, MP3::Tag::ID3v2</p>
<p>ID3v1 standard - http://www.id3.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2004 Thomas Geffert. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License, distributed with Perl.</p>
