---
title: "MIDI::Simple(3)"
name: "midi-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi-simple/"
description: "MIDI::Simple – procedural/OOP interface for MIDI composition"
---

<p>MIDI::Simple – procedural/OOP interface for MIDI composition</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use MIDI::Simple;
 new_score;
 text_event 'http://www.ely.anglican.org/parishes/camgsm/bells/chimes.html';
 text_event 'Lord through this hour/ be Thou our guide';
 text_event 'so, by Thy power/ no foot shall slide';
 set_tempo 500000;  # 1 qn =&gt; .5 seconds (500,000 microseconds)
 patch_change 1, 8;  # Patch 8 = Celesta
 noop c1, f, o5;  # Setup
 # Now play
 n 'qn', 'Cs';    n 'F';   n 'Ds';  n 'hn', 'Gs_d1';
 n 'qn', 'Cs';    n 'Ds';  n 'F';   n 'hn', 'Cs';
 n 'qn', 'F';     n 'Cs';  n 'Ds';  n 'hn', 'Gs_d1';
 n 'qn', 'Gs_d1'; n 'Ds';  n 'F';   n 'hn', 'Cs';
 write_score 'westminster_chimes.mid';</code></pre><h2>DESCRIPTION</h2>
<p>This module sits on top of all the MIDI modules -- notably MIDI::Score (so you should skim MIDI::Score) -- and is meant to serve as a basic interface to them, for composition. By composition, I mean composing anew; you can use this module to add to or modify existing MIDI files, but that functionality is to be considered a bit experimental.</p>
<p>This module provides two related but distinct bits of functionality: 1) a mini-language (implemented as procedures that can double as methods) for composing by adding notes to a score structure; and 2) simple functions for reading and writing scores, specifically the scores you make with the composition language.</p>
<p>The fact that this module's interface is both procedural and object-oriented makes it a definite two-headed beast. The parts of the guts of the source code are not for the faint of heart.</p> <h2>NOTE ON VERSION CHANGES</h2>
<p>This module is somewhat incompatible with the MIDI::Simple versions before .700 (but that was a <i>looong</i> time ago).</p> <h3>OBJECT STRUCTURE</h3>
<p>A MIDI::Simple object is a data structure with the following attributes:</p>
<dl> 
<dt>Score</dt> 
<dd>This is a list of all the notes (each a listref) that constitute this one-track musical piece. Scores are explained in MIDI::Score. You probably don't need to access the Score attribute directly, but be aware that this is where all the notes you make with &quot;n&quot; events go.</dd> 
<dt>Time</dt> 
<dd>This is a non-negative integer expressing the start-time, in ticks from the start-time of the MIDI piece, that the next note pushed to the Score will have.</dd> 
<dt>Channel</dt> 
<dd>This is a number in the range [0-15] that specifies the current default channel for note events.</dd> 
<dt>Duration</dt> 
<dd>This is a non-negative (presumably nonzero) number expressing, in ticks, the current default length of note events, or rests.</dd> 
<dt>Octave</dt> 
<dd>This is a number in the range [0-10], expressing what the current default octave number is. This is used for figuring out exactly what note-pitch is meant by a relative note-pitch specification like &quot;A&quot;.</dd> 
<dt>Notes</dt> 
<dd>This is a list (presumably non-empty) of note-pitch specifications, <i>as note numbers</i> in the range [0-127].</dd> 
<dt>Volume</dt> 
<dd>This is an integer in the range [0-127] expressing the current default volume for note events.</dd> 
<dt>Tempo</dt> 
<dd>This is an integer expressing the number of ticks a quarter note occupies. It's currently 96, and you shouldn't alter it unless you <i>really</i> know what you're doing. If you want to control the tempo of a piece, use the &quot;set_tempo&quot; routine, instead.</dd> 
<dt>Cookies</dt> 
<dd>This is a hash that can be used by user-defined object-methods for storing whatever they want.</dd>
</dl>
<p>Each package that you call the procedure &quot;new_score&quot; from, has a default MIDI::Simple object associated with it, and all the above attributes are accessible as:</p>

<pre>  @Score $Time $Channel $Duration $Octave
  @Notes $Volume $Tempo %Cookies
</pre>
<p>(Although I doubt you'll use these from any package other than &quot;main&quot;.) If you don't know what a package is, don't worry about it. Just consider these attributes synonymous with the above-listed variables. Just start your programs with</p>

<pre>  use MIDI::Simple;
  new_score;
</pre>
<p>and you'll be fine.</p> <h3>Routine/Method/Procedure</h3>
<p>MIDI::Simple provides some pure functions (i.e., things that take input, and give a return value, and that's all they do), but what you're mostly interested in its routines. By &quot;routine&quot; I mean a subroutine that you call, whether as a procedure or as a method, and that affects data structures other than the return value.</p>
<p>Here I'm using &quot;procedure&quot; to mean a routine you call like this:</p>

<pre>  name(parameters...);
  # or, just maybe:
  name;
</pre>
<p>(In technical terms, I mean a non-method subroutine that can have side effects, and which may not even provide a useful return value.) And I'm using &quot;method&quot; to mean a routine you call like this:</p>

<pre>  $object-&gt;name(parameters);
</pre>
<p>So bear these terms in mind when you see routines below that act like one, or the other, or both.</p> <h3>MAIN ROUTINES</h3>
<p>These are the most important routines:</p>
<dl> 
<dt><b>new_score()</b> or $obj = MIDI::Simple-&gt;<b>new_score()</b></dt> 
<dd>As a procedure, this initializes the package's default object (Score, etc.). As a method, this is a constructor, returning a new MIDI::Simple object. Neither form takes any parameters.</dd> 
<dt>n(...parameters...) or $obj-&gt;n(...parameters...)</dt> 
<dd>This uses the parameters given (and/or the state variables like Volume, Channel, Notes, etc) to add a new note to the Score -- or several notes to the Score, if Notes has more than one element in it -- or no notes at all, if Notes is empty list. <p>Then it moves Time ahead as appropriate. See the section &quot;Parameters For n/r/noop&quot;, below.</p> </dd> 
<dt>r(...parameters...) or $obj-&gt;r(...parameters...)</dt> 
<dd>This is exactly like &quot;n&quot;, except it never pushes anything to Score, but moves ahead Time. (In other words, there is no such thing as a rest-event; it's just a item during which there are no note-events playing.)</dd> 
<dt>noop(...parameters...) or $obj-&gt;noop(...parameters...)</dt> 
<dd>This is exactly like &quot;n&quot; and &quot;r&quot;, except it never alters Score, <i>and</i> never changes Time. It is meant to be used for setting the other state variables, i.e.: Channel, Duration, Octave, Volume, Notes.</dd>
</dl> <h3>Parameters for n/r/noop</h3>
<p>A parameter in an &quot;n&quot;, &quot;r&quot;, or &quot;noop&quot; call is meant to change an attribute (AKA state variable), namely Channel, Duration, Octave, Volume, or Notes.</p>
<p>Here are the kinds of parameters you can use in calls to n/r/noop:</p>
<p>* A numeric <b>volume</b> parameter. This has the form &quot;V&quot; followed by a positive integer in the range 0 (completely inaudible?) to 127 (AS LOUD AS POSSIBLE). Example: &quot;V90&quot; sets Volume to 90.</p>
<p>* An alphanumeric <b>volume</b> parameter. This is a key from the hash %MIDI::Simple::Volume. Current legal values are &quot;ppp&quot;, &quot;pp&quot;, &quot;p&quot;, &quot;mp&quot;, &quot;mezzo&quot; (or &quot;m&quot;), &quot;mf&quot;, &quot;f&quot;, &quot;ff&quot;, and &quot;fff&quot;. Example: &quot;ff&quot; sets Volume to 112. (Note that &quot;m&quot; isn't a good bareword, so use &quot;mezzo&quot; instead, or just always remember to use quotes around &quot;m&quot;.)</p>
<p>* A numeric <b>channel</b> parameter. This has the form &quot;c&quot; followed by a positive integer 0 to 15. Example: &quot;c2&quot;, to set Channel to 2.</p>
<p>* A numeric <b>duration</b> parameter. This has the form &quot;d&quot; followed by a positive (presumably nonzero) integer. Example: &quot;d48&quot;, to set Duration to 48.</p>
<p>* An alphabetic (or in theory, possibly alphanumeric) <b>duration</b> parameter. This is a key from the hash %MIDI::Simple::Length. Current legal values start with &quot;wn&quot;, &quot;hn&quot;, &quot;qn&quot;, &quot;en&quot;, &quot;sn&quot; for whole, half, quarter, eighth, or sixteenth notes. Add &quot;d&quot; to the beginning of any of these to get &quot;dotted...&quot; (e.g., &quot;dqn&quot; for a dotted quarter note). Add &quot;dd&quot; to the beginning of any of that first list to get &quot;double-dotted...&quot; (e.g., &quot;ddqn&quot; for a double-dotted quarter note). Add &quot;t&quot; to the beginning of any of that first list to get &quot;triplet...&quot; (e.g., &quot;tsn&quot; for a triplet sixteenth note -- i.e. a note such that 3 of them add up to something as long as one eighth note). You may add to the contents of %MIDI::Simple::Length to support whatever abbreviations you want, as long as the parser can't mistake them for any other kind of n/r/noop parameter.</p>
<p>* A numeric, absolute <b>octave</b> specification. This has the form: an &quot;o&quot; (lowercase oh), and then an integer in the range 0 to 10, representing an octave 0 to 10. The Octave attribute is used only in resolving relative note specifications, as explained further below in this section. (All absolute note specifications also set Octave to whatever octave they occur in.)</p>
<p>* A numeric, relative <b>octave</b> specification. This has the form: &quot;o_d&quot; (&quot;d&quot; for down) or &quot;o_u&quot; (&quot;u&quot; for down), and then an integer. This increments, or decrements, Octave. E.g., if Octave is 6, &quot;o_d2&quot; will decrement Octave by 2, making it 4. If this moves Octave below 0, it is forced to 0. Or if it moves Octave above 10, it is forced to 10. (For more information, see the section &quot;Invalid or Out-of-Range Parameters to n/r/noop&quot;, below.)</p>
<p>* A numeric, absolute <b>note</b> specification. This has the form: an optional &quot;n&quot;, and then an integer in the range 0 to 127, representing a note ranging from C0 to G10. The source to MIDI has a useful reference table showing the meanings of given note numbers. Examples: &quot;n60&quot;, or &quot;60&quot;, which each add a 60 to the list Notes.</p>
<p>Since this is a kind of absolute note specification, it sets Octave to whatever octave the given numeric note occurs in. E.g., &quot;n60&quot; is &quot;C5&quot;, and therefore sets Octave to 5.</p>
<p>The setting of the Notes list is a bit special, compared to how setting the other attributes works. If there are any note specifications in a given parameter list for n, r, or noop, then all those specifications together are assigned to Notes.</p>
<p>If there are no note specifications in the parameter list for n, r, or noop, then Notes isn't changed. (But see the description of &quot;rest&quot;, at the end of this section.)</p>
<p>So this:</p>

<pre>  n 'mf', 'n40', 'n47', 'n50';
</pre>
<p>sets Volume to 80, and Notes to (40, 47, 50). And it sets Octave, first to 3 (since n40 is in octave 3), then to 3 again (since n47 = B3), and then finally to 4 (since n50 = D4).</p>
<p>Note that this is the same as:</p>

<pre>  n 'n40', 'n47', 'n50', 'mf';
</pre>
<p>The relative orders of parameters is <b>usually</b> irrelevant; but see the section &quot;Order of Parameters in a Call to n/r/noop&quot;, below.</p>
<p>* An alphanumeric, absolute <b>note</b> specification.</p>
<p>These have the form: a string denoting a note within the octave (as determined by %MIDI::Simple::Note -- see below, in the description of alphanumeric, relative note specifications), and then a number denoting the octave number (in the range 0-10). Examples: &quot;C3&quot;, &quot;As4&quot; or &quot;Asharp4&quot;, &quot;Bf9&quot; or &quot;Bflat9&quot;.</p>
<p>Since this is a kind of absolute note specification, it sets Octave to whatever octave the given numeric note occurs in. E.g., &quot;C3&quot; sets Octave to 3, &quot;As4&quot; sets Octave to 4, and &quot;Bflat9&quot; sets Octave to 9.</p>
<p>This:</p>

<pre>  n 'E3', 'B3', 'D4', 'mf';
</pre>
<p>does the same as this example of ours from before:</p>

<pre>  n 'n40', 'n47', 'n50', 'mf';
</pre>
<p>* An alphanumeric, relative <b>note</b> specification.</p>
<p>These have the form: a string denoting a note within the octave (as determined by %MIDI::Simple::Note), and then an optional parameter &quot;_u[number]&quot; meaning &quot;so many octaves up from the current octave&quot; or &quot;_d[parameter]&quot; meaning &quot;so many octaves down from the current octave&quot;.</p>
<p>Examples: &quot;C&quot;, &quot;As&quot; or &quot;Asharp&quot;, &quot;Bflat&quot; or &quot;Bf&quot;, &quot;C_d3&quot;, &quot;As_d1&quot; or &quot;Asharp_d1&quot;, &quot;Bflat_u3&quot; or &quot;Bf_u3&quot;.</p>
<p>In resolving what actual notes these kinds of specifications denote, the current value of Octave is used.</p>
<p>What's a legal for the first bit (before any optional octave up/down specification) comes from the keys to the hash %MIDI::Simple::Note. The current acceptable values are:</p>

<pre> C                                 (maps to the value 0)
 Cs or Df or Csharp or Dflat       (maps to the value 1)
 D                                 (maps to the value 2)
 Ds or Ef or Dsharp or Eflat       (maps to the value 3)
 E                                 (maps to the value 4)
 F                                 (maps to the value 5)
 Fs or Gf or Fsharp or Gflat       (maps to the value 6)
 G                                 (maps to the value 7)
 Gs or Af or Gsharp or Aflat       (maps to the value 8)
 A                                 (maps to the value 9)
 As or Bf or Asharp or Bflat       (maps to the value 10)
 B                                 (maps to the value 11)
</pre>
<p>(Note that these are based on the English names for these notes. If you prefer to add values to accommodate other strings denoting notes in the octave, you may do so by adding to the hash %MIDI::Simple::Note like so:</p>

<pre>  use MIDI::Simple;
  %MIDI::Simple::Note =
    (%MIDI::Simple::Note,  # keep all the old values
     'H' =&gt; 10,
     'Do' =&gt; 0,
     # ...etc...
    );
</pre>
<p>But the values you add must not contain any characters outside the range [A-Za-z\x80-\xFF]; and your new values must not look like anything that could be any other kind of specification. E.g., don't add &quot;mf&quot; or &quot;o3&quot; to %MIDI::Simple::Note.)</p>
<p>Consider that these bits of code all do the same thing:</p>

<pre>  n 'E3', 'B3', 'D4', 'mf';       # way 1
  
  n 'E3', 'B', 'D_u1', 'mf';      # way 2
  
  n 'o3', 'E', 'B', 'D_u1', 'mf'; # way 3
  
  noop 'o3', 'mf';                # way 4
  n    'E', 'B', 'D_u1';
</pre>
<p>or even</p>

<pre>  n 'o3', 'E', 'B', 'o4', 'D', 'mf';    # way 5!
  
  n 'o6', 'E_d3', 'B_d3', 'D_d2', 'mf'; # way 6!
</pre>
<p>If a &quot;_d[number]&quot; would refer to a note in an octave below 0, it is forced into octave 0. If a &quot;_u[number]&quot; would refer to a note in an octave above 10, it is forced into octave 10. E.g., if Octave is 8, &quot;G_u4&quot; would resolve to the same as &quot;G10&quot; (not &quot;G12&quot; -- as that's out of range); if Octave is 2, &quot;G_d4&quot; would resolve to the same as &quot;G0&quot;. (For more information, see the section &quot;Invalid or Out-of-Range Parameters to n/r/noop&quot;, below.)</p>
<p>* The string &quot;&quot;rest&quot;&quot; acts as a sort of note specification -- it sets Notes to empty-list. That way you can make a call to &quot;n&quot; actually make a rest:</p>

<pre>  n 'qn', 'G';    # makes a G quarter-note
  n 'hn', 'rest'; # half-rest -- alters Notes, making it ()
  n 'C', 'G';     # half-note chord: simultaneous C and G
  r;              # half-rest -- DOESN'T alter Notes.
  n 'qn';         # quarter-note chord: simultaneous C and G
  n 'rest';       # quarter-rest
  n;              # another quarter-rest
</pre>
<p>(If you can follow the above code, then you understand.)</p>
<p>A &quot;&quot;rest&quot;&quot; that occurs in a parameter list with other note specs (e.g., &quot;n 'qn', 'A', 'rest', 'G'&quot;) has <b>no effect</b>, so don't do that.</p> <h3>Order of Parameters in a Call to n/r/noop</h3>
<p>The order of parameters in calls to n/r/noop is not important except insofar as the parameters change the Octave parameter, which may change how some relative note specifications are resolved. For example:</p>

<pre>  noop 'o4', 'mf';
  n 'G', 'B', 'A3', 'C';
</pre>
<p>is the same as &quot;n 'mf', 'G4', 'B4', 'A3', 'C3'&quot;. But just move that &quot;C&quot; to the start of the list:</p>

<pre>  noop 'o4', 'mf';
  n 'C', 'G', 'B', 'A3';
</pre>
<p>and you something different, equivalent to &quot;n 'mf', 'C4', 'G4', 'B4', 'A3'&quot;.</p>
<p>But note that you can put the &quot;mf&quot; anywhere without changing anything.</p>
<p>But <b>stylistically</b>, I strongly advise putting note parameters at the <b>end</b> of the parameter list:</p>

<pre>  n 'mf', 'c10', 'C', 'B';  # 1. good
  n 'C', 'B', 'mf', 'c10';  # 2. bad
  n 'C', 'mf', 'c10', 'B';  # 3. so bad!
</pre>
<p>3 is particularly bad because an uninformed/inattentive reader may get the impression that the C may be at a different volume and on a different channel than the B.</p>
<p>(Incidentally, &quot;n 'C5', 'G5'&quot; and &quot;n 'G5', 'C5'&quot; are the same for most purposes, since the C and the G are played at the same time, and with the same parameters (channel and volume); but actually they differ in which note gets put in the Score first, and therefore which gets encoded first in the MIDI file -- but this makes no difference at all, unless you're manipulating the note-items in Score or the MIDI events in a track.)</p> <h3>Invalid or Out-of-Range Parameters to n/r/noop</h3>
<p>If a parameter in a call to n/r/noop is uninterpretable, Perl dies with an error message to that effect.</p>
<p>If a parameter in a call to n/r/noop has an out-of-range value (like &quot;o12&quot; or &quot;c19&quot;), Perl dies with an error message to that effect.</p>
<p>As somewhat of a merciful exception to this rule, if a parameter in a call to n/r/noop is a relative specification (whether like &quot;o_d3&quot; or &quot;o_u3&quot;, or like &quot;G_d3&quot; or &quot;G_u3&quot;) which happens to resolve to an out-of-range value (like &quot;G_d3&quot; given an Octave value of 2), then Perl will <b>not</b> die, but instead will silently try to bring that note back into range, by forcing it up to octave 0 (if it would have been lower), or down into 9 or 10 (if it would have been an octave higher than 10, or a note higher than G10), as appropriate.</p>
<p>(This becomes strange in that, given an Octave of 8, &quot;G_u4&quot; is forced down to G10, but &quot;A_u4&quot; is forced down to an A9. But that boundary has to pop up someplace -- it's just unfortunate that it's in the middle of octave 10.)</p> <h3>ATTRIBUTE METHODS</h3>
<p>The object attributes discussed above are readable and writeable with object methods. For each attribute there is a read/write method, and a read-only method that returns a reference to the attribute's value:</p>

<pre>  Attribute ||  R/W-Method ||   RO-R-Method
  ----------++-------------++--------------------------------------
  Score     ||  Score      ||   Score_r      (returns a listref)
  Notes     ||  Notes      ||   Notes_r      (returns a listref)
  Time      ||  Time       ||   Time_r       (returns a scalar ref)
  Duration  ||  Duration   ||   Duration_r   (returns a scalar ref)
  Channel   ||  Channel    ||   Channel_r    (returns a scalar ref)
  Octave    ||  Octave     ||   Octave_r     (returns a scalar ref)
  Volume    ||  Volume     ||   Volume_r     (returns a scalar ref)
  Tempo     ||  Tempo      ||   Tempo_r      (returns a scalar ref)
  Cookies   ||  Cookies    ||   Cookies_r    (returns a hashref)
</pre>
<p>To read any of the above via a R/W-method, call with no parameters, e.g.:</p>

<pre>  $notes = $obj-&gt;Notes;  # same as $obj-&gt;Notes()
</pre>
<p>The above is the read-attribute (&quot;get&quot;) form.</p>
<p>To set the value, call with parameters:</p>

<pre>  $obj-&gt;Notes(13,17,22);
</pre>
<p>The above is the write-attribute (&quot;put&quot;) form. Incidentally, when used in write-attribute form, the return value is the same as the parameters, except for Score or Cookies. (In those two cases, I've suppressed it for efficiency's sake.)</p>
<p>Alternately (and much more efficiently), you can use the read-only reference methods to read or alter the above values;</p>

<pre>  $notes_r = $obj-&gt;Notes_r;
  # to read:
  @old_notes = @$notes_r;
  # to write:
  @$notes_r = (13,17,22);
</pre>
<p>And this is the only way to set Cookies, Notes, or Score to a (), like so:</p>

<pre>  $notes_r = $obj-&gt;Notes_r;
  @$notes_r = ();
</pre>
<p>Since this:</p>

<pre>  $obj-&gt;Notes;
</pre>
<p>is just the read-format call, remember?</p>
<p>Like all methods in this class, all the above-named attribute methods double as procedures that act on the default object -- in other words, you can say:</p>

<pre>  Volume 10;              # same as:  $Volume = 10;
  @score_copy = Score;    # same as:  @score_copy = @Score
  Score @new_score;       # same as:  @Score = @new_score;
  $score_ref = Score_r;   # same as:  $score_ref = \@Score
  Volume(Volume + 10)     # same as:  $Volume += 10
</pre>
<p>But, stylistically, I suggest not using these procedures -- just directly access the variables instead.</p> <h3>MIDI EVENT ROUTINES</h3>
<p>These routines, below, add a MIDI event to the Score, with a start-time of Time. Example:</p>

<pre>  text_event &quot;And now the bongos!&quot;;  # procedure use
  
  $obj-&gt;text_event &quot;And now the bongos!&quot;;  # method use
</pre>
<p>These are named after the MIDI events they add to the score, so see MIDI::Event for an explanation of what the data types (like &quot;velocity&quot; or &quot;pitch_wheel&quot;) mean. I've reordered this list so that what I guess are the most important ones are toward the top:</p>
<dl> 
<dt>patch_change <i>channel</i>, <i>patch</i>;</dt> 
 
<dt>key_after_touch <i>channel</i>, <i>note</i>, <i>velocity</i>;</dt> 
 
<dt>channel_after_touch <i>channel</i>, <i>velocity</i>;</dt> 
 
<dt>control_change <i>channel</i>, <i>controller(0-127)</i>, <i>value(0-127)</i>;</dt> 
 
<dt>pitch_wheel_change <i>channel</i>, <i>pitch_wheel</i>;</dt> 
 
<dt>set_tempo <i>tempo</i>; (See the section on tempo, below.)</dt> 
 
<dt>smpte_offset <i>hr</i>, <i>mn</i>, <i>se</i>, <i>fr</i>, <i>ff</i>;</dt> 
 
<dt>time_signature <i>nn</i>, <i>dd</i>, <i>cc</i>, <i>bb</i>;</dt> 
 
<dt>key_signature <i>sf</i>, <i>mi</i>;</dt> 
 
<dt>text_event <i>text</i>;</dt> 
 
<dt>copyright_text_event <i>text</i>;</dt> 
 
<dt>track_name <i>text</i>;</dt> 
 
<dt>instrument_name <i>text</i>;</dt> 
 
<dt>lyric <i>text</i>;</dt> 
 
<dt>set_sequence_number <i>sequence</i>;</dt> 
 
<dt>marker <i>text</i>;</dt> 
 
<dt>cue_point <i>text</i>;</dt> 
 
<dt>sequencer_specific <i>raw</i>;</dt> 
 
<dt>sysex_f0 <i>raw</i>;</dt> 
 
<dt>sysex_f7 <i>raw</i>;</dt> 

</dl>
<p>And here's the ones I'll be surprised if anyone ever uses:</p>
<dl> 
<dt>text_event_08 <i>text</i>;</dt> 
 
<dt>text_event_09 <i>text</i>;</dt> 
 
<dt>text_event_0a <i>text</i>;</dt> 
 
<dt>text_event_0b <i>text</i>;</dt> 
 
<dt>text_event_0c <i>text</i>;</dt> 
 
<dt>text_event_0d <i>text</i>;</dt> 
 
<dt>text_event_0e <i>text</i>;</dt> 
 
<dt>text_event_0f <i>text</i>;</dt> 
 
<dt>raw_meta_event <i>command</i>(0-255), <i>raw</i>;</dt> 
 
<dt>song_position <i>starttime</i>;</dt> 
 
<dt>song_select <i>song_number</i>;</dt> 
 
<dt>tune_request <i>starttime</i>;</dt> 
 
<dt>raw_data <i>raw</i>;</dt> 
 
<dt>end_track <i>starttime</i>;</dt> 
 
<dt>note <i>duration</i>, <i>channel</i>, <i>note</i>, <i>velocity</i>;</dt> 

</dl> <h3>About Tempo</h3>
<p>The chart above shows that tempo is set with a method/procedure that takes the form set_tempo(<i>tempo</i>), and MIDI::Event says that <i>tempo</i> is &quot;microseconds, a value 0 to 16,777,215 (0x00FFFFFF)&quot;. But at the same time, you see that there's an attribute of the MIDI::Simple object called &quot;Tempo&quot;, which I've warned you to leave at the default value of 96. So you may wonder what the deal is.</p>
<p>The &quot;Tempo&quot; attribute (AKA &quot;Divisions&quot;) is an integer that specifies the number of &quot;ticks&quot; per MIDI quarter note. Ticks is just the notional timing unit all MIDI events are expressed in terms of. Calling it &quot;Tempo&quot; is misleading, really; what you want to change to make your music go faster or slower isn't that parameter, but instead the mapping of ticks to actual time -- and that is what &quot;set_tempo&quot; does. Its one parameter is the number of microseconds each quarter note should get.</p>
<p>Suppose you wanted a tempo of 120 quarter notes per minute. In terms of microseconds per quarter note:</p>

<pre>  set_tempo 500_000; # you can use _ like a thousands-separator comma
</pre>
<p>In other words, this says to make each quarter note take up 500,000 microseconds, namely .5 seconds. And there's 120 of those half-seconds to the minute; so, 120 quarter notes to the minute.</p>
<p>If you see a &quot;[quarter note symbol] = 160&quot; in a piece of sheet music, and you want to figure out what number you need for the &quot;set_tempo&quot;, do:</p>

<pre>  60_000_000 / 160  ... and you get:  375_000
</pre>
<p>Therefore, you should call:</p>

<pre>  set_tempo 375_000;
</pre>
<p>So in other words, this general formula:</p>

<pre>  set_tempo int(60_000_000 / $quarter_notes_per_minute);
</pre>
<p>should do you fine.</p>
<p>As to the Tempo/Duration parameter, leave it alone and just assume that 96 ticks-per-quarter-note is a universal constant, and you'll be happy.</p>
<p>(You may wonder: Why 96? As far as I've worked out, all permutations of the normal note lengths (whole, half, quarter, eighth, sixteenth, and even thirty-second notes) and tripletting, dotting, or double-dotting, times 96, all produce integers. For example, if a quarter note is 96 ticks, then a double-dotted thirty-second note is 21 ticks (i.e., 1.75 * 1/8 * 96). But that'd be a messy 10.5 if there were only 48 ticks to a quarter note. Now, if you wanted a quintuplet anywhere, you'd be out of luck, since 96 isn't a factor of five. It's actually 3 * (2 ** 5), i.e., three times two to the fifth. If you really need quintuplets, then you have my very special permission to mess with the Tempo attribute -- I suggest multiples of 96, e.g., 5 * 96.)</p>
<p>(You may also have read in MIDI::Filespec that &quot;time_signature&quot; allows you to define an arbitrary mapping of your concept of quarter note, to MIDI's concept of quarter note. For your sanity and mine, leave them the same, at a 1:1 mapping -- i.e., with an '8' for &quot;time_signature&quot;'s last parameter, for &quot;eight notated 32nd-notes per MIDI quarter note&quot;. And this is relevant only if you're calling &quot;time_signature&quot; anyway, which is not necessarily a given.)</p> <h3>MORE ROUTINES</h3>
<dl> 
<dt>$opus = write_score <i>filespec</i></dt> 
 
<dt>$opus = $obj-&gt;write_score(<i>filespec</i>)</dt> 
<dd>Writes the score to the filespec (e.g, &quot;../../samples/funk2.midi&quot;, or a variable containing that value), with the score's Ticks as its tick parameters (AKA &quot;divisions&quot;). Among other things, this function calls the function &quot;make_opus&quot;, below, and if you capture the output of write_score, you'll get the opus created, if you want it for anything. (Also: you can also use a filehandle-reference instead of the filespec: &quot;write_score *STDOUT{IO}&quot;.)</dd> 
<dt>read_score <i>filespec</i></dt> 
 
<dt>$obj = MIDI::Simple-&gt;read_score('foo.mid'))</dt> 
<dd>In the first case (a procedure call), does &quot;new_score&quot; to erase and initialize the object attributes (Score, Octave, etc), then reads from the file named. The file named has to be a MIDI file with exactly one eventful track, or Perl dies. And in the second case, &quot;read_score&quot; acts as a constructor method, returning a new object read from the file. <p>Score, Ticks, and Time are all affected:</p> <p>Score is the event form of all the MIDI events in the MIDI file. (Note: <i>Seriously</i> deformed MIDI files may confuse the routine that turns MIDI events into a Score.)</p> <p>Ticks is set from the ticks setting (AKA &quot;divisions&quot;) of the file.</p> <p>Time is set to the end time of the latest event in the file.</p> <p>(Also: you can also use a filehandle-reference instead of the filespec: &quot;read_score *STDIN{IO}&quot;.)</p> <p>If ever you have to make a Score out of a single track from a <i>multitrack</i> file, read the file into an $opus, and then consider something like:</p>  <pre>        new_score;
        $opus = MIDI::Opus-&gt;new({ 'from_file' =&gt; &quot;foo2.mid&quot; });
        $track = ($opus-&gt;tracks)[2]; # get the third track
        
        ($score_r, $end_time) =
          MIDI::Score::events_r_to_score_r($track-&gt;events_r);
        $Ticks = $opus-&gt;ticks;
        @Score =  @$score_r;
        $Time = $end_time;
    </pre> </dd> 
<dt>synch( LIST of coderefs )</dt> 
 
<dt>$obj-&gt;synch( LIST of coderefs )</dt> 
<dd>LIST is a list of coderefs (whether as a series of anonymous subs, or as a list of items like &quot;(\&amp;foo, \&amp;bar, \&amp;baz)&quot;, or a mixture of both) that &quot;synch&quot; calls in order to add to the given object -- which in the first form is the package's default object, and which in the second case is $obj. What &quot;synch&quot; does is: <p>* remember the initial value of Time, before calling any of the routines;</p> <p>* for each routine given, reset Time to what it was initially, call the routine, and then note what the value of Time is, after each call;</p> <p>* then, after having called all of the routines, set Time to whatever was the greatest (equals latest) value of Time that resulted from any of the calls to the routines.</p> <p>The coderefs are all called with one argument in @_ -- the object they are supposed to affect. All these routines should/must therefore use method calls instead of procedure calls. Here's an example usage of synch:</p>  <pre>        my $measure = 0;
        my @phrases =(
          [ 'Cs', 'F',  'Ds', 'Gs_d1' ], ['Cs',    'Ds', 'F', 'Cs'],
          [ 'F',  'Cs', 'Ds', 'Gs_d1' ], ['Gs_d1', 'Ds', 'F', 'Cs']
        );
        
        for(1 .. 20) { synch(\&amp;count, \&amp;lalala); }
        
        sub count {
          my $it = $_[0];
          $it-&gt;r('wn'); # whole rest
          # not just &quot;r('wn')&quot; -- we want a method, not a procedure!
          ++$measure;
        }
        
        sub lalala {
          my $it = $_[0];
          $it-&gt;noop('c1','mf','o3','qn'); # setup
          my $phrase_number = ($measure + -1) % 4;
          my @phrase = @{$phrases[$phrase_number]};
          foreach my $note (@phrase) { $it-&gt;n($note); }
        }
    </pre> </dd> 
<dt>$opus = make_opus or $opus = $obj-&gt;make_opus</dt> 
<dd>Makes an opus (a MIDI::Opus object) out of Score, setting the opus's tick parameter (AKA &quot;divisions&quot;) to $ticks. The opus is, incidentally, format 0, with one track.</dd> 
<dt>dump_score or $obj-&gt;dump_score</dt> 
<dd>Dumps Score's contents, via &quot;print&quot; (so you can &quot;select()&quot; an output handle for it). Currently this is in this somewhat uninspiring format:  <pre>  ['note', 0, 96, 1, 25, 96],
  ['note', 96, 96, 1, 29, 96],
    </pre> <p>as it is (currently) just a call to &amp;MIDI::Score::dump_score; but in the future I may (should?) make it output in &quot;n&quot;/&quot;r&quot; notation. In the meantime I assume you'll use this, if at all, only for debugging purposes.</p> </dd>
</dl> <h3>FUNCTIONS</h3>
<p>These are subroutines that aren't methods and don't affect anything (i.e., don't have &quot;side effects&quot;) -- they just take input and/or give output.</p>
<dl> 
<dt>interval LISTREF, LIST</dt> 
<dd>This takes a reference to a list of integers, and a list of note-pitch specifications (whether relative or absolute), and returns a list consisting of the given note specifications transposed by that many half-steps. E.g.,  <pre>  @majors = interval [0,4,7], 'C', 'Bflat3';
    </pre> <p>which returns the list &quot;(C,E,G,Bf3,D4,F4)&quot;.</p> <p>Items in LIST which aren't note specifications are passed thru unaltered.</p> </dd> 
<dt>note_map { BLOCK } LIST</dt> 
<dd>This is pretty much based on (or at least inspired by) the normal Perl &quot;map&quot; function, altho the syntax is a bit more restrictive (i.e., &quot;map&quot; can take the form &quot;map {BLOCK} LIST&quot; or &quot;map(EXPR,LIST)&quot; -- the latter won't work with &quot;note_map&quot;). <p>&quot;note_map {BLOCK} (LIST)&quot; evaluates the BLOCK for each element of LIST (locally setting $_ to each element's note-number value) and returns the list value composed of the results of each such evaluation. Evaluates BLOCK in a list context, so each element of LIST may produce zero, one, or more elements in the returned value. Moreover, besides setting $_, &quot;note_map&quot; feeds BLOCK (which it sees as an anonymous subroutine) three parameters, which BLOCK can access in @_ :</p>  <pre>  $_[0]  :  Same as $_.  I.e., The current note-specification,
            as a note number.
            This is the result of having fed the original note spec
            (which you can see in $_[2]) to is_note_spec.
  $_[1]  :  The absoluteness flag for this note, from the
            above-mentioned call to is_note_spec.
            0 = it was relative (like 'C')
            1 = it was absolute (whether as 'C4' or 'n41' or '41')
  $_[2] : the actual note specification from LIST, if you want
            to access it for any reason.
    </pre> <p>Incidentally, any items in LIST that aren't a note specification are passed thru unchanged -- BLOCK isn't called on it.</p> <p>So, in other words, what &quot;note_map&quot; does, for each item in LIST, is:</p> <p>* It calls &quot;is_note_spec&quot; on it to test whether it's a note specification at all. If it isn't, just passes it thru. If it is, then &quot;note_map&quot; stores the note number and the absoluteness flag that &quot;is_note_spec&quot; returned, and...</p> <p>* It calls BLOCK, providing the note number in $_ and $_[0], the absoluteness flag in $_[1], and the original note specification in $_[2]. Stores the return value of calling BLOCK (in a list context of course) -- this should be a list of note numbers.</p> <p>* For each element of the return value (which is actually free to be an empty list), converts it from a note number to whatever <b>kind</b> of specification the original note value was. So, for each element, if the original was relative, &quot;note_map&quot; interprets the return value as a relative note number, and calls &quot;number_to_relative&quot; on it; if it was absolute, &quot;note_map&quot; will try to restore it to the correspondingly formatted absolute specification type.</p> <p>An example is, I hope, helpful:</p> <p>This:</p>  <pre>        note_map { $_ - 3, $_ + 2 }  qw(Cs3 n42 50 Bf)
    </pre> <p>returns this:</p>  <pre>        ('Bf2', 'Ef3', 'n39', 'n44', '47', '52', 'G', 'C_u1')
    </pre> <p>Or, to line things up:</p>  <pre>          Cs3       n42       50      Bf
           |         |        |       |
        /-----\   /-----\   /---\   /----\
        Bf2 Ef3   n39 n44   47 52   G C_u1
    </pre> <p>Now, of course, this is the same as what this:</p>  <pre>        interval [-3, 2], qw(Cs3 n42 50 Bf)
    </pre> <p>returns. This is fitting, as &quot;interval&quot;, internally, is basically a simplified version of &quot;note_map&quot;. But &quot;interval&quot; only lets you do unconditional transposition, whereas &quot;note_map&quot; lets you do anything at all. For example:</p>  <pre>       @note_specs = note_map { $funky_lookup_table{$_} }
                              'C', 'Gf';
    </pre> <p>or</p>  <pre>       @note_specs = note_map { $_ + int(rand(2)) }
                              @stuff;
    </pre> <p>&quot;note_map&quot;, like &quot;map&quot;, can seem confusing to beginning programmers (and many intermediate ones, too), but it is quite powerful.</p> </dd> 
<dt>number_to_absolute NUMBER</dt> 
<dd>This returns the absolute note specification (in the form &quot;C5&quot;) that the MIDI note number in NUMBER represents. <p>This is like looking up the note number in %MIDI::number2note -- not exactly the same, but effectively the same. See the source for more details.</p> </dd> 
<dt>the function number_to_relative NUMBER</dt> 
<dd>This returns the relative note specification that NUMBER represents. The idea of a numerical representation for &quot;relative&quot; note specifications was necessitated by &quot;interval&quot; and &quot;note_map&quot; -- since without this, you couldn't meaningfully say, for example, &quot;interval [0,2] 'F'&quot;. This should illustrate the concept:  <pre>          number_to_relative(-10)   =&gt;   &quot;D_d1&quot;
          number_to_relative( -3)   =&gt;   &quot;A_d1&quot;
          number_to_relative(  0)   =&gt;   &quot;C&quot;
          number_to_relative(  5)   =&gt;   &quot;F&quot;
          number_to_relative( 10)   =&gt;   &quot;Bf&quot;
          number_to_relative( 19)   =&gt;   &quot;G_u1&quot;
          number_to_relative( 40)   =&gt;   &quot;E_u3&quot;
    </pre> </dd> 
<dt>is_note_spec STRING</dt> 
<dd>If STRING is a note specification, &quot;is_note_spec(STRING)&quot; returns a list of two elements: first, a flag of whether the note specification is absolute (flag value 1) or relative (flag value 0); and second, a note number corresponding to that note specification. If STRING is not a note specification, &quot;is_note_spec(STRING)&quot; returns an empty list (which in a boolean context is FALSE). <p>Implementationally, &quot;is_note_spec&quot; just uses &quot;is_absolute_note_spec&quot; and &quot;is_relative_note_spec&quot;.</p> <p>Example usage:</p>  <pre>        @note_details = is_note_spec($thing);
        if(@note_details) {
          ($absoluteness_flag, $note_num) = @note_details;
          ...stuff...
        } else {
          push @other_stuff, $thing;  # or whatever
        }
    </pre> </dd> 
<dt>is_relative_note_spec STRING</dt> 
<dd>If STRING is an relative note specification, returns the note number for that specification as a one-element list (which in a boolean context is TRUE). Returns empty-list (which in a boolean context is FALSE) if STRING is NOT a relative note specification. <p>To just get the boolean value:</p>  <pre>      print &quot;Snorf!\n&quot; unless is_relative_note_spec($note);
    </pre> <p>But to actually get the note value:</p>  <pre>      ($note_number) = is_relative_note_spec($note);
    </pre> <p>Or consider this:</p>  <pre>      @is_rel = is_relative_note_spec($note);
      if(@is_rel) {
        $note_number = $is_rel[0];
      } else {
        print &quot;Snorf!\n&quot;;
      }
    </pre> <p>(Author's note, two years later: all this business of returning lists of various sizes, with this and other functions in here, is basically a workaround for the fact that there's not really any such thing as a boolean context in Perl -- at least, not as far as user-defined functions can see. I now think I should have done this with just returning a single scalar value: a number (which could be 0!) if the input is a number, and undef/emptylist (&quot;return;&quot;) if not -- then, the user could test:</p>  <pre>      # Hypothetical --
      # This function doesn't actually work this way:
      if(defined(my $note_val = is_relative_note_spec($string))) {
         ...do things with $note_val...
      } else {
         print &quot;Hey, that's no note!\n&quot;;
      }
    </pre> <p>However, I don't anticipate users actually using these messy functions often at all -- I basically wrote these for internal use by MIDI::Simple, then I documented them on the off chance they <i>might</i> be of use to anyone else.)</p> </dd> 
<dt>is_absolute_note_spec STRING</dt> 
<dd>Just like &quot;is_relative_note_spec&quot;, but for absolute note specifications instead of relative ones.</dd> 
<dt><b>Self()</b> or $obj-&gt;<b>Self()</b>;</dt> 
<dd>Presumably the second syntax is useless -- it just returns $obj. But the first syntax returns the current package's default object. <p>Suppose you write a routine, &quot;funkify&quot;, that does something-or-other to a given MIDI::Simple object. You could write it so that acts on the current package's default object, which is fine -- but, among other things, that means you can't call &quot;funkify&quot; from a sub you have &quot;synch&quot; call, since such routines should/must use only method calls. So let's say that, instead, you write &quot;funkify&quot; so that the first argument to it is the object to act on. If the MIDI::Simple object you want it to act on is it $sonata, you just say</p>  <pre>  funkify($sonata)
    </pre> <p>However, if you want it to act on the current package's default MIDI::Simple object, what to say? Simply,</p>  <pre>  $package_opus = Self;
  funkify($package_opus);
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2005 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot;</p>
