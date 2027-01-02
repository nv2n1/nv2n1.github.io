---
title: "MIDI::Event(3)"
name: "midi-event"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi-event/"
description: "MIDI::Event – MIDI events"
---

<p>MIDI::Event – MIDI events</p> <h2>SYNOPSIS</h2>
<pre><code>  # Dump a MIDI file's text events
  die "No filename" unless @ARGV;
  use MIDI;  # which "use"s MIDI::Event;
  MIDI::Opus-&gt;new( {
     "from_file" =&gt; $ARGV[0],
     "exclusive_event_callback" =&gt; sub{print "$_[2]\n"},
     "include" =&gt; \@MIDI::Event::Text_events
   } ); # These options percolate down to MIDI::Event::decode
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>Functions and lists to do with MIDI events and MIDI event structures.</p>
<p>An event is a list, like:</p>

<pre>  ( 'note_on', 141, 4, 50, 64 )
</pre>
<p>where the first element is the event name, the second is the delta-time, and the remainder are further parameters, per the event-format specifications below.</p>
<p>An <i>event structure</i> is a list of references to such events -- a &quot;LoL&quot;. If you don't know how to deal with LoLs, you <i>must</i> read perllol.</p> <h2>GOODIES</h2>
<p>For your use in code (as in the code in the Synopsis), this module provides a few lists:</p>
<dl> 
<dt>@MIDI_events</dt> 
<dd>a list of all &quot;MIDI events&quot; AKA voice events -- e.g., 'note_on'</dd> 
<dt>@Text_events</dt> 
<dd>a list of all text meta-events -- e.g., 'track_name'</dd> 
<dt>@Nontext_meta_events</dt> 
<dd>all other meta-events (plus 'raw_data' and F-series events like 'tune_request').</dd> 
<dt>@Meta_events</dt> 
<dd>the combination of Text_events and Nontext_meta_events.</dd> 
<dt>@All_events</dt> 
<dd>the combination of all the above lists.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>This module provides three functions of interest, which all act upon event structures. As an end user, you probably don't need to use any of these directly, but note that options you specify for MIDI::Opus-&gt;new with a from_file or from_handle options will percolate down to these functions; so you should understand the options for the first two of the below functions. (The casual user should merely skim this section.)</p>
<dl> 
<dt>MIDI::Event::decode( \$data, { ...options... } )</dt> 
<dd>This takes a <i>reference</i> to binary MIDI data and decodes it into a new event structure (a LoL), a <i>reference</i> to which is returned. Options are:</dd>
</dl> <dl> 
<dt>'include' =&gt; LISTREF</dt> 
<dd><i>If specified</i>, listref is interpreted as a reference to a list of event names (e.g., 'cue_point' or 'note_off') such that only these events will be parsed from the binary data provided. Events whose names are NOT in this list will be ignored -- i.e., they won't end up in the event structure, and they won't be each passed to any callbacks you may have specified.</dd> 
<dt>'exclude' =&gt; LISTREF</dt> 
<dd><i>If specified</i>, listref is interpreted as a reference to a list of event names (e.g., 'cue_point' or 'note_off') that will NOT be parsed from the binary stream; they'll be ignored -- i.e., they won't end up in the event structure, and they won't be passed to any callbacks you may have specified. Don't specify both an include and an exclude list. And if you specify <i>neither</i>, all events will be decoded -- this is what you probably want most of the time. I've created this include/exclude functionality mainly so you can scan a file rather efficiently for just a few specific event types, e.g., just text events, or just sysexes.</dd> 
<dt>'no_eot_magic' =&gt; 0 or 1</dt> 
<dd>See the description of 'end_track', in &quot;EVENTS&quot;, below.</dd> 
<dt>'event_callback' =&gt; CODEREF</dt> 
<dd>If defined, the code referred to (whether as &quot;\&amp;wanted&quot; or as &quot;sub { BLOCK }&quot;) is called on every event after it's been parsed into an event list (and any EOT magic performed), but before it's added to the event structure. So if you want to alter the event stream on the way to the event structure (which counts as deep voodoo), define 'event_callback' and have it modify its @_.</dd> 
<dt>'exclusive_event_callback' =&gt; CODEREF</dt> 
<dd>Just like 'event_callback'; but if you specify this, the callback is called <i>instead</i> of adding the events to the event structure. (So the event structure returned by <b>decode()</b> at the end will always be empty.) Good for cases like the text dumper in the Synopsis, above.</dd>
</dl> 
<dl> 
<dt>MIDI::Event::encode( \@events, {...options...})</dt> 
<dd>This takes a <i>reference</i> to an event structure (a LoL) and encodes it as binary data, which it returns a <i>reference</i> to. Options:</dd>
</dl> <dl> 
<dt>'unknown_callback' =&gt; CODEREF</dt> 
<dd>If this is specified, it's interpreted as a reference to a subroutine to be called when an unknown event name (say, 'macro_10' or something), is seen by <b>encode()</b>. The function is fed all of the event (its name, delta-time, and whatever parameters); the return value of this function is added to the encoded data stream -- so if you don't want to add anything, be sure to return ''. <p>If no 'unknown_callback' is specified, <b>encode()</b> will &quot;warn&quot; (well, &quot;carp&quot;) of the unknown event. To merely block that, just set 'unknown_callback' to &quot;sub{return('')}&quot;</p> </dd> 
<dt>'no_eot_magic' =&gt; 0 or 1</dt> 
<dd>Determines whether a track-final 0-length text event is encoded as a end-track event -- since a track-final 0-length text event probably started life as an end-track event read in by <b>decode()</b>, above.</dd> 
<dt>'never_add_eot' =&gt; 0 or 1</dt> 
<dd>If 1, &quot;encode()&quot; never ever <i>adds</i> an end-track (EOT) event to the encoded data generated unless it's <i>explicitly</i> there as an 'end_track' in the given event structure. You probably don't ever need this unless you're encoding for <i>straight</i> writing to a MIDI port, instead of to a file.</dd> 
<dt>'no_running_status' =&gt; 0 or 1</dt> 
<dd>If 1, disables MIDI's &quot;running status&quot; compression. Probably never necessary unless you need to feed your MIDI data to a strange old sequencer that doesn't understand running status.</dd>
</dl> <p>Note: If you're encoding just a single event at a time or less than a whole trackful in any case, then you probably want something like:</p>

<pre>          $data_r = MIDI::Event::encode(
            [
              [ 'note_on', 141, 4, 50, 64 ]
            ],
            { 'never_add_eot' =&gt; 1} );
</pre>
<p>which just encodes that one event <i>as</i> an event structure of one event -- i.e., an LoL that's just a list of one list.</p>
<p>But note that running status will not always apply when you're encoding less than a whole trackful at a time, since running status works only within a LoL encoded all at once. This'll result in non-optimally compressed, but still effective, encoding.</p> <dl> 
<dt><b>MIDI::Event::copy_structure()</b></dt> 
<dd>This takes a <i>reference</i> to an event structure, and returns a <i>reference</i> to a copy of it. If you're thinking about using this, you probably should want to use the more straightforward  <pre>          $track2 = $track-&gt;copy
    </pre> <p>instead. But it's here if you happen to need it.</p> </dd>
</dl> <h2>EVENTS AND THEIR DATA TYPES</h2> <h3>DATA TYPES</h3>
<p>Events use these data types:</p>
<dl> 
<dt>channel = a value 0 to 15</dt> 
 
<dt>note = a value 0 to 127</dt> 
 
<dt>dtime = a value 0 to 268,435,455 (0x0FFFFFFF)</dt> 
 
<dt>velocity = a value 0 to 127</dt> 
 
<dt>channel = a value 0 to 15</dt> 
 
<dt>patch = a value 0 to 127</dt> 
 
<dt>sequence = a value 0 to 65,535 (0xFFFF)</dt> 
 
<dt>text = a string of 0 or more bytes of of ASCII text</dt> 
 
<dt>raw = a string of 0 or more bytes of binary data</dt> 
 
<dt>pitch_wheel = a value -8192 to 8191 (0x1FFF)</dt> 
 
<dt>song_pos = a value 0 to 16,383 (0x3FFF)</dt> 
 
<dt>song_number = a value 0 to 127</dt> 
 
<dt>tempo = microseconds, a value 0 to 16,777,215 (0x00FFFFFF)</dt> 

</dl>
<p>For data types not defined above, (e.g., <i>sf</i> and <i>mi</i> for 'key_signature'), consult MIDI::Filespec and/or the source for &quot;MIDI::Event.pm&quot;. And if you don't see it documented, it's probably because I don't understand it, so you'll have to consult a real MIDI reference.</p> <h3>EVENTS</h3>
<p>And these are the events:</p>
<dl> 
<dt>('note_off', <i>dtime</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>)</dt> 
 
<dt>('note_on', <i>dtime</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>)</dt> 
 
<dt>('key_after_touch', <i>dtime</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>)</dt> 
 
<dt>('control_change', <i>dtime</i>, <i>channel</i>, <i>controller(0-127)</i>, <i>value(0-127)</i>)</dt> 
 
<dt>('patch_change', <i>dtime</i>, <i>channel</i>, <i>patch</i>)</dt> 
 
<dt>('channel_after_touch', <i>dtime</i>, <i>channel</i>, <i>velocity</i>)</dt> 
 
<dt>('pitch_wheel_change', <i>dtime</i>, <i>channel</i>, <i>pitch_wheel</i>)</dt> 
 
<dt>('set_sequence_number', <i>dtime</i>, <i>sequence</i>)</dt> 
 
<dt>('text_event', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('copyright_text_event', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('track_name', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('instrument_name', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('lyric', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('marker', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('cue_point', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_08', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_09', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0a', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0b', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0c', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0d', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0e', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0f', <i>dtime</i>, <i>text</i>)</dt> 
 
<dt>('end_track', <i>dtime</i>)</dt> 
 
<dt>('set_tempo', <i>dtime</i>, <i>tempo</i>)</dt> 
 
<dt>('smpte_offset', <i>dtime</i>, <i>hr</i>, <i>mn</i>, <i>se</i>, <i>fr</i>, <i>ff</i>)</dt> 
 
<dt>('time_signature', <i>dtime</i>, <i>nn</i>, <i>dd</i>, <i>cc</i>, <i>bb</i>)</dt> 
 
<dt>('key_signature', <i>dtime</i>, <i>sf</i>, <i>mi</i>)</dt> 
 
<dt>('sequencer_specific', <i>dtime</i>, <i>raw</i>)</dt> 
 
<dt>('raw_meta_event', <i>dtime</i>, <i>command</i>(0-255), <i>raw</i>)</dt> 
 
<dt>('sysex_f0', <i>dtime</i>, <i>raw</i>)</dt> 
 
<dt>('sysex_f7', <i>dtime</i>, <i>raw</i>)</dt> 
 
<dt>('song_position', <i>dtime</i>)</dt> 
 
<dt>('song_select', <i>dtime</i>, <i>song_number</i>)</dt> 
 
<dt>('tune_request', <i>dtime</i>)</dt> 
 
<dt>('raw_data', <i>dtime</i>, <i>raw</i>)</dt> 

</dl>
<p>Three of the above events are represented a bit oddly from the point of view of the file spec:</p>
<p>The parameter <i>pitch_wheel</i> for 'pitch_wheel_change' is a value -8192 to 8191, although the actual encoding of this is as a value 0 to 16,383, as per the spec.</p>
<p>Sysex events are represented as either 'sysex_f0' or 'sysex_f7', depending on the status byte they are encoded with.</p>
<p>'end_track' is a bit stranger, in that it is almost never actually found, or needed. When the MIDI decoder sees an EOT (i.e., an end-track status: FF 2F 00) with a delta time of 0, it is <i>ignored</i>! If in the unlikely event that it has a nonzero delta-time, it's decoded as a 'text_event' with whatever that delta-time is, and a zero-length text parameter. (This happens before the 'event_callback' or 'exclusive_event_callback' callbacks are given a crack at it.) On the encoding side, an EOT is added to the end of the track as a normal part of the encapsulation of track data.</p>
<p>I chose to add this special behavior so that you could add events to the end of a track without having to work around any track-final 'end_track' event.</p>
<p>However, if you set &quot;no_eot_magic&quot; as a decoding parameter, none of this magic happens on the decoding side -- 'end_track' is decoded just as it is.</p>
<p>And if you set &quot;no_eot_magic&quot; as an encoding parameter, then a track-final 0-length 'text_event' with non-0 delta-times is left as is. Normally, such an event would be converted from a 'text_event' to an 'end_track' event with thath delta-time.</p>
<p>Normally, no user needs to use the &quot;no_eot_magic&quot; option either in encoding or decoding. But it is provided in case you need your event LoL to be an absolutely literal representation of the binary data, and/or vice versa.</p> <h2>MIDI BNF</h2>
<p>For your reference (if you can make any sense of it), here is a copy of the MIDI BNF, as I found it in a text file that's been floating around the Net since the late 1980s.</p>
<p>Note that this seems to describe MIDI events as they can occur in MIDI-on-the-wire. I <i>think</i> that realtime data insertion (i.e., the ability to have &lt;realtime byte&gt;s popping up in the <i>middle</i> of messages) is something that can't happen in MIDI files.</p>
<p>In fact, this library, as written, <i>can't</i> correctly parse MIDI data that has such realtime bytes inserted in messages. Nor does it support representing such insertion in a MIDI event structure that's encodable for writing to a file. (Although you could theoretically represent events with embedded &lt;realtime byte&gt;s as just &quot;raw_data&quot; events; but then, you can always stow anything at all in a &quot;raw_data&quot; event.)</p>

<pre> 1.  &lt;MIDI Stream&gt; ::=           &lt;MIDI msg&gt; &lt; MIDI Stream&gt;
 2.  &lt;MIDI msg&gt; ::=              &lt;sys msg&gt; | &lt;chan msg&gt;
 3.  &lt;chan msg&gt; ::=              &lt;chan 1byte msg&gt; |
                                 | &lt;chan 2byte msg&gt;
 4.  &lt;chan 1byte msg&gt; ::=        &lt;chan stat1 byte&gt; &lt;data singlet&gt;
                                   &lt;running singlets&gt;
 5.  &lt;chan 2byte msg&gt; ::=        &lt;chan stat2 byte&gt; &lt;data pair&gt;
                                   &lt;running pairs&gt;
 6.  &lt;chan stat1 byte&gt; ::=       &lt;chan voice stat1 nibble&gt;
                                   &lt;hex nibble&gt;
 7.  &lt;chan stat2 byte&gt; ::=       &lt;chan voice stat2 nibble&gt;
                                   &lt;hex nibble&gt;
 8.  &lt;chan voice stat1 nyble&gt;::= C | D
 9.  &lt;chan voice stat2 nyble&gt;::= 8 | 9 | A | B | E
 10. &lt;hex nyble&gt; ::=             0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
                                 | 8 | 9 | A | B | C | D | E | F
 11. &lt;data pair&gt; ::=             &lt;data singlet&gt; &lt;data singlet&gt;
 12. &lt;data singlet&gt; ::=          &lt;realtime byte&gt; &lt;data singlet&gt; |
                                 | &lt;data byte&gt;
 13. &lt;running pairs&gt; ::=         &lt;empty&gt; | &lt;data pair&gt; &lt;running pairs&gt;
 14. &lt;running singlets&gt; ::=      &lt;empty&gt; |
                                 | &lt;data singlet&gt; &lt;running singlets&gt;
 15. &lt;data byte&gt; ::=             &lt;data MSD&gt; &lt;hex nyble&gt;
 16. &lt;data MSD&gt; ::=              0 | 1 | 2 | 3 | 4 | 5 | 6 | 7
 17. &lt;realtime byte&gt; ::=         F8 | FA | FB | FC | FE | FF
 18. &lt;sys msg&gt; ::=               &lt;sys common msg&gt; |
                                 | &lt;sysex msg&gt; |
                                 | &lt;sys realtime msg&gt;
 19. &lt;sys realtime msg&gt; ::=      &lt;realtime byte&gt;
 20. &lt;sysex msg&gt; ::=             &lt;sysex data byte&gt;
                                   &lt;data singlet&gt; &lt;running singlets&gt;
                                   &lt;eox byte&gt;
 21. &lt;sysex stat byte&gt; ::=       F0
 22. &lt;eox byte&gt; ::=              F7
 23. &lt;sys common msg&gt; ::=        &lt;song position msg&gt; |
                                 | &lt;song select msg&gt; |
                                 | &lt;tune request&gt;
 24. &lt;tune request&gt; ::=          F6
 25. &lt;song position msg&gt; ::=     &lt;song position stat byte&gt;
                                   &lt;data pair&gt;
 26. &lt;song select msg&gt; ::=       &lt;song select stat byte&gt;
                                   &lt;data singlet&gt;
 27. &lt;song position stat byte&gt;::=F2
 28. &lt;song select stat byte&gt; ::= F3
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2005 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; (Except the BNF -- who knows who's behind that.)</p>
