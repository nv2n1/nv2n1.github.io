---
title: "MIDI::Track(3)"
name: "midi-track"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi-track/"
description: "MIDI::Track – functions and methods for MIDI tracks"
---

<p>MIDI::Track -- functions and methods for MIDI tracks</p> <h2>SYNOPSIS</h2>
<pre><code> use MIDI; # ...which "use"s MIDI::Track et al
 $taco_track = MIDI::Track-&gt;new;
 $taco_track-&gt;events(
  ['text_event', 0, "I like tacos!"],
  ['note_on',    0, 4, 50, 96 ],
  ['note_off', 300, 4, 50, 96 ],
 );
 $opus = MIDI::Opus-&gt;new(
  {  'format' =&gt; 0,  'ticks' =&gt; 240,  'tracks' =&gt; [ $taco_track ] }
 );
   ...etc...</code></pre><h2>DESCRIPTION</h2>
<p>MIDI::Track provides a constructor and methods for objects representing a MIDI track. It is part of the MIDI suite.</p>
<p>MIDI tracks have, currently, three attributes: a type, events, and data. Almost all tracks you'll ever deal with are of type &quot;MTrk&quot;, and so this is the type by default. Events are what make up an MTrk track. If a track is not of type MTrk, or is an unparsed MTrk, then it has (or better have!) data.</p>
<p>When an MTrk track is encoded, if there is data defined for it, that's what's encoded (and &quot;encoding data&quot; means just passing it thru untouched). Note that this happens even if the data defined is &quot;&quot; (but it won't happen if the data is undef). However, if there's no data defined for the MTrk track (as is the general case), then the track's events are encoded, via a call to &quot;MIDI::Event::encode&quot;.</p>
<p>(If neither events not data are defined, it acts as a zero-length track.)</p>
<p>If a non-MTrk track is encoded, its data is encoded. If there's no data for it, it acts as a zero-length track.</p>
<p>In other words, 1) events are meaningful only in an MTrk track, 2) you probably don't want both data and events defined, and 3) 99.999% of the time, just worry about events in MTrk tracks, because that's all you ever want to deal with anyway.</p> <h2>CONSTRUCTOR AND METHODS</h2>
<p>MIDI::Track provides...</p>
<dl> 
<dt>the constructor MIDI::Track-&gt;new({ ...options... })</dt> 
<dd>This returns a new track object. By default, the track is of type MTrk, which is probably what you want. The options, which are optional, is an anonymous hash. There are four recognized options: &quot;data&quot;, which sets the data of the new track to the string provided; &quot;type&quot;, which sets the type of the new track to the string provided; &quot;events&quot;, which sets the events of the new track to the contents of the list-reference provided (i.e., a reference to a LoL -- see perllol for the skinny on LoLs); and &quot;events_r&quot;, which is an exact synonym of &quot;events&quot;.</dd> 
<dt>the method $new_track = $track-&gt;copy</dt> 
<dd>This duplicates the contents of the given track, and returns the duplicate. If you are unclear on why you may need this function, consider:  <pre>          $funk  = MIDI::Opus-&gt;new({'from_file' =&gt; 'funk1.mid'});
          $samba = MIDI::Opus-&gt;new({'from_file' =&gt; 'samba1.mid'});
          
          $bass_track = ( $funk-&gt;tracks )[-1]; # last track
          push(@{ $samba-&gt;tracks_r }, $bass_track );
               # make it the last track
          
          &amp;funk_it_up(  ( $funk-&gt;tracks )[-1]  );
               # modifies the last track of $funk
          &amp;turn_it_out(  ( $samba-&gt;tracks )[-1]  );
               # modifies the last track of $samba
          
          $funk-&gt;write_to_file('funk2.mid');
          $samba-&gt;write_to_file('samba2.mid');
          exit;
    </pre> <p>So you have your routines funk_it_up and turn_it_out, and they each modify the track they're applied to in some way. But the problem is that the above code probably does not do what you want -- because the last track-object of $funk and the last track-object of $samba are the <i>same object</i>. An object, you may be surprised to learn, can be in different opuses at the same time -- which is fine, except in cases like the above code. That's where you need to do copy the object. Change the above code to read:</p>  <pre>          push(@{ $samba-&gt;tracks_r }, $bass_track-&gt;copy );
    </pre> <p>and what you want to happen, will.</p> <p>Incidentally, this potential need to copy also occurs with opuses (and in fact any reference-based data structure, altho opuses and tracks should cover almost all cases with MIDI stuff), which is why there's $opus-&gt;copy, for copying entire opuses.</p> <p>(If you happen to need to copy a single event, it's just $new = [@$old] ; and if you happen to need to copy an event structure (LoL) outside of a track for some reason, use MIDI::Event::copy_structure.)</p> </dd> 
<dt>track-&gt;skyline({ ...options... })</dt> 
<dd>skylines the entire track. Modifies the track. See MIDI::Score for documentation on skyline</dd> 
<dt>track-&gt;skyline({ ...options... })</dt> 
<dd>skylines the entire track. Modifies the track. See MIDI::Score for documentation on skyline</dd> 
<dt>the method $track-&gt;events( @events )</dt> 
<dd>Returns the list of events in the track, possibly after having set it to @events, if specified and not empty. (If you happen to want to set the list of events to an empty list, for whatever reason, you have to use &quot;$track-&gt;events_r([])&quot;.) <p>In other words: $track-&gt;events(@events) is how to set the list of events (assuming @events is not empty), and @events = $track-&gt;events is how to read the list of events.</p> </dd> 
<dt>the method $track-&gt;events_r( $event_r )</dt> 
<dd>Returns a reference to the list of events in the track, possibly after having set it to $events_r, if specified. Actually, &quot;$events_r&quot; can be any listref to a LoL, whether it comes from a scalar as in $some_events_r, or from something like &quot;[@events]&quot;, or just plain old &quot;\@events&quot; <p>Originally $track-&gt;events was the only way to deal with events, but I added $track-&gt;events_r to make possible 1) setting the list of events to (), for whatever that's worth, and 2) so you can directly manipulate the track's events, without having to <i>copy</i> the list of events (which might be tens of thousands of elements long) back and forth. This way, you can say:</p>  <pre>          $events_r = $track-&gt;events_r();
          @some_stuff = splice(@$events_r, 4, 6);
    </pre> <p>But if you don't know how to deal with listrefs outside of LoLs, that's OK, just use $track-&gt;events.</p> </dd> 
<dt>the method $track-&gt;type( 'MFoo' )</dt> 
<dd>Returns the type of $track, after having set it to 'MFoo', if provided. You probably won't ever need to use this method, other than in a context like:  <pre>          if( $track-&gt;type eq 'MTrk' ) { # The usual case
            give_up_the_funk($track);
          } # Else just keep on walkin'!
    </pre> <p>Track types must be 4 bytes long; see MIDI::Filespec for details.</p> </dd> 
<dt>the method $track-&gt;data( $kooky_binary_data )</dt> 
<dd>Returns the data from $track, after having set it to $kooky_binary_data, if provided -- even if it's zero-length! You probably won't ever need to use this method. For your information, $track-&gt;data(undef) is how to undefine the data for a track.</dd> 
<dt>the method $track-&gt;new_event('event', ...parameters... )</dt> 
<dd>This adds the event ('event', ...parameters...) to the end of the event list for $track. It's just sugar for:  <pre>          push( @{$this_track-&gt;events_r}, [ 'event', ...params... ] )
    </pre> <p>If you want anything other than the equivalent of that, like some kinda <b>splice()</b>, then do it yourself with $track-&gt;events_r or $track-&gt;events.</p> </dd> 
<dt>the method $track-&gt;dump({ ...options... })</dt> 
<dd>This dumps the track's contents for your inspection. The dump format is code that looks like Perl code that you'd use to recreate that track. This routine outputs with just &quot;print&quot;, so you can use &quot;select&quot; to change where that'll go. I intended this to be just an internal routine for use only by the method MIDI::Opus::dump, but I figure it might be useful to you, if you need to dump the code for just a given track. Read the source if you really need to know how this works.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; (until 2010)</p>
<p>Darrell Conklin &quot;conklin@cpan.org&quot; (from 2010)</p>
