---
title: "MP3::Tag::ID3v2_Data(3)"
name: "mp3-tag-id3v2_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-id3v2_data/"
description: "MP3::Tag::ID3v2_Data – get_frame() data format and supported frames"
---

<p>MP3::Tag::ID3v2_Data – get_frame() data format and supported frames</p> <h2>SYNOPSIS</h2>
<pre><code>  $mp3 = MP3::Tag-&gt;new($filename);
  $mp3-&gt;get_tags();
  $id3v2 = $mp3-&gt;{ID3v2} if exists $mp3-&gt;{id3v2};
  ($info, $long) = $id3v2-&gt;get_frame($id);    # or
  ($info, $long) = $id3v2-&gt;get_frame($id, 'raw');</code></pre><h2>DESCRIPTION</h2>
<p>This document describes how to use the results of the get_frame function of MP3::Tag::ID3v2, thus the data format of frames retrieved with <b>MP3::Tag::ID3v2::get_frame()</b>.</p>
<p>It contains also a list of all supported ID3v2-Frames.</p> <h3><b>get_frame()</b></h3>
<pre> ($info, $long) = $id3v2-&gt;get_frame($id);    # or
 
 ($info, $long) = $id3v2-&gt;get_frame($id, 'raw');
</pre>
<p>$id has to be a name of a frame like &quot;APIC&quot;. For more variants of calling see <b>get_frame()</b>.</p>
<p>The names of all frames found in a tag can be retrieved with the <b>get_frame_ids()</b> function.</p> <h3>Using the returned data</h3>
<p>In the ID3v2.3 specifications 73 frames are defined, which can contain very different information. That means that get_frame returns the information of different frames also in different ways.</p>
<dl> 
<dt>Simple Frames</dt> 
<dd>A lot of the tags contain only a text string and encoding information. If you call ($info, $long) = $id3v2-&gt;get_frame($id) for such a frame, $info will contain the text string and $long will contain the english name of the frame. <p>Example: <br/> get_frame(&quot;TIT2&quot;); # returns</p>  <pre>  (&quot;Birdhouse In Your Soul&quot;, &quot;Title/songname/content description&quot;)
    </pre> </dd> 
<dt>Complex Frames</dt> 
<dd>For more complex frames the returned $info is a reference to a hash, where each entry of the hash decribes a part of the information found in the frame. The key of a hash entry contains the name of this part, the according value contains the information itself. <p>Example: <br/> get_frame(&quot;APIC&quot;); # returns</p>  <pre>  ( { &quot;Description&quot; =&gt; &quot;Flood&quot;, 
      &quot;MIME Type&quot; =&gt; &quot;/image/jpeg&quot;, 
      &quot;Picture Type&quot; =&gt; &quot;Cover (front)&quot;,
      &quot;_Data&quot; =&gt; &quot;..data of jpeg picture (binary)..&quot;
     },
   &quot;Attached Picture&quot;);
    </pre> </dd> 
<dt>Other Frames</dt> 
<dd>Some frames are not supported at the moment, ie the data found in the frame is not returned in a descriptive way. But you can read the data of this frames (and also of all other frames too) in raw mode. Then the complete data field of the frame is returned, without any modifications. This means that the returned data will be almost binary data. <p>Example: <br/> get_frame(&quot;TIT2&quot;, 'raw'); # returns</p>  <pre>  (&quot;\x00Birdhouse In Your Soul&quot;, &quot;Title/songname/content description&quot;)
    </pre> </dd>
</dl>
<p>The frames which (in addition to &quot;Text&quot;/&quot;URL&quot;) contain only &quot;Description&quot; and &quot;Language&quot; fields are in some intermediate position between &quot;simple&quot; and &quot;complex&quot; frames. They can be handled very similarly to &quot;simple&quot; frames by using &quot;long names&quot;, such as &quot;COMM[description]&quot; or &quot;COMM(LANG)[description]&quot;, and the corresponding &quot;quick&quot; API such as <b>frame_select()</b>.</p> <h3>List of Simple Frames</h3>
<p>Following Frames are supported and return a single string (text). In the List you can find the frame IDs and the long names of the frames as returned by $id3v2-&gt;<b>get_frame()</b>:</p>
<dl> 
<dt>IPLS : Involved people list</dt> 
 
<dt>MCDI : Music CD identifier</dt> 
 
<dt>PCNT : Play counter</dt> 
 
<dt>TALB : Album/Movie/Show title</dt> 
 
<dt>TBPM : BPM (beats per minute)</dt> 
 
<dt>TCOM : Composer</dt> 
 
<dt>TCON : Content type</dt> 
 
<dt>TCOP : Copyright message</dt> 
 
<dt>TDAT : Date</dt> 
 
<dt>TDLY : Playlist delay</dt> 
 
<dt>TDRC : Recording time</dt> 
 
<dt>TENC : Encoded by</dt> 
 
<dt>TEXT : Lyricist/Text writer</dt> 
 
<dt>TFLT : File type</dt> 
 
<dt>TIME : Time</dt> 
 
<dt>TIPL : Involved people list</dt> 
 
<dt>TIT1 : Content group description</dt> 
 
<dt>TIT2 : Title/songname/content description</dt> 
 
<dt>TIT3 : Subtitle/Description refinement</dt> 
 
<dt>TKEY : Initial key</dt> 
 
<dt>TLAN : Language(s)</dt> 
 
<dt>TLEN : Length</dt> 
 
<dt>TMCL : Musician credits list</dt> 
 
<dt>TMED : Media type</dt> 
 
<dt>TOAL : Original album/movie/show title</dt> 
 
<dt>TOFN : Original filename</dt> 
 
<dt>TOLY : Original lyricist(s)/text writer(s)</dt> 
 
<dt>TOPE : Original artist(s)/performer(s)</dt> 
 
<dt>TORY : Original release year</dt> 
 
<dt>TOWN : File owner/licensee</dt> 
 
<dt>TPE1 : Lead performer(s)/Soloist(s)</dt> 
 
<dt>TPE2 : Band/orchestra/accompaniment</dt> 
 
<dt>TPE3 : Conductor/performer refinement</dt> 
 
<dt>TPE4 : Interpreted, remixed, or otherwise modified by</dt> 
 
<dt>TPOS : Part of a set</dt> 
 
<dt>TPUB : Publisher</dt> 
 
<dt>TRCK : Track number/Position in set</dt> 
 
<dt>TRDA : Recording dates</dt> 
 
<dt>TRSN : Internet radio station name</dt> 
 
<dt>TRSO : Internet radio station owner</dt> 
 
<dt>TSIZ : Size</dt> 
 
<dt>TSRC : ISRC (international standard recording code)</dt> 
 
<dt>TSSE : Software/Hardware and settings used for encoding</dt> 
 
<dt>TYER : Year</dt> 
 
<dt>WCOM : Commercial information</dt> 
 
<dt>WCOP : Copyright/Legal information</dt> 
 
<dt>WOAF : Official audio file webpage</dt> 
 
<dt>WOAR : Official artist/performer webpage</dt> 
 
<dt>WOAS : Official audio source webpage</dt> 
 
<dt>WORS : Official internet radio station homepage</dt> 
 
<dt>WPAY : Payment</dt> 
 
<dt>WPUB : Publishers official webpage</dt> 

</dl> <h3>List of Complex Frames</h3>
<p>Following frames are supported and return a reference to a hash. The list shows which keys can be found in the returned hash:</p>
<dl> 
<dt>AENC : Audio encryption</dt> 
<dd> <pre>  Keys: URL, Preview start, Preview length, _Data
    </pre> </dd> 
<dt>APIC : Attached picture</dt> 
<dd> <pre>  Keys: MIME type, Picture Type, Description, _Data
    </pre> </dd> 
<dt>COMM : Comments</dt> 
<dd> <pre>  Keys: Language, Description, Text
    </pre> </dd> 
<dt>COMR : Commercial frame</dt> 
<dd> <pre>  Keys: Price, Valid until, URL, Received as, Name of Seller, Description, MIME type, _Logo
    </pre> </dd> 
<dt>ENCR : Encryption method registration</dt> 
<dd> <pre>  Keys: Owner ID, Method symbol, _Data
    </pre> </dd> 
<dt>GEOB : General encapsulated object</dt> 
<dd> <pre>  Keys: MIME type, Filename, Description, _Data
    </pre> </dd> 
<dt>GRID : Group identification registration</dt> 
<dd> <pre>  Keys: Owner, Symbol, _Data
    </pre> </dd> 
<dt>LINK : Linked information</dt> 
<dd> <pre>  Keys: ID, URL, Text
    </pre> </dd> 
<dt>OWNE : Ownership frame</dt> 
<dd> <pre>  Keys: Price payed, Date of purchase, Text
    </pre> </dd> 
<dt>POPM : Popularimeter</dt> 
<dd> <pre>  Keys: URL, Rating, Counter
    </pre> </dd> 
<dt>PRIV : Private frame</dt> 
<dd> <pre>  Keys: Text, _Data
    </pre> </dd> 
<dt>RBUF : Recommended buffer size</dt> 
<dd> <pre>  Keys: Buffer size, Embedded info flag, Offset to next tag
    </pre> </dd> 
<dt>RVRB : Reverb</dt> 
<dd> <pre>  Keys: Reverb left (ms), Reverb right (ms), Reverb bounces (left), Reverb bounces (right), Reverb feedback (left to left), Reverb feedback (left to right), Reverb feedback (right to right), Reverb feedback (right to left), Premix left to right, Premix right to left
    </pre> </dd> 
<dt>SYTC : Synchronized tempo codes</dt> 
<dd> <pre>  Keys: Time Stamp Format, _Data
    </pre> </dd> 
<dt>TXXX : User defined text information frame</dt> 
<dd> <pre>  Keys: Description, Text
    </pre> </dd> 
<dt>UFID : Unique file identifier</dt> 
<dd> <pre>  Keys: Text, _Data
    </pre> </dd> 
<dt>USER : Terms of use</dt> 
<dd> <pre>  Keys: Language, Text
    </pre> </dd> 
<dt>USLT : Unsychronized lyric/text transcription</dt> 
<dd> <pre>  Keys: Language, Description, Text
    </pre> </dd> 
<dt>WXXX : User defined URL link frame</dt> 
<dd> <pre>  Keys: Description, URL
    </pre> </dd>
</dl> <h3>List of Other Frames</h3>
<p>Following frames are only supported in raw mode:</p>
<dl> 
<dt>CRM : Encrypted meta frame</dt> 
 
<dt>EQUA : Equalization</dt> 
 
<dt>ETCO : Event timing codes</dt> 
 
<dt>LNK : Linked information</dt> 
 
<dt>MLLT : MPEG location lookup table</dt> 
 
<dt>PIC : Attached picture</dt> 
 
<dt>POSS : Position synchronisation frame</dt> 
 
<dt>RVAD : Relative volume adjustment</dt> 
 
<dt>SYLT : Synchronized lyric/text</dt> 

</dl> <h2>SEE ALSO</h2>
<p>MP3::Tag, MP3::Tag::ID3v2</p>
