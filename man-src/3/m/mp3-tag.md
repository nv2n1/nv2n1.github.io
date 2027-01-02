---
title: "MP3::Tag(3)"
name: "mp3-tag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag/"
description: "MP3::Tag – Module for reading tags of MP3 audio files"
---

<p>MP3::Tag – Module for reading tags of MP3 audio files</p> <h2>SYNOPSIS</h2>
<pre><code>  use MP3::Tag;
  $mp3 = MP3::Tag-&gt;new($filename);
  # get some information about the file in the easiest way
  ($title, $track, $artist, $album, $comment, $year, $genre) = $mp3-&gt;autoinfo();
  # Or:
  $comment = $mp3-&gt;comment();
  $dedicated_to
    = $mp3-&gt;select_id3v2_frame_by_descr('COMM(fre,fra,eng,#0)[dedicated to]');
  $mp3-&gt;title_set('New title');         # Edit in-memory copy
  $mp3-&gt;select_id3v2_frame_by_descr('TALB', 'New album name'); # Edit in memory
  $mp3-&gt;select_id3v2_frame_by_descr('RBUF', $n1, $n2, $n3);    # Edit in memory
  $mp3-&gt;update_tags({year =&gt; 1866});    # Edit in-memory, and commit to file
  $mp3-&gt;update_tags();                  # Commit to file</code></pre><p>The following low-level access code is discouraged; better use title() etc., title_set() etc., update_tags(), select_id3v2_frame_by_descr() etc. methods on the wrapper $mp3:</p><pre><code>  # scan file for existing tags
  $mp3-&gt;get_tags;
  if (exists $mp3-&gt;{ID3v1}) {
      # read some information from the tag
      $id3v1 = $mp3-&gt;{ID3v1};  # $id3v1 is only a shortcut for $mp3-&gt;{ID3v1}
      print $id3v1-&gt;title;
      # change the tag contents
      $id3v1-&gt;all("Song","Artist","Album",2001,"Comment",10,"Top 40");
      $id3v1-&gt;write_tag;
  }
  if (exists $mp3-&gt;{ID3v2}) {
      # read some information from the tag
      ($name, $info) = $mp3-&gt;{ID3v2}-&gt;get_frame("TIT2");
      # delete the tag completely from the file
      $mp3-&gt;{ID3v2}-&gt;remove_tag;
  } else {
      # create a new tag
      $mp3-&gt;new_tag("ID3v2");
      $mp3-&gt;{ID3v2}-&gt;add_frame("TALB", "Album title");
      $mp3-&gt;{ID3v2}-&gt;write_tag;
  }
  $mp3-&gt;close();</code></pre><p>Please consider using the script mp3info2; it allows simple access to most features of this module via command-line options; see mp3info2.</p><h2>AUTHORS</h2>
<p>Thomas Geffert, thg@users.sourceforge.net Ilya Zakharevich, ilyaz@cpan.org</p> <h2>DESCRIPTION</h2>
<p>&quot;MP3::Tag&quot; is a wrapper module to read different tags of mp3 files. It provides an easy way to access the functions of separate modules which do the handling of reading/writing the tags itself.</p>
<p>At the moment MP3::Tag::ID3v1 and MP3::Tag::ID3v2 are supported for read and write; MP3::Tag::ImageExifTool, MP3::Tag::Inf, MP3::Tag::CDDB_File, MP3::Tag::File, MP3::Tag::Cue, MP3::Tag::ImageSize, MP3::Tag::LastResort are supported for read access (the information obtained by Image::ExifTool (if present), parsing CDDB files, <i>.inf</i> file, the filename, and <i>.cue</i> file, and obtained via Image::Size) (if present).</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre> $mp3 = MP3::Tag-&gt;new($filename);
    </pre> <p>Creates a mp3-object, which can be used to retrieve/set different tags.</p> </dd> 
<dt><b>get_tags()</b></dt> 
<dd> <pre>  [old name: getTags() . The old name is still available, but its use is not advised]
  @tags = $mp3-&gt;get_tags;
    </pre> <p>Checks which tags can be found in the mp3-object. It returns a list @tags which contains strings identifying the found tags, like &quot;ID3v1&quot;, &quot;ID3v2&quot;, &quot;Inf&quot;, or &quot;CDDB_File&quot; (the last but one if the <i>.inf</i> information file with the same basename as MP3 file is found).</p> <p>Each found tag can then be accessed with $mp3-&gt;{tagname} , where tagname is a string returned by get_tags ;</p> <p>Use the information found in MP3::Tag::ID3v1, MP3::Tag::ID3v2 and MP3::Tag::Inf, MP3::Tag::CDDB_File, MP3::Tag::Cue to see what you can do with the tags.</p> </dd> 
<dt>new_fake</dt> 
<dd> <pre>  $obj = MP3::Tag-&gt;new_fake();
    </pre> <p>This method produces a &quot;fake&quot; MP3::Tag object which behaves as an MP3 file without tags. Give a TRUE optional argument if you want to set some properties of this object.</p> </dd> 
<dt><b>new_tag()</b></dt> 
<dd> <pre>  [old name: newTag() . The old name is still available, but its use is not advised]
  $tag = $mp3-&gt;new_tag($tagname);
    </pre> <p>Creates a new tag of the given type $tagname. You can access it then with $mp3-&gt;{$tagname}. At the moment ID3v1 and ID3v2 are supported as tagname.</p> <p>Returns an tag-object: $mp3-&gt;{$tagname}.</p> </dd> 
<dt><b>close()</b></dt> 
<dd> <pre>  $mp3-&gt;close;
    </pre> <p>You can use <b>close()</b> to explicitly close a file. Normally this is done automatically by the module, so that you do not need to do this.</p> </dd> 
<dt><b>genres()</b></dt> 
<dd> <pre>  $allgenres = $mp3-&gt;genres;
  $genreName = $mp3-&gt;genres($genreID);
  $genreID   = $mp3-&gt;genres($genreName);
    </pre> <p>Returns a list of all genres (reference to an array), or the according name or id to a given id or name.</p> <p>This function is only a shortcut to MP3::Tag::ID3v1-&gt;genres.</p> <p>This can be also called as MP3::Tag-&gt;genres;</p> </dd> 
<dt><b>autoinfo()</b></dt> 
<dd> <pre>  ($title, $track, $artist, $album, $comment, $year, $genre) = $mp3-&gt;autoinfo();
  $info_hashref = $mp3-&gt;autoinfo();
    </pre> <p><b>autoinfo()</b> returns information about the title, track number, artist, album name, the file comment, the year and genre. It can get this information from an ID3v1-tag, an ID3v2-tag, from CDDB file, from <i>.inf</i>-file, and from the filename itself.</p> <p>It will as default first try to find a ID3v2-tag to get this information. If this cannot be found it tries to find a ID3v1-tag, then to read an CDDB file, an <i>.inf</i>-file, and if these are not present either, it will use the filename to retrieve the title, track number, artist, album name. The comment, year and genre are found differently, via the &quot;comment&quot;, &quot;year&quot; and &quot;genre&quot; methods.</p> <p>You can change the order of lookup with the <b>config()</b> command.</p> <p><b>autoinfo()</b> returns an array with the information or a hashref. The hash has four keys 'title', 'track', 'artist' and 'album' where the information is stored. If comment, year or genre are found, the hash will have keys 'comment' and/or 'year' and/or 'genre' too.</p> <p>If an optional argument 'from' is given, the returned values (title, track number, artist, album name, the file comment, the year and genre) are array references with the first element being the value, the second the tag (&quot;ID3v2&quot; or &quot;ID3v1&quot; or &quot;Inf&quot; or &quot;CDDB_File&quot; or &quot;Cue&quot; or &quot;filename&quot;) from which it is taken.</p> <p>(Deprecated name 'song' can be used instead of 'title' as well.)</p> </dd> 
<dt><b>comment()</b></dt> 
<dd> <pre>  $comment = $mp3-&gt;comment();           # empty string unless found
    </pre> <p><b>comment()</b> returns comment information. It can get this information from an ID3v1-tag, or an ID3v2-tag (from &quot;COMM&quot; frame with empty &lt;short&gt; field), CDDB file (from &quot;EXTD&quot; or &quot;EXTT&quot; fields), or <i>.inf</i>-file (from &quot;Trackcomment&quot; field).</p> <p>It will as default first try to find a ID3v2-tag to get this information. If no comment is found there, it tries to find it in a ID3v1-tag, if none present, will try CDDB file, then <i>.inf</i>-file. It returns an empty string if no comment is found.</p> <p>You can change the order of this with the <b>config()</b> command.</p> <p>If an optional argument 'from' is given, returns an array reference with the first element being the value, the second the tag (ID3v2 or ID3v1) from which the value is taken.</p> </dd> 
<dt><b>year()</b></dt> 
<dd> <pre>  $year = $mp3-&gt;year();         # empty string unless found
    </pre> <p><b>year()</b> returns the year information. It can get this information from an ID3v2-tag, or ID3v1-tag, or <i>.inf</i>-file, or filename.</p> <p>It will as default first try to find a ID3v2-tag to get this information. If no year is found there, it tries to find it in a ID3v1-tag, if none present, will try CDDB file, then <i>.inf</i>-file, then by parsing the file name. It returns an empty string if no year is found.</p> <p>You can change the order of this with the <b>config()</b> command.</p> <p>If an optional argument 'from' is given, returns an array reference with the first element being the value, the second the tag (ID3v2 or ID3v1 or filename) from which the value is taken.</p> </dd> 
<dt><b>comment_collection()</b>, <b>comment_track()</b>, <b>title_track()</b>. <b>artist_collection()</b></dt> 
<dd>access the corresponding fields returned by <b>parse()</b> method of CDDB_File.</dd> 
<dt><b>cddb_id()</b>, <b>cdindex_id()</b></dt> 
<dd>access the corresponding methods of &quot;ID3v2&quot;, &quot;Inf&quot; or &quot;CDDB_File&quot;.</dd> 
<dt><b>title_set()</b>, <b>artist_set()</b>, <b>album_set()</b>, <b>year_set()</b>, <b>comment_set()</b>, <b>track_set()</b>, <b>genre_set()</b></dt> 
<dd> <pre>  $mp3-&gt;title_set($newtitle, [$force_id3v2]);
    </pre> <p>Set the corresponding value in ID3v1 tag, and, if the value does not fit, or force_id3v2 is TRUE, in the ID3v2 tag. Changes are made to in-memory copy only. To propagate to the file, use <b>update_tags()</b> or similar methods.</p> </dd> 
<dt><b>track1()</b></dt> 
<dd>Same as <b>track()</b>, but strips trailing info: if <b>track()</b> returns &quot;3/12&quot; (which means track 3 of 12), this method returns 3.</dd> 
<dt><b>track2()</b></dt> 
<dd>Returns the second part of track number (compare with <b>track1()</b>).</dd> 
<dt><b>track0()</b></dt> 
<dd>Same as <b>track1()</b>, but pads with leading 0s to width of <b>track2()</b>; takes an optional argument (default is 2) giving the pad width in absence of <b>track2()</b>.</dd> 
<dt><b>disk1()</b>, <b>disk2()</b></dt> 
<dd>Same as <b>track1()</b>, <b>track2()</b>, but with disk-number instead of track-number (stored in &quot;TPOS&quot; ID3v2 frame).</dd> 
<dt><b>disk_alphanum()</b></dt> 
<dd>Same as <b>disk1()</b>, but encodes a non-empty result as a letter (1 maps to &quot;a&quot;, 2 to &quot;b&quot;, etc). If number of disks is more than 26, falls back to numeric (e.g, &quot;3/888&quot; will be encoded as 003).</dd> 
<dt>mime_type( [$lazy] )</dt> 
<dd>Returns the MIME type as a string. Returns &quot;application/octet-stream&quot; for unrecognized types. If not $lazy, will try harder (via ExifTool, if needed).</dd> 
<dt>mime_Pretype( [$lazy] )</dt> 
<dd>Returns uppercased first component of MIME type.</dd> 
<dt><b>genre()</b></dt> 
<dd> <pre>  $genre = $mp3-&gt;genre();               # empty string unless found
    </pre> <p><b>genre()</b> returns the genre string. It can get this information from an ID3v2-tag or ID3v1-tag.</p> <p>It will as default first try to find a ID3v2-tag to get this information. If no genre is found there, it tries to find it in a ID3v1-tag, if none present, will try <i>.inf</i>-file, It returns an empty string if no genre is found.</p> <p>You can change the order of this with the <b>config()</b> command.</p> <p>If an optional argument 'from' is given, returns an array reference with the first element being the value, the second the tag (ID3v2 or ID3v1 or filename) from which the value is taken.</p> </dd> 
<dt><b>composer()</b></dt> 
<dd> <pre>  $composer = $mp3-&gt;composer();         # empty string unless found
    </pre> <p><b>composer()</b> returns the composer. By default, it gets from ID3v2 tag, otherwise returns artist.</p> <p>You can change the inspected fields with the <b>config()</b> command. Subject to normalization via &quot;translate_composer&quot; or &quot;translate_person&quot; configuration variables.</p> </dd> 
<dt><b>performer()</b></dt> 
<dd> <pre>  $performer = $mp3-&gt;performer();               # empty string unless found
    </pre> <p><b>performer()</b> returns the main performer. By default, it gets from ID3v2 tag &quot;TXXX[TPE1]&quot;, otherwise from ID3v2 tag &quot;TPE1&quot;, otherwise returns artist.</p> <p>You can change the inspected fields with the <b>config()</b> command. Subject to normalization via &quot;translate_performer&quot; or &quot;translate_person&quot; configuration variables.</p> </dd> 
<dt>config</dt> 
<dd> <pre>  MP3::Tag-&gt;config(item =&gt; value1, value2...);  # Set options globally
  $mp3-&gt;config(item =&gt; value1, value2...);      # Set object options
    </pre> <p>When object options are first time set or get, the global options are propagated into object options. (So if global options are changed later, these changes are not inherited.)</p> <p>Possible items are:</p> </dd>
</dl> <dl> 
<dt>autoinfo</dt> 
<dd>Configure the order in which ID3v1-, ID3v2-tag and filename are used by autoinfo. The default is &quot;ParseData, ID3v2, ID3v1, ImageExifTool, CDDB_File, Inf, Cue, ImageSize, filename, LastResort&quot;. Options can be elements of the default list. The order in which they are given to config also sets the order how they are used by autoinfo. If an option is not present, it will not be used by autoinfo (and other auto-methods if the specific overriding config command were not issued).  <pre>  $mp3-&gt;config(&quot;autoinfo&quot;,&quot;ID3v1&quot;,&quot;ID3v2&quot;,&quot;filename&quot;);
    </pre> <p>sets the order to check first ID3v1, then ID3v2 and at last the Filename</p>  <pre>  $mp3-&gt;config(&quot;autoinfo&quot;,&quot;ID3v1&quot;,&quot;filename&quot;,&quot;ID3v2&quot;);
    </pre> <p>sets the order to check first ID3v1, then the Filename and last ID3v2. As the filename will be always present ID3v2 will here never be checked.</p>  <pre>  $mp3-&gt;config(&quot;autoinfo&quot;,&quot;ID3v1&quot;,&quot;ID3v2&quot;);
    </pre> <p>sets the order to check first ID3v1, then ID3v2. The filename will never be used.</p> </dd> 
<dt>title artist album year comment track genre</dt> 
<dd>Configure the order in which ID3v1- and ID3v2-tag are used by the corresponding methods (e.g., <b>comment()</b>). Options can be the same as for &quot;autoinfo&quot;. The order in which they are given to config also sets the order how they are used by <b>comment()</b>. If an option is not present, then &quot;autoinfo&quot; option will be used instead.</dd> 
<dt>extension</dt> 
<dd>regular expression to match the file extension (including the dot). The default is to match 1..4 letter extensions which are not numbers.</dd> 
<dt>composer</dt> 
<dd>string to put into &quot;%{}&quot; to interpolate to get the composer. Default is 'TCOM|a'.</dd> 
<dt>performer</dt> 
<dd>string to put into &quot;%{}&quot; to interpolate to get the main performer. Default is 'TXXX[TPE1]|TPE1|a'.</dd> 
<dt>parse_data</dt> 
<dd>the data used by MP3::Tag::ParseData handler; each option is an array reference of the form &quot;[$flag, $string, $pattern1, ...]&quot;. All the options are processed in the following way: patterns are matched against $string until one of them succeeds; the information obtained from later options takes precedence over the information obtained from earlier ones.</dd> 
<dt>parse_split</dt> 
<dd>The regular expression to split the data when parsing with &quot;n&quot; or &quot;l&quot; flags.</dd> 
<dt>parse_filename_ignore_case</dt> 
<dd>If true (default), calling <b>parse()</b> and <b>parse_rex()</b> with match-filename escapes (such as &quot;%=D&quot;) matches case-insensitively.</dd> 
<dt>parse_filename_merge_dots</dt> 
<dd>If true (default), calling <b>parse()</b> and <b>parse_rex()</b> with match-filename escapes (such as &quot;%=D&quot;) does not distinguish a dot and many consequent dots.</dd> 
<dt>parse_join</dt> 
<dd>string to put between multiple occurences of a tag in a parse pattern; defaults to '; '. E.g., parsing '1988-1992, Homer (LP)' with pattern '%c, %a (%c)' results in comment set to '1988-1992; LP' with the default value of &quot;parse_join&quot;.</dd> 
<dt>v2title</dt> 
<dd>Configure the elements of ID3v2-tag which are used by <b>ID3v2::title()</b>. Options can be &quot;TIT1&quot;, &quot;TIT2&quot;, &quot;TIT3&quot;; the present values are combined. If an option is not present, it will not be used by <b>ID3v2::title()</b>.</dd> 
<dt>cddb_files</dt> 
<dd>List of files to look for in the directory of MP3 file to get CDDB info.</dd> 
<dt>year_is_timestamp</dt> 
<dd>If TRUE (default) <b>parse()</b> will match complicated timestamps against %y; for example, &quot;2001-10-23--30,2002-02-28&quot; is a range from 23rd to 30th of October 2001, <i>and</i> 28th of February of 2002. According to ISO, &quot;--&quot; can be replaced by &quot;/&quot; as well. For convenience, the leading 0 can be omited from the fields which ISO requires to be 2-digit.</dd> 
<dt>comment_remove_date</dt> 
<dd>When extracting the date from comment fields, remove the recognized portion even if it is human readable (e.g., &quot;Recorded on 2014-3-23&quot;) if TRUE. Current default: FALSE.</dd> 
<dt>default_language</dt> 
<dd>The language to use to select ID3v2 frames, and to choose &quot;COMM&quot; ID3v2 frame accessed in <b>comment()</b> method (default is 'XXX'; if not &quot;XXX&quot;, this should be lowercase 3-letter abbreviation according to ISO-639-2).</dd> 
<dt>default_descr_c</dt> 
<dd>The description field used to choose the &quot;COMM&quot; ID3v2 frame accessed in <b>comment()</b> method. Defaults to ''.</dd> 
<dt>id3v2_frame_empty_ok</dt> 
<dd>When setting the individual id3v2 frames via ParseData, do not remove the frames set to an empty string. Default 0 (empty means 'remove').</dd> 
<dt>id3v2_minpadding</dt> 
<dd>Minimal padding to reserve after ID3v2 tag when writing (default 128),</dd> 
<dt>id3v2_sizemult</dt> 
<dd>Additionally to &quot;id3v2_minpadding&quot;, insert padding to make file size multiple of this when writing ID3v2 tag (default 512), Should be power of 2.</dd> 
<dt>id3v2_shrink</dt> 
<dd>If TRUE, when writing ID3v2 tag, shrink the file if needed (default FALSE).</dd> 
<dt>id3v2_mergepadding</dt> 
<dd>If TRUE, when writing ID3v2 tag, consider the 0-bytes following the ID3v2 header as writable space for the tag (default FALSE).</dd> 
<dt>update_length</dt> 
<dd>If TRUE, when writing ID3v2 tag, create a &quot;TLEN&quot; tag if the duration is known (as it is after calling methods like &quot;total_secs&quot;, or interpolation the duration value). If this field is 2 or more, force creation of ID3v2 tag by <b>update_tags()</b> if the duration is known.</dd> 
<dt>translate_*</dt> 
<dd>FALSE, or a subroutine used to munch a field &quot;*&quot; (out of &quot;title track artist album comment year genre comment_collection comment_track title_track artist_collection person&quot;) to some &quot;normalized&quot; form. Takes two arguments: the MP3::Tag object, and the current value of the field. <p>The second argument may also have the form &quot;[value, handler]&quot;, where &quot;handler&quot; is the string indentifying the handler which returned the value.</p> </dd> 
<dt>short_person</dt> 
<dd>Similar to &quot;translate_person&quot;, but the intent is for this subroutine to translate a personal name field to a shortest &quot;normalized&quot; form.</dd> 
<dt>person_frames</dt> 
<dd>list of ID3v2 frames subject to normalization via &quot;translate_person&quot; handler; current default is &quot;TEXT TCOM TXXX[TPE1] TPE1 TPE3 TOPE TOLY TMCL TIPL TENC TXXX[person-file-by]&quot;. Used by <b>select_id3v2_frame_by_descr()</b>, <b>frame_translate()</b>, <b>frames_translate()</b>.</dd> 
<dt>id3v2_missing_fatal</dt> 
<dd>If TRUE, interpolating ID3v2 frames (e.g., by &quot;%{TCOM}&quot;) when the ID3v2 tags is missing is a fatal error. If false (default), in such cases interpolation results in an empty string.</dd> 
<dt>id3v2_recalculate</dt> 
<dd>If TRUE, interpolating the whole ID3v2 tag (by &quot;%{ID3v2}&quot;) will recalculate the tag even if its contents is not modified.</dd> 
<dt>parse_minmatch</dt> 
<dd>may be 0, 1, or a list of &quot;%&quot;-escapes (matching any string) which should matched non-greedily by <b>parse()</b> and friends. E.g., parsing 'Adagio - Andante - Piano Sonata' via '%t - %l' gives different results for the settings 0 and 1; note that greediness of %l does not matter, thus the value of 1 is equivalent for the value of &quot;t&quot; for this particular pattern.</dd> 
<dt>id3v23_unsync_size_w</dt> 
<dd>Old experimental flag to test why ITunes refuses to handle unsyncronized tags (does not help, see id3v23_unsync). The idea was that version 2.3 of the standard is not clear about frame size field, whether it is the size of the frame after unsyncronization, or not. We assume that this size is one before unsyncronization (as in v2.2). Setting this value to 1 will assume another interpretation (as in v2.4) for write.</dd> 
<dt>id3v23_unsync</dt> 
<dd>Some broken MP3 players (e.g., ITunes, at least up to v6) refuse to handle unsyncronized (i.e., written as the standard requires it) tags; they may need this to be set to FALSE. Default: TRUE. <p>(Some details: by definition, MP3 files should contain combinations of bytes &quot;FF F*&quot; or &quot;FF E*&quot; only at the start of audio frames (&quot;syncronization&quot; points). ID3v2 standards take this into account, and supports storing raw tag data in a format which does not contain these combinations of bytes [via &quot;unsyncronization&quot;]. Itunes etc do not only emit broken MP3 files [which cause severe hiccups in players which do not know how to skip ID3v2 tags, as most settop DVD players], they also refuse to read ID3v2 tags written in a correct, unsyncronized, format.)</p> <p>(Note also that the issue of syncronization is also applicable to ID3v1 tags; however, since this data is near the end of the file, many players are able to recognize that the syncronization points in ID3v1 tag cannot start a valid frame, since there is not enough data to read; some other players would hiccup anyway if ID3v1 contains these combinations of bytes...)</p> </dd> 
<dt>encoded_v1_fits</dt> 
<dd>If FALSE (default), data containing &quot;high bit characters&quot; is considered to not fit ID3v1 tag if one of the following conditions hold:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>&quot;encode_encoding_v1&quot; is set (so the resulting ID3v1 tag is not standard-complying, thus ambiguous without ID3v2), or</dd> 
<dt>2.</dt> 
<dd>&quot;encode_encoding_v1&quot; is not set, but &quot;decode_encoding_v1&quot; is set (thus read+write operation is not idempotent for ID3v1 tag).</dd>
</dl> <p>With the default setting, these problems are resolved as far as (re)encoding of ID3v2 tag is non-ambiguous (which holds with the default settings for ID3v2 encodeing).</p> <dl> 
<dt>decode_encoding_v1</dt> 
 
<dt>encode_encoding_v1</dt> 
 
<dt>decode_encoding_v2</dt> 
 
<dt>decode_encoding_filename</dt> 
 
<dt>decode_encoding_inf</dt> 
 
<dt>decode_encoding_cddb_file</dt> 
 
<dt>decode_encoding_cue</dt> 
 
<dt>decode_encoding_files</dt> 
 
<dt>encode_encoding_files</dt> 
<dd>Encodings of &quot;ID3v1&quot;, non-Unicode frames of &quot;ID3v2&quot;, filenames, external files, <i>.inf</i> files, &quot;CDDB&quot; files, <i>.cue</i> files, and user-specified files correspondingly. The value of 0 means &quot;latin1&quot;. <p>The default values for &quot;decode_encoding_*&quot; are set from the corresponding &quot;MP3TAG_DECODE_*_DEFAULT&quot; environment variable (here &quot;*&quot; stands for the uppercased last component of the name); if this variable is not set, from &quot;MP3TAG_DECODE_DEFAULT&quot;. Likewise, the default value for &quot;encode_encoding_v1&quot; is set from &quot;MP3TAG_ENCODE_V1_DEFAULT&quot; or &quot;MP3TAG_ENCODE_DEFAULT&quot;; if not present, from the value for &quot;decode_encoding_v1&quot;; similarly for &quot;encode_encoding_files&quot;.</p> <p>Note that &quot;decode_encoding_v2&quot; has no &quot;encode&quot; pair; it may also be disabled per tag via effects of &quot;ignore_trusted_encoding0_v2&quot; and the corresponding frame &quot;TXXX[trusted_encoding0_v2]&quot; in the tag. One should also keep in mind that the ID3v1 standard requires the encoding to be &quot;latin1&quot; (so does not store the encoding anywhere); this does not make a lot of sense, and a lot of effort of this module is spend to fix this unfortunate flaw. See &quot;Problems with ID3 format&quot;.</p> </dd> 
<dt>ignore_trusted_encoding0_v2</dt> 
<dd>If FALSE (default), and the frame &quot;TXXX[trusted_encoding0_v2]&quot; is set to TRUE, the setting of &quot;decode_encoding_v2&quot; is ignored.</dd> 
<dt>id3v2_set_trusted_encoding0</dt> 
<dd>If TRUE (default), and frames are converted from the given &quot;decode_encoding_v2&quot; to a standard-conforming encoding, a frame &quot;TXXX[trusted_encoding0_v2]&quot; with a TRUE value is added. <p>[The purpose is to make multi-step update in presence of &quot;decode_encoding_v2&quot; possible; with &quot;id3v2_set_trusted_encoding0&quot; TRUE, and &quot;ignore_trusted_encoding0_v2&quot; FALSE (both are default values), editing of tags can be idempotent.]</p> </dd> 
<dt>id3v2_fix_encoding_on_write</dt> 
<dd>If TRUE and &quot;decode_encoding_v2&quot; is defined, the ID3v2 frames are converted to standard-conforming encodings on write. The default is FALSE.</dd> 
<dt>id3v2_fix_encoding_on_edit</dt> 
<dd>If TRUE (default) and &quot;decode_encoding_v2&quot; is defined (and not disabled via a frame &quot;TXXX[trusted_encoding0_v2]&quot; and the setting &quot;ignore_trusted_encoding0_v2&quot;), a CYA action is performed when an edit may result in a confusion. More precise, adding an ID3v2 frame which is <i>essentially</i> affected by &quot;decode_encoding_v2&quot; would convert other frames to a standard-conforming encoding (and would set &quot;TXXX[trusted_encoding0_v2]&quot; if required by &quot;id3v2_set_trusted_encoding0&quot;). <p>Recall that the added frames are always encoded in standard-conformant way; the action above avoids mixing non-standard-conformant frames with standard-conformant frames. Such a mix could not be cleared up by setting &quot;decode_encoding_v2&quot;! One should also keep in mind that this does not affect frames which contain characters above 0x255; such frames are always written in Unicode, thus are not affected by &quot;decode_encoding_v2&quot;.</p> </dd> 
<dt>id3v2_frames_autofill</dt> 
<dd>Hash of suggested ID3v2 frames to autogenerate basing on extra information available; keys are frame descriptors (such as &quot;TXXX[cddb_id]&quot;), values indicate whether ID3v2 tag should be created if it was not present. <p>This variable is inspected by the method &quot;id3v2_frames_autofill&quot;, which is not called automatically when the tag is accessed, but may be called by scripts using the module.</p> <p>The default is to force creation of tag for &quot;TXXX[MCDI-fulltoc]&quot; frame, and do not force creation for &quot;TXXX[cddb_id]&quot; and &quot;TXXX[cdindex_id]&quot;.</p> </dd> 
<dt>local_cfg_file</dt> 
<dd>Name of configuration file read at startup by the method <b>parse_cfg()</b>; is &quot;~&quot;-substituted; defaults to <i>~/.mp3tagprc</i>.</dd> 
<dt>prohibit_v24</dt> 
<dd>If FALSE (default), reading of ID3v2.4 is allowed (it is not fully supported, but most things work acceptably).</dd> 
<dt>write_v24</dt> 
<dd>If FALSE (default), writing of ID3v2.4 is prohibited (it is not fully supported; allow on your own risk).</dd> 
<dt>name_for_field_normalization</dt> 
<dd>interpolation of this string is used as a person name to normalize title-like fields. Defaults to &quot;%{composer}&quot;.</dd> 
<dt>extra_config_keys</dt> 
<dd>List of extra config keys (default is empty); setting these would not cause warnings, and would not affect operation of &quot;MP3::Tag&quot;. Applications using this module may add to this list to allow their configuration by the same means as configuration of &quot;MP3::Tag&quot;.</dd> 
<dt>is_writable</dt> 
<dd>Contains a boolean value, or a method name and argument list to call whether the tag may be added to the file. Defaults to <b>writable_by_extension()</b>.</dd> 
<dt>writable_extensions</dt> 
<dd>Contains a list of extensions (case insensitive) for which the tag may be added to the file. Current default is &quot;mp3 mp2 id3 tag ogg mpg mpeg mp4 aiff flac ape ram mpc&quot; (extracted from ExifTool docs; may be tuned later).</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>Later there will be probably more things to configure.</dd>
</dl> 
<dl> 
<dt>get_config</dt> 
<dd> <pre>  $opt_array = $mp3-&gt;get_config(&quot;item&quot;);
    </pre> <p>When object options are first time set or get, the global options are propagated into object options. (So if global options are changed later, these changes are not inherited.)</p> </dd> 
<dt>get_config1</dt> 
<dd> <pre>  $opt = $mp3-&gt;get_config1(&quot;item&quot;);
    </pre> <p>Similar to <b>get_config()</b>, but returns UNDEF if no config array is present, or the first entry of array otherwise.</p> </dd> 
<dt>name_for_field_normalization</dt> 
<dd> <pre>  $name = $mp3-&gt;name_for_field_normalization;
    </pre> <p>Returns &quot;person name&quot; to use for normalization of title-like fields; it is the result of interpolation of the configuration variable &quot;name_for_field_normalization&quot; (defaults to &quot;%{composer}&quot; - which, by default, expands the same as &quot;%{TCOM|a}&quot;).</p> </dd> 
<dt>pure_filetags</dt> 
<dd> <pre>  $data = $mp3-&gt;pure_filetags()-&gt;autoinfo;
    </pre> <p>Configures $mp3 to not read anything except the pure ID3v2 or ID3v1 tags, and do not postprocess them. Returns the object reference itself to simplify chaining of method calls.</p> </dd> 
<dt>get_user</dt> 
<dd> <pre>  $data = $mp3-&gt;get_user($n);   # n-th piece of user scratch space
    </pre> <p>Queries an entry in a scratch array ($n=3 corresponds to &quot;%{U3}&quot;).</p> </dd> 
<dt>set_user</dt> 
<dd> <pre>  $mp3-&gt;set_user($n, $data);    # n-th piece of user scratch space
    </pre> <p>Sets an entry in a scratch array ($n=3 corresponds to &quot;%{U3}&quot;).</p> </dd> 
<dt>set_id3v2_frame</dt> 
<dd> <pre>  $mp3-&gt;set_id3v2_frame($name, @values);
    </pre> <p>When called with only $name as the argument, removes the specified frame (if it existed). Otherwise sets the frame passing the specified @values to the <b>add_frame()</b> function of MP3::Tag::ID3v2. (The old value is removed.)</p> </dd> 
<dt>get_id3v2_frames</dt> 
<dd> <pre>  ($descr, @frames) = $mp3-&gt;get_id3v2_frames($fname);
    </pre> <p>Returns the specified frame(s); has the same API as MP3::Tag::ID3v2::get_frames, but also returns undef if no ID3v2 tag is present.</p> </dd> 
<dt>delete_tag</dt> 
<dd> <pre>  $deleted = $mp3-&gt;delete_tag($tag);
    </pre> <p>$tag should be either &quot;ID3v1&quot; or &quot;ID3v2&quot;. Deletes the tag if it is present. Returns FALSE if the tag is not present.</p> </dd> 
<dt>is_id3v2_modified</dt> 
<dd> <pre>  $frame = $mp3-&gt;is_id3v2_modified();
    </pre> <p>Returns TRUE if ID3v2 tag exists and was modified after creation.</p> </dd> 
<dt>select_id3v2_frame</dt> 
<dd> <pre>  $frame = $mp3-&gt;select_id3v2_frame($fname, $descrs, $langs [, $VALUE]);
    </pre> <p>Returns the specified frame(s); has the same API as &quot;frame_select&quot; in MP3::Tag::ID3v2 (args are the frame name, the list of wanted Descriptors, list of wanted Languages, and possibly the new contents - with &quot;undef&quot; meaning deletion). For read-only access it returns empty if no ID3v2 tag is present, or no frame is found.</p> <p>If new contents is specified, <b>ALL</b> the existing frames matching the specification are deleted.</p> </dd> 
<dt>have_id3v2_frame</dt> 
<dd> <pre>  $have_it = $mp3-&gt;have_id3v2_frame($fname, $descrs, $langs);
    </pre> <p>Returns TRUE the specified frame(s) exist; has the same API as MP3::Tag::ID3v2::frame_have (args are frame name, list of wanted Descriptors, list of wanted Languages).</p> </dd> 
<dt>get_id3v2_frame_ids</dt> 
<dd> <pre>  $h = $mp3-&gt;get_id3v2_frame_ids();
  print &quot;  $_ =&gt; $h{$_}&quot; for keys %$h;
    </pre> <p>Returns a hash reference with the short names of ID3v2 frames present in the tag as keys (and long description of the meaning as values), or FALSE if no ID3v2 tag is present. See MP3::Tags::ID3v2::get_frame_ids for details.</p> </dd> 
<dt>id3v2_frame_descriptors</dt> 
<dd>Returns the list of human-readable &quot;long names&quot; of frames (such as &quot;COMM(eng)[lyricist birthdate]&quot;), appropriate for interpolation, or for <b>select_id3v2_frame_by_descr()</b>.</dd> 
<dt>select_id3v2_frame_by_descr</dt> 
 
<dt>have_id3v2_frame_by_descr</dt> 
<dd>Similar to <b>select_id3v2_frame()</b>, <b>have_id3v2_frame()</b>, but instead of arguments $fname, $descrs, $langs take one string of the form  <pre>  NAME(langs)[descr]
    </pre> <p>Both &quot;(langs)&quot; and &quot;[descr]&quot; parts may be omitted; langs should contain comma-separated list of needed languages. The semantic is similar to MP3::Tag::ID3v2::frame_select_by_descr_simpler.</p> <p>It is allowed to have &quot;NAME&quot; of the form &quot;FRAMnn&quot;; &quot;nn&quot;-th frame with name &quot;FRAM&quot; is chosen (&quot;-1&quot;-based: the first frame is &quot;FRAM&quot;, the second &quot;FRAM00&quot;, the third &quot;FRAM01&quot; etc; for more user-friendly scheme, use &quot;langs&quot; of the form &quot;#NNN&quot;, with &quot;NNN&quot; 0-based; see &quot;<b>get_frame_ids()</b>&quot; in MP3::Tag::ID3v2).</p>  <pre>  $frame = $mp3-&gt;select_id3v2_frame_by_descr($descr [, $VALUE1, ...]);
  $have_it = $mp3-&gt;have_id3v2_frame_by_descr($descr);
    </pre> <p><b>select_id3v2_frame_by_descr()</b> will also apply the normalizer in config setting &quot;translate_person&quot; if the frame name matches one of the elements of the configuration setting &quot;person_frames&quot;.</p>  <pre>  $c = $mp3-&gt;select_id3v2_frame_by_descr(&quot;COMM(fre,fra,eng,#0)[]&quot;);
  $t = $mp3-&gt;select_id3v2_frame_by_descr(&quot;TIT2&quot;);
       $mp3-&gt;select_id3v2_frame_by_descr(&quot;TIT2&quot;, &quot;MyT&quot;); # Set/Change
       $mp3-&gt;select_id3v2_frame_by_descr(&quot;RBUF&quot;, $n1, $n2, $n3); # Set/Change
       $mp3-&gt;select_id3v2_frame_by_descr(&quot;RBUF&quot;, &quot;$n1;$n2;$n3&quot;); # Set/Change
       $mp3-&gt;select_id3v2_frame_by_descr(&quot;TIT2&quot;, undef); # Remove
    </pre> <p>Remember that when <b>select_id3v2_frame_by_descr()</b> is used for modification, <b>ALL</b> found frames are deleted before a new one is added. For gory details, see &quot;frame_select&quot; in MP3::Tag::ID3v2.</p> </dd> 
<dt>frame_translate</dt> 
<dd> <pre>  $mp3-&gt;frame_translate('TCOM'); # Normalize TCOM ID3v2 frame
    </pre> <p>assuming that the frame value denotes a person, normalizes the value using personal name normalization logic (via &quot;translate_person&quot; configuration value). Frame is updated, but the tag is not written back. The frame must be in the list of personal names frames (&quot;person_frames&quot; configuration value).</p> </dd> 
<dt>frames_translate</dt> 
<dd>Similar to <b>frame_translate()</b>, but updates all the frames in &quot;person_frames&quot; configuration value.</dd> 
<dt>copy_id3v2_frames($from, $to, $overwrite, [$keep_flags, $f_ids])</dt> 
<dd>Copies specified frames between &quot;MP3::Tag&quot; objects $from, $to. Unless $keep_flags, the copied frames have their flags cleared. If the array reference $f_ids is not specified, all the frames (but &quot;GRID&quot; and &quot;TLEN&quot;) are considered (subject to $overwrite), otherwise $f_ids should contain short frame ids to consider. Group ID flag is always cleared. <p>If $overwrite is 'delete', frames with the same descriptors (as returned by <b>get_frame_descr()</b>) in $to are deleted first, then all the specified frames are copied. If $overwrite is FALSE, only frames with descriptors not present in $to are copied. (If one of these two conditions is not met, the result may be not conformant to standards.)</p> <p>Returns count of copied frames.</p> </dd> 
<dt>_Data_to_MIME</dt> 
<dd>Internal method to extract MIME type from a string the image file content. Returns &quot;application/octet-stream&quot; for unrecognized data (unless extra TRUE argument is given).  <pre>  $format = $id3-&gt;_Data_to_MIME($data);
    </pre> <p>Currently, only the first 4 bytes of the string are inspected.</p> </dd> 
<dt>shorten_person</dt> 
<dd> <pre>  $string = $mp3-&gt;shorten_person($person_name);
    </pre> <p>shorten $person_name as a personal name (according to &quot;short_person&quot; configuration setting).</p> </dd> 
<dt>normalize_person</dt> 
<dd> <pre>  $string = $mp3-&gt;normalize_person($person_name);
    </pre> <p>normalize $person_name as a personal name (according to &quot;translate_person&quot; configuration setting).</p> </dd> 
<dt>id3v2_frames_autofill</dt> 
<dd> <pre>  $mp3-&gt;id3v2_frames_autofill($force);
    </pre> <p>Generates missing tags from the list specified in &quot;id3v2_frames_autofill&quot; configuration variable. The tags should be from a short list this method knows how to deal with:</p>  <pre>  TXXX[MCDI-fulltoc]:   filled from file audio_cd.toc in directory of the
                        audio file.  [Create this file with
                          readcd -fulltoc dev=0,1,0 -f=audio_cd &gt;&amp; nul
                         modifying the dev (and redirection per your shell). ]
  TXXX[cddb_id]
  TXXX[cdindex_id]:     filled from the result of the corresponding method
                                (which may extract from .inf or cddb files).
    </pre> <p>Existing frames are not modified unless $force option is specified; when $force is true, ID3v2 tag will be created even if it was not present.</p> </dd> 
<dt>interpolate</dt> 
<dd> <pre>  $string = $mp3-&gt;interpolate($pattern)
    </pre> <p>interpolates &quot;%&quot;-escapes in $pattern using the information from $mp3 tags. The syntax of escapes is similar to this of <b>sprintf()</b>:</p>  <pre>  % [ [FLAGS] MINWIDTH] [.MAXWIDTH] ESCAPE
    </pre> <p>The only recognized FLAGS are &quot;-&quot; (to denote left-alignment inside MINWIDTH- wide field), ' ' (SPACE), and 0 (denoting the fill character to use), as well as an arbitrary character in parentheses (which becomes the fill character). MINWIDTH and MAXWIDTH should be numbers.</p> <p>The short ESCAPEs are replaced by</p>  <pre>                % =&gt; literal '%'
                t =&gt; title
                a =&gt; artist
                l =&gt; album
                y =&gt; year
                g =&gt; genre
                c =&gt; comment
                n =&gt; track
                f =&gt; filename without the directory path
                F =&gt; filename with the directory path
                D =&gt; the directory path of the filename
                E =&gt; file extension
                e =&gt; file extension without the leading dot
                A =&gt; absolute filename without extension
                B =&gt; filename without the directory part and extension
                N =&gt; filename as originally given without extension
                v       mpeg_version
                L       mpeg_layer_roman
                r       bitrate_kbps
                q       frequency_kHz
                Q       frequency_Hz
                S       total_secs_int
                M       total_millisecs_int
                m       total_mins
                mL      leftover_mins
                H       total_hours
                s       leftover_secs
                SL      leftover_secs_trunc
                ML      leftover_msec
                SML     leftover_secs_float
                C       is_copyrighted_YN
                p       frames_padded_YN
                o       channel_mode
                u       frames
                h       height  (these 3 for image files, Image::Size or Image::ExifData required)
                w       width
                iT      img_type
                mT      mime_type
                mP      mime_Pretype (the capitalized first part of mime_type)
                aR      aspect_ratio (width/height)
                a3      aspect_ratio3 (3 decimal places after the dot)
                aI      aspect_ratio_inverted (height/width)
                bD      bit_depth
                aC      collection artist (from CDDB_File)
                tT      track title (from CDDB_File)
                cC      collection comment (from CDDB_File)
                cT      track comment (from CDDB_File)
                iC      CDDB id
                iI      CDIndex id
    </pre> <p>(Multi-char escapes must be inclosed in braces, as in &quot;%{SML}&quot; or &quot;%.5{aR}&quot;.</p> <p>Additional multi-char escapes are interpretated is follows:</p> </dd>
</dl> <ul> <li>Names of ID3v2 frames are replaced by their text values (empty for missing frames).</li> <li>Strings &quot;n1&quot; and &quot;n2&quot; are replaced by &quot;pure track number&quot; and &quot;max track number&quot; (this allows for both formats &quot;N1&quot; and &quot;N1/N2&quot; of &quot;track&quot;, the latter meaning track N1 of N2); use &quot;n0&quot; to pad &quot;n1&quot; with leading 0 to the width of &quot;n2&quot; (in absence of n2, to 2). Likewise for &quot;m1&quot;, &quot;m2&quot; but with disk (media) number instead of track number; use &quot;mA&quot; to encode &quot;m1&quot; as a letter (see <b>disk_alphanum()</b>).</li> <li>Strings &quot;ID3v1&quot; and &quot;ID3v2&quot; are replaced by the whole ID3v1/2 tag (interpolation of &quot;ID3v2&quot; for an unmodified tag is subject to &quot;id3v2_recalculate&quot; configuration variable). (These may work as conditionals too, with &quot;:&quot;.)</li> <li>Strings of the form &quot;FRAM(list,of,languages)[description]&quot; are replaced by the first FRAM frame with the descriptor &quot;description&quot; in the specified comma-separated list of languages. Instead of a language (ID3v2 uses lowercase 3-char ISO-639-2 language notations) one can use a string of the form &quot;#Number&quot;; e.g., &quot;#4&quot; means 4th FRAM frame, or FRAM04. Empty string for the language means any language.) Works as a condition for conditional interpolation too. <p>Any one of the list of languages and the disription can be omitted; this means that either the frame FRAM has no language or descriptor associated, or no restriction should be applied.</p> <p>Unknown language should be denoted as &quot;XXX&quot; (in uppercase!). The language match is case-insensitive.</p> </li> <li>Several descriptors of the form &quot;FRAM(list,of,languages)[description]&quot; discussed above may be combined together with &quot;&amp;&quot;; the non-empty expansions are joined together with the value of configuration variable &quot;ampersand_joiner&quot; (default &quot;; &quot;). Example:  <pre>  %{TXXX[pre-title]&amp;TIT1&amp;TIT2&amp;TIT3&amp;TXXX[post-title]}
    </pre> </li> <li>Strings of the form &quot;method(list,of,packages)[arg1][arg2]&quot; are replaced by the result of &quot;method&quot; (with the given arguments) in one of the specified known subpackages (e.g., for &quot;Inf&quot;, &quot;MP3::Tag::Inf&quot; is used). Arbitrary number of arguments is supported. Instead of a long name &quot;method&quot; one can use its standard shortcut (e.g., &quot;t&quot; for &quot;title&quot;). For example,  <pre>  $mp3-&gt;interpolate('%{t(ID3v1,Cue)}')
    </pre> <p>returns the title from the ID3v1 tag, or (if not there) from a cue sheet. One can use this in conditionals etc as well.</p> </li> <li>&quot;d&quot;<i>NUMBER</i> is replaced by <i>NUMBER</i>-th component of the directory name (with 0 corresponding to the last component).</li> <li>&quot;D&quot;<i>NUMBER</i> is replaced by the directory name with NUMBER components stripped.</li> <li>&quot;U&quot;<i>NUMBER</i> is replaced by <i>NUMBER</i>-th component of the user scratch array.</li> <li>If string starts with &quot;FNAME:&quot;: if frame FNAME does not exists, the escape is ignored; otherwise the rest of the string is reinterpreted.</li> <li>String starting with &quot;!FNAME:&quot; are treated similarly with inverted test.</li> <li>If string starts with &quot;FNAME||&quot;: if frame FNAME exists, the part after &quot;||&quot; is ignored; otherwise the part before &quot;||&quot; is ignored, and the rest is reinterpreted.</li> <li>If string starts with &quot;FNAME|&quot;: if frame FNAME exists, the part after &quot;|&quot; is ignored; otherwise the part before &quot;|&quot; is ignored, and the rest is reinterpreted as if it started with &quot;%{&quot;.</li> <li>String starting with <i>LETTER</i>&quot;:&quot; or &quot;!&quot;<i>LETTER</i>&quot;:&quot; are treated similarly to ID3v2 conditionals, but the condition is that the corresponding escape expands to non-empty string. Same applies to non-time related 2-char escapes and user variables.</li> <li>Likewise for string starting with <i>LETTER</i>&quot;|&quot; or <i>LETTER</i>&quot;||&quot;.</li> <li>For strings of the form &quot;nmP[VALUE]&quot; or &quot;shP[VALUE]&quot;, <i>VALUE</i> is interpolated, then normalized or shortened as a personal name (according to &quot;translate_person&quot; or &quot;short_person&quot; configuration setting).</li> <li>&quot;composer&quot; or &quot;performer&quot; is replaced by the result of calling the corresponding method.</li> <li>&quot;frames&quot; is replaced by space-separated list of &quot;long names&quot; of ID3v2 frames (see <b>id3v2_frame_descriptors()</b>). (To use a different separator, put it after slash, as in &quot;%{frames/, }&quot;, where separator is COMMA SPACE).</li> <li>&quot;_out_frames[QQPRE//QQPOST]&quot; is replaced by a verbose listing of frames. &quot;simple&quot; frames are output one-per-line (with the value surrounded by &quot;QQPRE&quot; and &quot;QQPOST&quot;); fields of other frames are output one-per-line. If one omits the leading &quot;_&quot;, then &quot;__binary_DATA__&quot; replaces the value of binary fields.</li> <li>&quot;ID3v2-size&quot;, &quot;ID3v2-pad&quot;, and &quot;ID3v2-stripped&quot; are replaced by size of ID3v2 tag in bytes, the amount of 0-padding at the end of the tag (not counting one extra 0 byte at the end of tag which may be needed for unsyncing if the last char is \xFF), and size without padding. Currently, for modified ID3v2 tag, what is returned reflect the size on disk (i.e., before modification).</li> <li>&quot;ID3v2-modified&quot; is replaced by 'modified' if ID3v2 is present and is modified in memory; otherwise is replaced by an empty string.</li> <li>For strings of the form &quot;I(FLAGS)VALUE&quot;, <i>VALUE</i> is interpolated with flags in <i>FLAGS</i> (see &quot;interpolate_with_flags&quot;). If FLAGS does not contain &quot;i&quot;, VALUE should have &quot;{}&quot; and &quot;\&quot; backwacked.</li> <li>For strings of the form &quot;T[FORMAT]&quot;, <i>FORMAT</i> is split on comma, and the resulting list of formats is used to convert the duration of the audio to a string using the method <b>format_time()</b>. (E.g., &quot;%{T[=&gt;m,?H:,{mL}]}&quot; would print duration in (optional) hours and minutes rounded to the closest minute.)</li>
</ul> <p>The default for the fill character is SPACE. Fill character should preceed &quot;-&quot; if both are given. Example:</p>

<pre>   Title: %(/)-12.12t%{TIT3:; TIT3 is %\{TIT3\}}%{!TIT3:. No TIT3 is present}
</pre>
<p>will result in</p>

<pre>   Title: TITLE///////; TIT3 is Op. 16
</pre>
<p>if title is &quot;TITLE&quot;, and TIT3 is &quot;Op. 16&quot;, and</p>

<pre>   Title: TITLE///////. No TIT3 is present
</pre>
<p>if title is &quot;TITLE&quot;, but TIT3 is not present.</p>

<pre>  Fat content: %{COMM(eng,fra,fre,rus,)[FatContent]}
</pre>
<p>will print the comment field with <i>Description</i> &quot;FatContent&quot; prefering the description in English to one in French, Russian, or any other language (in this order). (I do not know which one of terminology/bibliography codes for French is used, so for safety include both.)</p>

<pre>  Composer: %{TCOM|a}
</pre>
<p>will use the ID3v2 field &quot;TCOM&quot; if present, otherwise uses %a (this is similar to</p>

<pre>  Composer: %{composer}
</pre>
<p>but the latter may be subject to (different) normalization, and/or configuration variables).</p>
<p>Interpolation of ID3v2 frames uses the minimal possible non-ambiguous backslashing rules: the only backslashes needed are to protect the innermost closing delimiter (&quot;]&quot; or &quot;}&quot;) appearing as a literal character, or to protect backslashes <i>immediately</i> preceding such literal, or the closing delimiter. E.g., the pattern equal to</p>

<pre>  %{COMM(eng)[a\b\\c\}\]end\\\]\\\\]: comment `a\b\\c\\\}]end\]\\' present}
</pre>
<p>checks for the presence of comment with the descriptor &quot;a\b\\c\}]end\]\\&quot;. Note that if you want to write this string as a Perl literal, a lot of extra backslashes may be needed (unless you use &quot;&lt;&lt;'FOO'&quot; HERE-document).</p>

<pre>  %{T[?Hh,?{mL}m,{SML}s]}
</pre>
<p>for a file of duration 2345.62sec will result in &quot;39m05.62s&quot;, while</p>

<pre>  %{T[?H:,?{mL}:,{SL},?{ML}]}sec
</pre>
<p>will result in &quot;39:05.620sec&quot;.</p> <dl> 
<dt>interpolate_with_flags</dt> 
<dd> <pre>  @results = $mp3-&gt;interpolate_with_flags($text, $flags);
    </pre> <p>Processes $text according to directives in the string $flags; $flags is split into separate flag characters; the meanings (and order of application) of flags are</p>  <pre>   i                    interpolate via $mp3-&gt;interpolate
   f                    interpret (the result) as filename, read from file
   F                    if file does not exist, it is not an error
   B                    read is performed in binary mode (otherwise
                                in text mode, modified per
                                'decode_encoding_files' configuration variable)
   l                    split result per 'parse_split' configuration variable
   n                    as l, using the track-number-th element (1-based)
                                in the result
   I                    interpolate (again) via $mp3-&gt;interpolate
   b                    unless present, remove leading and trailing whitespace
    </pre> <p>With &quot;l&quot;, may produce multiple results. May be accessed via interpolation of &quot;%{I(flags)text}&quot;.</p> </dd> 
<dt>parse_rex($pattern, $string)</dt> 
<dd>Parse $string according to the regular expression $pattern with &quot;%&quot;-escapes &quot;%%, %a, %t, %l, %y, %g, %c, %n, %e, %E&quot; etc. The meaning of escapes is the same as for method &quot;interpolate&quot;(); but (with the exception of &quot;%%&quot;) they are used not for <i>expansion</i>, but for <i>matching</i> a part of $string suitable to be a value for these fields. Returns false on failure, a hash reference with parsed fields otherwise (with %a setting the field &quot;author&quot;, etc). <p>Some more escapes are supported: &quot;%=a, %=t, %=l, %=y, %=g, %=c, %=n, %=e, %=E, %=A, %=B, %=D, %=f, %=F, %=N, %={WHATEVER}&quot; <i>match</i> substrings which are <i>current</i> values of artist/title/etc (&quot;%=n&quot; also matches leading 0s; actual file-name matches ignore the difference between &quot;/&quot; and &quot;\&quot;, between one and multiple consequent dots (if configuration variable &quot;parse_filename_merge_dots&quot; is true (default)) and are case-insensitive if configuration variable &quot;parse_filename_ignore_case&quot; is true (default); moreover, %n, %y, &quot;%=n&quot;, &quot;%=y&quot; will not match if the string-to-match is adjacent to a digit). Double &quot;=&quot; if you want to match to fail when the corresponding conditional &quot;%&quot;-escape would fail (a missing field, or a zero-length field for required fields).</p> <p>The escapes &quot;%{U&lt;number&gt;}&quot; and escapes of the forms &quot;%{ABCD}&quot; match any string; the corresponding hash key in the result hash is what is inside braces; here &quot;ABCD&quot; is a 4-letter word possibly followed by 2-digit number (as in names of ID3v2 tags), or what can be put in '%{FRAM(lang,list)[description]}'.</p>  <pre>  $res = $mp3-&gt;parse_rex( qr&lt;^%a - %t\.\w{1,4}$&gt;,
                          $mp3-&gt;filename_nodir ) or die;
  $author = $res-&gt;{author};
    </pre> <p>2-digit numbers, or <i>number1/number2</i> with number1,2 up to 999 are allowed for the track number (the leading 0 is stripped); 4-digit years in the range 1000..2999 are allowed for year. Alternatively, if option year_is_timestamp is TRUE (default), year may be a range of timestamps in the format understood by ID3v2 method <b>year()</b> (see &quot;year&quot; in MP3::Tag::ID3v2).</p> <p>The escape %E matches the REx in the configuration variable &quot;extension&quot;; the escape %e matches the part of %E after the leading dot.</p> <p>In list context, also returns an array reference with %{handler} groups parsed (if present). Such groups can match everything, and a successful match gives an array element with &quot;[$method, $packages, $args, $matched]&quot;.</p> <p>Currently the regular expressions with capturing parens are not supported.</p> </dd> 
<dt>parse_rex_prepare($pattern)</dt> 
<dd>Returns a data structure which later can be used by <b>parse_rex_match()</b>. These two are equivalent:  <pre>  $mp3-&gt;parse_rex($pattern, $data);
  $mp3-&gt;parse_rex_match($mp3-&gt;parse_rex_prepare($pattern), $data);
    </pre> <p>This call constitutes the &quot;slow part&quot; of the <b>parse_rex()</b> call; it makes sense to factor out this step if the <b>parse_rex()</b> with the same $pattern is called against multiple $data.</p> </dd> 
<dt>parse_rex_match($prepared, $data)</dt> 
<dd>Matches $data against a data structure returned by <b>parse_rex_prepare()</b>. These two are equivalent:  <pre>  $mp3-&gt;parse_rex($pattern, $data);
  $mp3-&gt;parse_rex_match($mp3-&gt;parse_rex_prepare($pattern), $data);
    </pre> </dd> 
<dt>parse($pattern, $string)</dt> 
<dd>Parse $string according to the string $pattern with &quot;%&quot;-escapes &quot;%%, %a, %t, %l, %y, %g, %c, %n, %e, %E&quot;. The meaning of escapes is the same as for &quot;interpolate&quot;. See &quot;parse_rex($pattern, $string)&quot; for more details. Returns false on failure, a hash reference with parsed fields otherwise.  <pre>  $res = $mp3-&gt;parse(&quot;%a - %t.mp3&quot;, $mp3-&gt;filename_nodir) or die;
  $author = $res-&gt;{author};
    </pre> <p>2-digit numbers are allowed for the track number; 4-digit years in the range 1000..2999 are allowed for year.</p> </dd> 
<dt>parse_prepare($pattern)</dt> 
<dd>Returns a data structure which later can be used by <b>parse_rex_match()</b>. This is a counterpart of <b>parse_rex_prepare()</b> used with non-regular-expression patterns. These two are equivalent:  <pre>  $mp3-&gt;parse($pattern, $data);
  $mp3-&gt;parse_rex_match($mp3-&gt;parse_prepare($pattern), $data);
    </pre> <p>This call constitutes the &quot;slow part&quot; of the <b>parse()</b> call; it makes sense to factor out this step if the <b>parse()</b> with the same $pattern is called against multiple $data.</p> </dd> 
<dt><b>filename()</b></dt> 
 
<dt><b>abs_filename()</b></dt> 
 
<dt><b>filename_nodir()</b></dt> 
 
<dt><b>filename_noextension()</b></dt> 
 
<dt><b>filename_nodir_noextension()</b></dt> 
 
<dt><b>abs_filename_noextension()</b></dt> 
 
<dt>dirname([$strip_levels])</dt> 
 
<dt><b>filename_extension()</b></dt> 
 
<dt><b>filename_extension_nodot()</b></dt> 
 
<dt>dir_component([$level])</dt> 
<dd> <pre>  $filename = $mp3-&gt;filename();
  $abs_filename = $mp3-&gt;abs_filename();
  $filename_nodir = $mp3-&gt;filename_nodir();
  $abs_dirname = $mp3-&gt;dirname();
  $abs_dirname = $mp3-&gt;dirname(0);
  $abs_parentdir = $mp3-&gt;dirname(1);
  $last_dir_component = $mp3-&gt;dir_component(0);
    </pre> <p>Return the name of the audio file: either as given to the <b>new()</b> method, or absolute, or directory-less, or originally given without extension, or directory-less without extension, or absolute without extension, or the directory part of the fullname only, or filename extension (with dot included, or not).</p> <p>The extension is calculated using the <b>config()</b> value &quot;extension&quot;.</p> <p>The <b>dirname()</b> method takes an optional argument: the number of directory components to strip; the &quot;dir_component($level)&quot; method returns one component of the directory (to get the last use 0 as $level; this is the default if no $level is specified).</p> <p>The configuration option &quot;decode_encoding_filename&quot; can be used to specify the encoding of the filename; all these functions would use filename decoded from this encoding.</p> </dd> 
<dt><b>mpeg_version()</b></dt> 
 
<dt><b>mpeg_layer()</b></dt> 
 
<dt><b>mpeg_layer_roman()</b></dt> 
 
<dt><b>is_stereo()</b></dt> 
 
<dt><b>is_vbr()</b></dt> 
 
<dt><b>bitrate_kbps()</b></dt> 
 
<dt><b>frequency_Hz()</b></dt> 
 
<dt><b>frequency_kHz()</b></dt> 
 
<dt><b>size_bytes()</b></dt> 
 
<dt><b>total_secs()</b></dt> 
 
<dt><b>total_secs_int()</b></dt> 
 
<dt><b>total_secs_trunc()</b></dt> 
 
<dt><b>total_millisecs_int()</b></dt> 
 
<dt><b>total_mins()</b></dt> 
 
<dt><b>leftover_mins()</b></dt> 
 
<dt><b>leftover_secs()</b></dt> 
 
<dt><b>leftover_secs_float()</b></dt> 
 
<dt><b>leftover_secs_trunc()</b></dt> 
 
<dt><b>leftover_msec()</b></dt> 
 
<dt><b>time_mm_ss()</b></dt> 
 
<dt><b>is_copyrighted()</b></dt> 
 
<dt><b>is_copyrighted_YN()</b></dt> 
 
<dt><b>frames_padded()</b></dt> 
 
<dt><b>frames_padded_YN()</b></dt> 
 
<dt><b>channel_mode_int()</b></dt> 
 
<dt><b>frames()</b></dt> 
 
<dt><b>frame_len()</b></dt> 
 
<dt><b>vbr_scale()</b></dt> 
<dd>These methods return the information about the contents of the MP3 file. If this information is not cached in ID3v2 tags (not implemented yet), using these methods requires that the module MP3::Info is installed. Since these calls are redirectoed to the module MP3::Info, the returned info is subject to the same restrictions as the method <b>get_mp3info()</b> of this module; in particular, the information about the frame number and frame length is only approximate. <p><b>vbr_scale()</b> is from the VBR header; <b>total_secs()</b> is not necessarily an integer, but <b>total_secs_int()</b> and <b>total_secs_trunc()</b> are (first is rounded, second truncated); <b>time_mm_ss()</b> has format &quot;MM:SS&quot;; the *_YN flavors return the value as a string Yes or No; <b>mpeg_layer_roman()</b> returns the value as a roman numeral; <b>channel_mode()</b> takes values in 'stereo', 'joint stereo', 'dual channel', 'mono'.</p> </dd> 
<dt>format_time</dt> 
<dd> <pre>  $output = $mp3-&gt;format_time(67456.123, @format);
    </pre> <p>formats time according to @format, which should be a list of format descriptors. Each format descriptor is either a simple letter, or a string in braces appropriate to be put after &quot;%&quot; in an interpolated string. A format descriptor can be followed by a literal string to be put as a suffix, and can be preceded by a question mark, which says that this part of format should be printed only if needed.</p> <p>Leftover minutes, seconds are formated 0-padded to width 2 if they are preceded by more coarse units. Similarly, leftover milliseconds are printed with leading dot, and 0-padded to width 3.</p> <p>Two examples of useful @formats are</p>  <pre>  qw(?H: ?{mL}: {SML})
  qw(?Hh ?{mL}m {SL} ?{ML})
    </pre> <p>Both will print hours, minutes, and milliseconds only if needed. The second one will use 3 digit-format after a point, the first one will not print the trailing 0s of milliseconds. The first one uses &quot;:&quot; as separator of hours and minutes, the second one will use &quot;h m&quot;.</p> <p>Optionally, the first element of the array may be of the form &quot;=&gt;U&quot;, here &quot;U&quot; is one of &quot;h m s&quot;. In this case, duration is rounded to closest hours, min or second before processing. (E.g., 1.7sec would print as 1 with @formats above, but would print as 2 if rounded to seconds.)</p> </dd> 
<dt><b>can_write()</b></dt> 
<dd>checks permission to write per the configuration variable &quot;is_writable&quot;.</dd> 
<dt>can_write_or_die($mess)</dt> 
<dd>as <b>can_write()</b>, but <b>die()</b>s on non-writable files with meaningful error message ($mess is prepended to the message).</dd> 
<dt>die_cant_write($mess)</dt> 
<dd><b>die()</b> with the same message as <b>can_write_or_die()</b>.</dd> 
<dt><b>writable_by_extension()</b></dt> 
<dd>Checks that extension is (case-insensitively) in the list given by configuration variable &quot;writable_extensions&quot;.</dd> 
<dt>update_tags( [ $data, [ $force2 ]] )</dt> 
<dd> <pre>  $mp3 = MP3::Tag-&gt;new($filename);
  $mp3-&gt;update_tags();                  # Fetches the info, and updates tags
  $mp3-&gt;update_tags({});                # Updates tags if needed/changed
  $mp3-&gt;update_tags({title =&gt; 'This is not a song'});   # Updates tags
    </pre> <p>This method updates ID3v1 and ID3v2 tags (the latter only if in-memory copy contains any data, or $data does not fit ID3v1 restrictions, or $force2 argument is given) with the the information about title, artist, album, year, comment, track, genre from the hash reference $data. The format of $data is the same as one returned from <b>autoinfo()</b> (with or without the optional argument 'from'). The fields which are marked as coming from ID3v1 or ID3v2 tags are not updated when written to the same tag.</p> <p>If $data is not defined or missing, &quot;autoinfo('from')&quot; is called to obtain the data. Returns the object reference itself to simplify chaining of method calls.</p> <p>This is probably the simplest way to set data in the tags: populate $data and call this method - no further tinkering with subtags is needed.</p> </dd> 
<dt>extension_is</dt> 
<dd> <pre>  $mp3-&gt;extension_is(@EXT_LIST)
    </pre> <p>returns TRUE if the extension of the filename coincides (case-insensitive) with one of the elements of the list.</p> </dd> 
<dt>&quot;parse_cfg( [$filename] )&quot;</dt> 
<dd>Reads configuration information from the specified file (defaults to the value of configuration variable &quot;local_cfg_file&quot;, which is &quot;~&quot;-substituted). Empty lines and lines starting with &quot;#&quot; are ignored. The remaining lines should have format &quot;varname=value&quot;; leading and trailing whitespace is stripped; there may be several lines with the same &quot;varname&quot;; this sets list-valued variables.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Some defaults for the operation of this module (and/or scripts distributed with this module) are set from environment. Assumed encodings (0 or encoding name): for read access:</p>

<pre>  MP3TAG_DECODE_V1_DEFAULT              MP3TAG_DECODE_V2_DEFAULT
  MP3TAG_DECODE_FILENAME_DEFAULT        MP3TAG_DECODE_FILES_DEFAULT
  MP3TAG_DECODE_INF_DEFAULT             MP3TAG_DECODE_CDDB_FILE_DEFAULT
  MP3TAG_DECODE_CUE_DEFAULT
</pre>
<p>for write access:</p>

<pre>  MP3TAG_ENCODE_V1_DEFAULT              MP3TAG_ENCODE_FILES_DEFAULT
</pre>
<p>(if not set, default to corresponding &quot;DECODE&quot; options).</p>
<p>Defaults for the above:</p>

<pre>  MP3TAG_DECODE_DEFAULT                 MP3TAG_ENCODE_DEFAULT
</pre>
<p>(if the second one is not set, the value of the first one is used). Value 0 for more specific variable will cancel the effect of the less specific variables.</p>
<p>If the &quot;LANG&quot; environment variable indicates &quot;UTF-8&quot; encoding, then the &quot;&quot;FILES&quot;&quot; flavors default to &quot;utf8&quot; (unless this effect is already achieved by the &quot;${^UNICODE}&quot; variable). This may be disabled by setting &quot;MP3TAG_DECODE_FILES_DEFAULT_RESET&quot; true in the environment (likewise for &quot;EN&quot;-code flavor).</p>
<p>These variables set default configuration settings for &quot;MP3::Tag&quot;; the values are read during the load time of the module. After load, one can use <b>config()</b>/<b>get_config()</b> methods to change/access these settings. See &quot;encode_encoding_*&quot; and &quot;encode_decoding_*&quot; in documentation of config method. (Note that &quot;FILES&quot; variant govern file read/written in non-binary mode by &quot;ParseData&quot; in MP3 module, as well as reading of control files of some scripts using this module, such as typeset_audio_dir.)</p>
<dl> 
<dt><b>EXAMPLE</b></dt> 
<dd>Assume that locally present CDDB files and <i>.inf</i> files are in encoding &quot;cp1251&quot; (this is not supported by &quot;standard&quot;, but since the standard supports only a handful of languages, this is widely used anyway), and that one wants &quot;ID3v1&quot; fields to be in the same encoding, but &quot;ID3v2&quot; have an honest (Unicode, if needed) encoding. Then set  <pre>   MP3TAG_DECODE_INF_DEFAULT=cp1251
   MP3TAG_DECODE_CDDB_FILE_DEFAULT=cp1251
   MP3TAG_DECODE_V1_DEFAULT=cp1251
    </pre> <p>Since &quot;MP3TAG_DECODE_V1_DEFAULT&quot; implies &quot;MP3TAG_ENCODE_V1_DEFAULT&quot;, you will get the desired effect both for read and write of MP3 tags.</p> </dd>
</dl>
<p>Additionally, the following (unsupported) variables are currently recognized by ID3v2 code:</p>

<pre>  MP3TAG_DECODE_UNICODE                 MP3TAG_DECODE_UTF8
</pre>
<p>MP3TAG_DECODE_UNICODE (default 1) enables decoding; the target of decoding is determined by MP3TAG_DECODE_UTF8: if 0, decoded values are byte-encoded UTF-8 (every Perl character contains a byte of UTF-8 encoded string); otherwise (default) it is a native Perl Unicode string.</p>
<p>If &quot;MP3TAG_SKIP_LOCAL&quot; is true, local customization files are not loaded.</p> <h2>CUSTOMIZATION</h2>
<p>Many aspects of operation of this module are subject to certain subtle choices. A lot of effort went into making these choices customizable, by setting global or per-object configuration variables.</p>
<p>A certain degree of customization of global configuration variables is available via the environment variables. Moreover, at startup the local customization file <i>~/.mp3tagprc</i> is read, and defaults are set accordingly.</p>
<p>In addition, to make customization as flexible as possible, <i>ALL</i> aspects of operation of &quot;MP3::Tag&quot; are subject to local override. Three customization modules</p>

<pre>  MP3::Tag::User        MP3::Tag::Site          MP3::Tag::Vendor
</pre>
<p>are attempted to be loaded if present. Only the first module (of those present) is loaded directly; if sequential load is desirable, the first thing a customization module should do is to call</p>

<pre>  MP3::Tag-&gt;load_parents()
</pre>
<p>method.</p>
<p>The customization modules have an opportunity to change global configuration variables on load. To allow more flexibility, they may override any method defined in &quot;MP3::Tag&quot;; as usual, the overridden method may be called using &quot;SUPER&quot; modifier (see &quot;Method invocation&quot; in perlobj).</p>
<p>E.g., it is recommended to make a local customization file with</p>

<pre>  eval 'require Normalize::Text::Music_Fields';
  for my $elt ( qw( title track artist album comment year genre
                    title_track artist_collection person ) ) {
    no strict 'refs';
    MP3::Tag-&gt;config(&quot;translate_$elt&quot;, \&amp;{&quot;Normalize::Text::Music_Fields::normalize_$elt&quot;})
      if defined &amp;{&quot;Normalize::Text::Music_Fields::normalize_$elt&quot;};
  }
  MP3::Tag-&gt;config(&quot;short_person&quot;, \&amp;Normalize::Text::Music_Fields::short_person)
      if defined &amp;Normalize::Text::Music_Fields::short_person;
</pre>
<p>and install the (supplied, in the <i>examples/modules</i>) module Normalize::Text::Music_Fields which enables normalization of person names (to a long or a short form), and of music piece names to canonical forms.</p>
<p>To simplify debugging of local customization, it may be switched off completely by setting MP3TAG_SKIP_LOCAL to TRUE (in environment).</p>
<p>For example, putting</p>

<pre>  id3v23_unsync = 0
</pre>
<p>into <i>~/.mp3tagprc</i> will produce broken ID3v2 tags (but those required by ITunes).</p> <h2>EXAMPLE SCRIPTS</h2>
<p>Some example scripts come with this module (either installed, or in directory <i>examples</i> in the distribution); they either use this module, or provide data understood by this module:</p>
<dl> 
<dt>mp3info2</dt> 
<dd>perform command line manipulation of audio tags (and more!);</dd> 
<dt>audio_rename</dt> 
<dd>rename audio files according to associated tags (and more!);</dd> 
<dt>typeset_mp3_dir</dt> 
<dd>write LaTeX files suitable for CD covers and normal-size sheet descriptions of hierarchy of audio files;</dd> 
<dt>mp3_total_time</dt> 
<dd>Calculate total duration of audio files;</dd> 
<dt>eat_wav_mp3_header</dt> 
<dd>remove WAV headers from MP3 files in WAV containers.</dd> 
<dt>fulltoc_2fake_cddb</dt> 
<dd>converts a CD's &quot;full TOC&quot; to a &quot;fake&quot; CDDB file (header only). Create this file with something like  <pre>  readcd -fulltoc dev=0,1,0 -f=audio_cd &gt;&amp; nul
    </pre> <p>run similar to</p>  <pre>  fulltoc_2fake_cddb &lt; audio_cd.toc | cddb2cddb &gt; cddb.out
    </pre> </dd> 
<dt>dir_mp3_2fake_cddb</dt> 
<dd>tries to convert a directory of MP3 files to a &quot;fake&quot; CDDB file (header only); assumes that files are a rip from a CD, and that alphabetical sort gives the track order (works only heuristically, since quantization of duration of MP3 files and of CD tracks is so different). <p>Run similar to</p>  <pre>  dir_mp3_2fake_cddb | cddb2cddb &gt; cddb.out
    </pre> </dd> 
<dt>inf_2fake_cddb</dt> 
<dd>tries to convert a directory of <i>.inf</i> files to a &quot;fake&quot; CDDB file (header only). (Still heuristic, since it can't guess the length of the leader.) <p>Run similar to</p>  <pre>  inf_2fake_cddb | cddb2cddb &gt; cddb.out
    </pre> </dd> 
<dt>cddb2cddb</dt> 
<dd>Reads a (header of) CDDB file from STDIN, outputs (on STDOUT) the current version of the database record. Can be used to update a file, and/or to convert a fake CDDB file to a real one.</dd>
</dl>
<p>(Last four do not use these modules!)</p>
<p>Some more examples:</p>

<pre>  # Convert from one (non-standard-conforming!) encoding to another
  perl -MMP3::Tag -MEncode -wle '
    my @fields = qw(artist album title comment);
    for my $f (@ARGV) {
      print $f;
      my $t = MP3::Tag-&gt;new($f) or die;
      $t-&gt;update_tags(
        { map { $_ =&gt; encode &quot;cp1251&quot;, decode &quot;koi8-r&quot;, $t-&gt;$_() }, @fields }
      );
    }' list_of_audio_files
</pre> <h2>Problems with ID3 format</h2>
<p>The largest problem with ID3 format is that the first versions of these format were absolutely broken (underspecified). It <i>looks</i> like the newer versions of this format resolved most of these problems; however, in reality they did not (due to unspecified backward compatibility, and grandfathering considerations).</p>
<p>What are the problems with &quot;ID3v1&quot;? First, one of the fields was &quot;artist&quot;, which does not make any sense. In particular, different people/publishers would put there performer(s), composer, author of text/lyrics, or a combination of these. The second problem is that the only allowed encoding was &quot;iso-8859-1&quot;; since most of languages of the world can't be expressed in this encoding, this restriction was completely ignored, thus the encoding is essentially &quot;unknown&quot;.</p>
<p>Newer versions of &quot;ID3&quot; allow specification of encodings; however, since there is no way to specify that the encoding is &quot;unknown&quot;, when a tag is automatically upgraded from &quot;ID3v1&quot;, it is most probably assumed to be in the &quot;standard&quot; &quot;iso-8859-1&quot; encoding. Thus impossibility to distinguish &quot;unknown, assumed &quot;iso-8859-1&quot;&quot; from &quot;known to be &quot;iso-8859-1&quot;&quot; in &quot;ID3v2&quot;, essentially, makes any encoding specified in the tag &quot;unknown&quot; (or, at least, &quot;untrusted&quot;). (Since the upgrade [or a chain of upgrades] from the &quot;ID3v1&quot; tag to the &quot;ID3v2&quot; tag can result in any encoding of the &quot;supposedly &quot;iso-8859-1&quot;&quot; tag, one cannot trust the content of &quot;ID3v2&quot; tag even if it stored as Unicode strings.)</p>
<p>This is why this module provides what some may consider only lukewarm support for encoding field in ID3v2 tags: if done fully automatic, it can allow instant propagation of wrong information; and this propagation is in a form which is quite hard to undo (but still possible to do with suitable settings to this module; see &quot;Examples on dealing with broken encodings&quot; in mp3info2).</p>
<p>Likewise, the same happens with the &quot;artist&quot; field in &quot;ID3v1&quot;. Since there is no way to specify just &quot;artist, type unknown&quot; in &quot;ID3v2&quot; tags, when &quot;ID3v1&quot; tag is automatically upgraded to &quot;ID3v2&quot;, the content would most probably be put in the &quot;main performer&quot;, &quot;TPE1&quot;, tag. As a result, the content of &quot;TPE1&quot; tag is also &quot;untrusted&quot; - it may contain, e.g., the composer.</p>
<p>In my opinion, a different field should be used for &quot;known to be principal performer&quot;; for example, the method <b>performer()</b> (and the script <i>mp3info2</i> shipped with this module) uses &quot;%{TXXX[TPE1]}&quot; in preference to &quot;%{TPE1}&quot;.</p>
<p>For example, interpolate &quot;%{TXXX[TPE1]|TPE1}&quot; or &quot;%{TXXX[TPE1]|a}&quot; - this will use the frame &quot;TXXX&quot; with identifier &quot;TPE1&quot; if present, if not, it will use the frame &quot;TPE1&quot; (the first example), or will try to get <i>artist</i> by other means (including &quot;TPE1&quot; frame) (the second example).</p> <h2>FILES</h2>
<p>There are many files with special meaning to this module and its dependent modules.</p>
<dl> 
<dt><i>*.inf</i></dt> 
<dd>Files with extension <i>.inf</i> and the same basename as the audio file are read by module &quot;MP3::Tag::Inf&quot;, and the extracted data is merged into the information flow according to configuration variable &quot;autoinfo&quot;. <p>It is assumed that these files are compatible in format to the files written by the program <i>cdda2wav</i>.</p> </dd> 
<dt><i>audio.cddb</i> <i>cddb.out</i> <i>cddb.in</i></dt> 
<dd>in the same directory as the audio file are read by module &quot;MP3::Tag::CDDB_File&quot;, and the extracted data is merged into the information flow according to configuration variable &quot;autoinfo&quot;. <p>(In fact, the list may be customized by configuration variable &quot;cddb_files&quot;.)</p> </dd> 
<dt><i>audio_cd.toc</i></dt> 
<dd>in the same directory as the audio file may be read by the method <b>id3v2_frames_autofill()</b> (should be called explicitly) to fill the &quot;TXXX[MCDI-fulltoc]&quot; frame. Depends on contents of configuration variable &quot;id3v2_frames_autofill&quot;.</dd> 
<dt><i>~/.mp3tagprc</i></dt> 
<dd>By default, this file is read on startup (may be customized by overriding the method <b>parse_cfg()</b>). By default, the name of the file is in the configuration variable &quot;local_cfg_file&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MP3::Tag::ID3v1, MP3::Tag::ID3v2, MP3::Tag::File, MP3::Tag::ParseData, MP3::Tag::Inf, MP3::Tag::CDDB_File, MP3::Tag::Cue, MP3::Tag::ImageExifTool, MP3::Tag::ImageSize, MP3::Tag::LastResort, mp3info2, typeset_audio_dir.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2016 Thomas Geffert, Ilya Zakharevich. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License, distributed with Perl.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1192:</dt> 
<dd>Expected text after =item, not a bullet</dd>
</dl>
