---
title: "MIDI::Opus(3)"
name: "midi-opus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi-opus/"
description: "MIDI::Opus – functions and methods for MIDI opuses"
---

<p>MIDI::Opus -- functions and methods for MIDI opuses</p> <h2>SYNOPSIS</h2>
<pre><code> use MIDI; # uses MIDI::Opus et al
 foreach $one (@ARGV) {
   my $opus = MIDI::Opus-&gt;new({ 'from_file' =&gt; $one, 'no_parse' =&gt; 1 });
   print "$one has ", scalar( $opus-&gt;tracks ) " tracks\n";
 }
 exit;</code></pre><h2>DESCRIPTION</h2>
<p>MIDI::Opus provides a constructor and methods for objects representing a MIDI opus (AKA &quot;song&quot;). It is part of the MIDI suite.</p>
<p>An opus object has three attributes: a format (0 for MIDI Format 0), a tick parameter (parameter &quot;division&quot; in MIDI::Filespec), and a list of tracks objects that are the real content of that opus.</p>
<p>Be aware that options specified for the encoding or decoding of an opus may not be documented in <i>this</i> module's documentation, as they may be (and, in fact, generally are) options just passed down to the decoder/encoder in MIDI::Event -- so see MIDI::Event for an explanation of most of them, actually.</p> <h2>CONSTRUCTOR AND METHODS</h2>
<p>MIDI::Opus provides...</p>
<dl> 
<dt>the constructor MIDI::Opus-&gt;new({ ...options... })</dt> 
<dd>This returns a new opus object. The options, which are optional, is an anonymous hash. By default, you get a new format-0 opus with no tracks and a tick parameter of 96. There are six recognized options: &quot;format&quot;, to set the MIDI format number (generally either 0 or 1) of the new object; &quot;ticks&quot;, to set its ticks parameter; &quot;tracks&quot;, which sets the tracks of the new opus to the contents of the list-reference provided; &quot;tracks_r&quot;, which is an exact synonym of &quot;tracks&quot;; &quot;from_file&quot;, which reads the opus from the given filespec; and &quot;from_handle&quot;, which reads the opus from the the given filehandle reference (e.g., *STDIN{IO}), after having called <b>binmode()</b> on that handle, if that's a problem. <p>If you specify either &quot;from_file&quot; or &quot;from_handle&quot;, you probably don't want to specify any of the other options -- altho you may well want to specify options that'll get passed down to the decoder in MIDI::Event, such as &quot;'include' =&quot; ['sysex_f0', 'sysex_f7']&gt;, just for example.</p> <p>Finally, the option &quot;no_parse&quot; can be used in conjunction with either &quot;from_file&quot; or &quot;from_handle&quot;, and, if true, will block MTrk tracks' data from being parsed into MIDI events, and will leave them as track data (i.e., what you get from $track-&gt;data). This is useful if you are just moving tracks around across files (or just counting them in files, as in the code in the Synopsis, above), without having to deal with any of the events in them. (Actually, this option is implemented in code in MIDI::Track, but in a routine there that I've left undocumented, as you should access it only thru here.)</p> </dd> 
<dt>the method $new_opus = $opus-&gt;copy</dt> 
<dd>This duplicates the contents of the given opus, and returns the duplicate. If you are unclear on why you may need this function, read the documentation for the &quot;copy&quot; method in MIDI::Track.</dd> 
<dt>the method $opus-&gt;tracks( @tracks )</dt> 
<dd>Returns the list of tracks in the opus, possibly after having set it to @tracks, if specified and not empty. (If you happen to want to set the list of tracks to an empty list, for whatever reason, you have to use &quot;$opus-&gt;tracks_r([])&quot;.) <p>In other words: $opus-&gt;tracks(@tracks) is how to set the list of tracks (assuming @tracks is not empty), and @tracks = $opus-&gt;tracks is how to read the list of tracks.</p> </dd> 
<dt>the method $opus-&gt;tracks_r( $tracks_r )</dt> 
<dd>Returns a reference to the list of tracks in the opus, possibly after having set it to $tracks_r, if specified. &quot;$tracks_r&quot; can actually be any listref, whether it comes from a scalar as in $some_tracks_r, or from something like &quot;[@tracks]&quot;, or just plain old &quot;\@tracks&quot; <p>Originally $opus-&gt;tracks was the only way to deal with tracks, but I added $opus-&gt;tracks_r to make possible 1) setting the list of tracks to (), for whatever that's worth, 2) parallel structure between MIDI::Opus::tracks[_r] and MIDI::Tracks::events[_r] and 3) so you can directly manipulate the opus's tracks, without having to <i>copy</i> the list of tracks back and forth. This way, you can say:</p>  <pre>          $tracks_r = $opus-&gt;tracks_r();
          @some_stuff = splice(@$tracks_r, 4, 6);
    </pre> <p>But if you don't know how to deal with listrefs like that, that's OK, just use $opus-&gt;tracks.</p> </dd> 
<dt>the method $opus-&gt;ticks( $tick_parameter )</dt> 
<dd>Returns the tick parameter from $opus, after having set it to $tick_parameter, if provided.</dd> 
<dt>the method $opus-&gt;format( $format )</dt> 
<dd>Returns the MIDI format for $opus, after having set it to $format, if provided.</dd> 
<dt>the method $new_opus = $opus-&gt;skyline</dt> 
<dd>This skylines an $opus. It first converts the score to format 0 with the skyline result as the track. See the documentation for <b>Score::skyline()</b> and <b>Track::skyline()</b>. Original $opus is modified, use MIDI::Opus::copy if you want to take a copy first. Appearance order of concurrent events may not be preserved.</dd> 
<dt>the method $new_opus = $opus-&gt;format0</dt> 
<dd>This converts $opus to format 0 by collapsing all tracks into one. Original $opus is modified, use MIDI::Opus::copy if you want to take a copy first.</dd> 
<dt>the method $new_opus = $opus-&gt;quantize</dt> 
<dd>This grid quantizes an opus. It simply calls MIDI::Score::quantize on every track. See docs for MIDI::Score::quantize. Original opus is destroyed, use MIDI::Opus::copy if you want to take a copy first.</dd> 
<dt>the method $opus-&gt;dump( { ...options...} )</dt> 
<dd>Dumps the opus object as a bunch of text, for your perusal. Options include: &quot;flat&quot;, if true, will have each event in the opus as a tab-delimited line -- or as delimited with whatever you specify with option &quot;delimiter&quot;; <i>otherwise</i>, dump the data as Perl code that, if run, would/should reproduce the opus. For concision's sake, the track data isn't dumped, unless you specify the option &quot;dump_tracks&quot; as true.</dd> 
<dt>the method $opus-&gt;write_to_file('filespec', { ...options...} )</dt> 
<dd>Writes $opus as a MIDI file named by the given filespec. The options hash is optional, and whatever you specify as options percolates down to the calls to MIDI::Event::encode -- which see. Currently this just opens the file, calls $opus-&gt;write_to_handle on the resulting filehandle, and closes the file.</dd> 
<dt>the method $opus-&gt;write_to_handle(IOREF, { ...options...} )</dt> 
<dd>Writes $opus as a MIDI file to the IO handle you pass a reference to (example: *STDOUT{IO}). The options hash is optional, and whatever you specify as options percolates down to the calls to MIDI::Event::encode -- which see. Note that this is probably not what you'd want for sending music to &quot;/dev/sequencer&quot;, since MIDI files are not MIDI-on-the-wire.</dd> 
<dt>the method $opus-&gt;draw({ ...options...})</dt> 
<dd>This currently experimental method returns a new GD image object that's a graphic representation of the notes in the given opus. Options include: &quot;width&quot; -- the width of the image in pixels (defaults to 600); &quot;bgcolor&quot; -- a six-digit hex RGB representation of the background color for the image (defaults to $MIDI::Opus::BG_color, currently '000000'); &quot;channel_colors&quot; -- a reference to a list of colors (in six-digit hex RGB) to use for representing notes on given channels. Defaults to @MIDI::Opus::Channel_colors. This list is a list of pairs of colors, such that: the first of a pair (color N*2) is the color for the first pixel in a note on channel N; and the second (color N*2 + 1) is the color for the remaining pixels of that note. If you specify only enough colors for channels 0 to M, notes on a channels above M will use 'recycled' colors -- they will be plotted with the color for channel &quot;channel_number % M&quot; (where &quot;%&quot; = the MOD operator). <p>This means that if you specify</p>  <pre>          channel_colors =&gt; ['00ffff','0000ff']
    </pre> <p>then all the channels' notes will be plotted with an aqua pixel followed by blue ones; and if you specify</p>  <pre>          channel_colors =&gt; ['00ffff','0000ff', 'ff00ff','ff0000']
    </pre> <p>then all the <i>even</i> channels' notes will be plotted with an aqua pixel followed by blue ones, and all the <i>odd</i> channels' notes will be plotted with a purple pixel followed by red ones.</p> <p>As to what to do with the object you get back, you probably want something like:</p>  <pre>          $im = $chachacha-&gt;draw;
          open(OUT, &quot;&gt;$gif_out&quot;); binmode(OUT);
          print OUT $im-&gt;gif;
          close(OUT);
    </pre> <p>Using this method will cause a &quot;die&quot; if it can't successfully &quot;use GD&quot;.</p> <p>I emphasise that &quot;draw&quot; is expermental, and, in any case, is only meant to be a crude hack. Notably, it does not address well some basic problems: neither volume nor patch-selection (nor any notable aspects of the patch selected) are represented; pitch-wheel changes are not represented; percussion (whether on percussive patches or on channel 10) is not specially represented, as it probably should be; notes overlapping are not represented at all well.</p> </dd>
</dl> <h2>WHERE'S THE DESTRUCTOR?</h2>
<p>Because MIDI objects (whether opuses or tracks) do not contain any circular data structures, you don't need to explicitly destroy them in order to deallocate their memory. Consider this code snippet:</p>

<pre> use MIDI;
 foreach $one (@ARGV) {
   my $opus = MIDI::Opus-&gt;new({ 'from_file' =&gt; $one, 'no_parse' =&gt; 1 });
   print &quot;$one has &quot;, scalar( $opus-&gt;tracks ) &quot; tracks\n&quot;;
 }
</pre>
<p>At the end of each iteration of the foreach loop, the variable $opus goes away, along with its contents, a reference to the opus object. Since no other references to it exist (i.e., you didn't do anything like push(@All_opuses,$opus) where @All_opuses is a global), the object is automagically destroyed and its memory marked for recovery.</p>
<p>If you wanted to explicitly free up the memory used by a given opus object (and its tracks, if those tracks aren't used anywhere else) without having to wait for it to pass out of scope, just replace it with a new empty object:</p>

<pre> $opus = MIDI::Opus-&gt;new;
</pre>
<p>or replace it with anything at all -- or even just undef it:</p>

<pre> undef $opus;
</pre>
<p>Of course, in the latter case, you can't then use $opus as an opus object anymore, since it isn't one.</p> <h2>NOTE ON TICKS</h2>
<p>If you want to use &quot;negative&quot; values for ticks (so says the spec: &quot;If division is negative, it represents the division of a second represented by the delta-times in the file,[...]&quot;), then you'll want to use something like this syntax:</p>

<pre>  $opus-&gt;ticks( ( -25 &lt;&lt; 8 ) | 80 );
</pre>
<p>for bit resolution (80) at 25 f/s.</p>
<p>This is tested to work properly and produce the right header values in the resulting output file. However, it should be noted that many MIDI synthesizers don't support this header format at last check, such as VLC/Fluidsynth and wildmidi. Some do, such as Windows Media Player and Timidity++.</p> <h2>NOTE ON WARN-ING AND DIE-ING</h2>
<p>In the case of trying to parse a malformed MIDI file (which is not a common thing, in my experience), this module (or MIDI::Track or MIDI::Event) may <b>warn()</b> or <b>die()</b> (Actually, <b>carp()</b> or <b>croak()</b>, but it's all the same in the end). For this reason, you shouldn't use this suite in a case where the script, well, can't warn or die -- such as, for example, in a CGI that scans for text events in a uploaded MIDI file that may or may not be well-formed. If this <i>is</i> the kind of task you or someone you know may want to do, let me know and I'll consider some kind of 'no_die' parameter in future releases. (Or just trap the die in an eval { } around your call to anything you think could die.)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; (until 2010)</p>
<p>Darrell Conklin &quot;conklin@cpan.org&quot; (from 2010)</p>
