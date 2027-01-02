---
title: "MIDI::Score(3)"
name: "midi-score"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi-score/"
description: "MIDI::Score – MIDI scores"
---

<p>MIDI::Score – MIDI scores</p> <h2>SYNOPSIS</h2>
<pre><code>  # it's a long story; see below</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to do with MIDI scores. It is used as the basis for all the functions in MIDI::Simple. (Incidentally, MIDI::Opus's <b>draw()</b> method also uses some of the functions in here.)</p>
<p>Whereas the events in a MIDI event structure are items whose timing is expressed in delta-times, the timing of items in a score is expressed as an absolute number of ticks from the track's start time. Moreover, pairs of 'note_on' and 'note_off' events in an event structure are abstracted into a single 'note' item in a score structure.</p>
<p>'note' takes the following form:</p>

<pre> ('note_on', start_time, duration, channel, note, velocity)
</pre>
<p>The problem that score structures are meant to solve is that 1) people definitely don't think in delta-times -- they think in absolute times or in structures based on that (like 'time from start of measure'); 2) people think in notes, not note_on and note_off events.</p>
<p>So, given this event structure:</p>

<pre> ['text_event', 0, 'www.ely.anglican.org/parishes/camgsm/chimes.html'],
 ['text_event', 0, 'Lord through this hour/ be Thou our guide'],
 ['text_event', 0, 'so, by Thy power/ no foot shall slide'],
 ['patch_change', 0, 1, 8],
 ['note_on', 0, 1, 25, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 29, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 27, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 20, 96],
 ['note_off', 192, 0, 1, 0],
 ['note_on', 0, 1, 25, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 27, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 29, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 25, 96],
 ['note_off', 192, 0, 1, 0],
 ['note_on', 0, 1, 29, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 25, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 27, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 20, 96],
 ['note_off', 192, 0, 1, 0],
 ['note_on', 0, 1, 20, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 27, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 29, 96],
 ['note_off', 96, 0, 1, 0],
 ['note_on', 0, 1, 25, 96],
 ['note_off', 192, 0, 1, 0],
</pre>
<p>here is the corresponding score structure:</p>

<pre> ['text_event', 0, 'www.ely.anglican.org/parishes/camgsm/chimes.html'],
 ['text_event', 0, 'Lord through this hour/ be Thou our guide'],
 ['text_event', 0, 'so, by Thy power/ no foot shall slide'],
 ['patch_change', 0, 1, 8],
 ['note', 0, 96, 1, 25, 96],
 ['note', 96, 96, 1, 29, 96],
 ['note', 192, 96, 1, 27, 96],
 ['note', 288, 192, 1, 20, 96],
 ['note', 480, 96, 1, 25, 96],
 ['note', 576, 96, 1, 27, 96],
 ['note', 672, 96, 1, 29, 96],
 ['note', 768, 192, 1, 25, 96],
 ['note', 960, 96, 1, 29, 96],
 ['note', 1056, 96, 1, 25, 96],
 ['note', 1152, 96, 1, 27, 96],
 ['note', 1248, 192, 1, 20, 96],
 ['note', 1440, 96, 1, 20, 96],
 ['note', 1536, 96, 1, 27, 96],
 ['note', 1632, 96, 1, 29, 96],
 ['note', 1728, 192, 1, 25, 96]
</pre>
<p>Note also that scores aren't crucially ordered. So this:</p>

<pre> ['note', 768, 192, 1, 25, 96],
 ['note', 960, 96, 1, 29, 96],
 ['note', 1056, 96, 1, 25, 96],
</pre>
<p>means the same thing as:</p>

<pre> ['note', 960, 96, 1, 29, 96],
 ['note', 768, 192, 1, 25, 96],
 ['note', 1056, 96, 1, 25, 96],
</pre>
<p>The only exception to this is in the case of things like:</p>

<pre> ['patch_change', 200,     2, 15],
 ['note',         200, 96, 2, 25, 96],
</pre>
<p>where two (or more) score items happen <i>at the same time</i> and where one affects the meaning of the other.</p> <h2>WHAT CAN BE IN A SCORE</h2>
<p>Besides the new score structure item &quot;note&quot; (covered above), the possible contents of a score structure can be summarized thus: Whatever can appear in an event structure can appear in a score structure, save that its second parameter denotes not a delta-time in ticks, but instead denotes the absolute number of ticks from the start of the track.</p>
<p>To avoid the long periphrase &quot;items in a score structure&quot;, I will occasionally refer to items in a score structure as &quot;notes&quot;, whether or not they are actually &quot;note&quot; commands. This leaves &quot;event&quot; to unambiguously denote items in an event structure.</p>
<p>These, below, are all the items that can appear in a score. This is basically just a repetition of the table in MIDI::Event, with starttime substituting for dtime -- so refer to MIDI::Event for an explanation of what the data types (like &quot;velocity&quot; or &quot;pitch_wheel&quot;). As far as order, the first items are generally the most important:</p>
<dl> 
<dt>('note', <i>starttime</i>, <i>duration</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>)</dt> 
 
<dt>('key_after_touch', <i>starttime</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>)</dt> 
 
<dt>('control_change', <i>starttime</i>, <i>channel</i>, <i>controller(0-127)</i>, <i>value(0-127)</i>)</dt> 
 
<dt>('patch_change', <i>starttime</i>, <i>channel</i>, <i>patch</i>)</dt> 
 
<dt>('channel_after_touch', <i>starttime</i>, <i>channel</i>, <i>velocity</i>)</dt> 
 
<dt>('pitch_wheel_change', <i>starttime</i>, <i>channel</i>, <i>pitch_wheel</i>)</dt> 
 
<dt>('set_sequence_number', <i>starttime</i>, <i>sequence</i>)</dt> 
 
<dt>('text_event', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('copyright_text_event', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('track_name', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('instrument_name', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('lyric', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('marker', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('cue_point', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_08', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_09', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0a', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0b', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0c', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0d', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0e', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('text_event_0f', <i>starttime</i>, <i>text</i>)</dt> 
 
<dt>('end_track', <i>starttime</i>)</dt> 
 
<dt>('set_tempo', <i>starttime</i>, <i>tempo</i>)</dt> 
 
<dt>('smpte_offset', <i>starttime</i>, <i>hr</i>, <i>mn</i>, <i>se</i>, <i>fr</i>, <i>ff</i>)</dt> 
 
<dt>('time_signature', <i>starttime</i>, <i>nn</i>, <i>dd</i>, <i>cc</i>, <i>bb</i>)</dt> 
 
<dt>('key_signature', <i>starttime</i>, <i>sf</i>, <i>mi</i>)</dt> 
 
<dt>('sequencer_specific', <i>starttime</i>, <i>raw</i>)</dt> 
 
<dt>('raw_meta_event', <i>starttime</i>, <i>command</i>(0-255), <i>raw</i>)</dt> 
 
<dt>('sysex_f0', <i>starttime</i>, <i>raw</i>)</dt> 
 
<dt>('sysex_f7', <i>starttime</i>, <i>raw</i>)</dt> 
 
<dt>('song_position', <i>starttime</i>)</dt> 
 
<dt>('song_select', <i>starttime</i>, <i>song_number</i>)</dt> 
 
<dt>('tune_request', <i>starttime</i>)</dt> 
 
<dt>('raw_data', <i>starttime</i>, <i>raw</i>)</dt> 

</dl> <h2>FUNCTIONS</h2>
<p>This module provides these functions:</p>
<dl> 
<dt>$score2_r = MIDI::Score::copy_structure($score_r)</dt> 
<dd>This takes a <i>reference</i> to a score structure, and returns a <i>reference</i> to a copy of it. Example usage:  <pre>          @new_score = @{ MIDI::Score::copy_structure( \@old_score ) };
    </pre> </dd> 
<dt>$events_r = MIDI::Score::score_r_to_events_r( $score_r )</dt> 
 
<dt>($events_r, $ticks) = MIDI::Score::score_r_to_events_r( $score_r )</dt> 
<dd>This takes a <i>reference</i> to a score structure, and converts it to an event structure, which it returns a <i>reference</i> to. In list context, also returns a second value, a count of the number of ticks that structure takes to play (i.e., the end-time of the temporally last item).</dd> 
<dt>$score2_r = MIDI::Score::sort_score_r( $score_r)</dt> 
<dd>This takes a <i>reference</i> to a score structure, and returns a <i>reference</i> to a sorted (by time) copy of it. Example usage:  <pre>          @sorted_score = @{ MIDI::Score::sort_score_r( \@old_score ) };
    </pre> </dd> 
<dt>$score_r = MIDI::Score::events_r_to_score_r( $events_r )</dt> 
 
<dt>($score_r, $ticks) = MIDI::Score::events_r_to_score_r( $events_r )</dt> 
<dd>This takes a <i>reference</i> to an event structure, converts it to a score structure, which it returns a <i>reference</i> to. If called in list context, also returns a count of the number of ticks that structure takes to play (i.e., the end-time of the temporally last item).</dd> 
<dt>$ticks = MIDI::Score::score_r_time( $score_r )</dt> 
<dd>This takes a <i>reference</i> to a score structure, and returns a count of the number of ticks that structure takes to play (i.e., the end-time of the temporally last item).</dd> 
<dt>MIDI::Score::dump_score( $score_r )</dt> 
<dd>This dumps (via &quot;print&quot;) a text representation of the contents of the event structure you pass a reference to.</dd> 
<dt>MIDI::Score::quantize( $score_r )</dt> 
<dd>This takes a <i>reference</i> to a score structure, performs a grid quantize on all events, returning a new score reference with new quantized events. Two parameters to the method are: 'grid': the quantization grid, and 'durations': whether or not to also quantize event durations (default off). <p>When durations of note events are quantized, they can get 0 duration. These events are <i>not dropped</i> from the returned score, and it is the responsibility of the caller to deal with them.</p> </dd> 
<dt>MIDI::Score::skyline( $score_r )</dt> 
<dd>This takes a <i>reference</i> to a score structure, performs skyline (create a monophonic track by extracting the event with highest pitch at unique onset times) on the score, returning a new score reference. The parameters to the method is: 'clip': whether durations of events are preserved or possibly clipped and modified. <p>To explain this, consider the following (from Bach 2 part invention no.6 in E major):</p>  <pre>     |------e------|-------ds--------|-------d------|...
|****--E-----|-------Fs-------|------Gs-----|...
    </pre> <p>Without duration cliping, the skyline is E, Fs, Gs...</p> <p>With duration clipping, the skyline is E, e, ds, d..., where the duration of E is clipped to just the * portion above</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; (until 2010)</p>
<p>Darrell Conklin &quot;conklin@cpan.org&quot; (from 2010)</p>
