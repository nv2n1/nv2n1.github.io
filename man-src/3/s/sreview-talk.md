---
title: "SReview::Talk(3)"
name: "sreview-talk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-talk/"
description: "SReview::Talk – Database abstraction for talks in the SReview database"
---

<p>SReview::Talk – Database abstraction for talks in the SReview database</p> <h2>SYNOPSIS</h2>
<pre><code>  use SReview::Talk;
  my $talk = SReview::Talk-&gt;new(talkid =&gt; 1);
  print $talk-&gt;nonce;
  my $nonce = $talk-&gt;nonce;
  my $talk_alt = SReview::Talk-&gt;by_nonce($nonce);
  print $talk_alt-&gt;talkid; # 1
  $talk-&gt;add_correction(length_adj =&gt; 1);
  $talk-&gt;done_correcting;</code></pre><h2>DESCRIPTION</h2>
<p>SReview::Talk provides a (Moose-based) object-oriented interface to the data related to a talk that is stored in the SReview database. Although it is not yet used everywhere, the intention is for it to eventually replace all the direct PostgreSQL calls.</p> <h2>PROPERTIES</h2> <h3>talkid</h3>
<p>The unique ID of the talk. Required attribute at construction time (but see the &quot;by_nonce&quot; method, below). Is used to look up the relevant data in the database.</p> <h3>pathinfo</h3>
<p>Helper property to look up information from the database. Should not be used directly.</p> <h3>flags</h3>
<p>Flags set on this talk. Setter: &quot;set_flag&quot;; getter: &quot;get_flag&quot;. Flags can be deleted with &quot;delete_flag&quot;.</p> <h3>apology</h3>
<p>The apology note, if any. Predicate: &quot;has_apology&quot;.</p> <h3>comment</h3>
<p>The comments that the user entered in the &quot;other brokenness&quot; field. Predicate: &quot;has_comment&quot;; clearer: &quot;clear_comment&quot;.</p> <h3>first_comment</h3>
<p>The most recent comment entered in the &quot;other brokenness&quot; field.</p> <h3>corrected_times</h3>
<p>The start- and endtime of the talk, with corrections (if any) applied.</p> <h3>nonce</h3>
<p>The talk's unique hex string, used to look it up for review.</p> <h3>date</h3>
<p>The date on which the talk happened</p> <h3>readable_date</h3>
<p>The date on which the talk happened, in a (somewhat) more human-readable format than the &quot;date&quot; property.</p> <h3>eventname</h3>
<p>The name of the event of which this talk is part</p> <h3>event_output</h3>
<p>The name of the event as used in output directories, if any.</p> <h3>progress</h3>
<p>The current progress value of the talk, as an SReview::Talk::Progress</p> <h3>state</h3>
<p>The current state of the talk, as an SReview::Talk::State</p> <h3>title</h3>
<p>The title of the talk</p> <h3>subtitle</h3>
<p>The subtitle of the talk</p> <h3>workdir</h3>
<p>The working directory where the files for this talk should be stored</p> <h3>relative_name</h3>
<p>The relative path- and file name under the output directory for this talk.</p> <h3>outname</h3>
<p>The output name for this talk</p> <h3>finaldir</h3>
<p>The directory in which things are stored</p> <h3>slug</h3>
<p>A short, safe representation of the talk; used for filenames.</p> <h3>corrections</h3>
<p>The corrections that are set on this talk.</p>
<p>Supports:</p>
<dl> 
<dt>has_correction</dt> 
<dd>check whether a correction exists (by name)</dd> 
<dt>set_correction</dt> 
<dd>Overwrite a correction with a new value</dd> 
<dt>clear_correction</dt> 
<dd>Remove a correction from the set of corrections</dd> 
<dt>correction_pairs</dt> 
<dd>Get a key/value list of corrections</dd>
</dl> <h3>video_fragments</h3>
<p>Gets a list of hashes with data on the fragments of video files that are necessary to build the talk, given the schedule and the current corrections.</p>
<p>Each hash contains:</p>
<dl> 
<dt>talkid</dt> 
<dd>The talk ID for fragments that are part of the main video; -1 for fragments that are part of the pre video; and -2 for fragments that are part of the post video.</dd> 
<dt>rawid</dt> 
<dd>The unique ID of the raw file</dd> 
<dt>raw_filename</dt> 
<dd>The filename of the raw file</dd> 
<dt>fragment_start</dt> 
<dd>The offset into the raw file where the interesting content begins.</dd> 
<dt>raw_length</dt> 
<dd>The length of the entire video (should be the same for each fragment)</dd> 
<dt>raw_length_corrected</dt> 
<dd>The length of the interesting content in <i>this</i> raw file</dd>
</dl> <h3>avs_video_fragments</h3>
<p>The same values as the video_fragments attribute, but with every length extended as needed for A/V sync operations.</p> <h3>speakers</h3>
<p>The names of the speakers as a single string, in the format 'Firstname Lastname, Firstname Lastname, ..., Firstname Lastname and Firstname Lastname'</p> <h3>speakerlist</h3>
<p>An array of speaker names</p> <h3>room</h3>
<p>The room in which the talk happened/will happen</p> <h3>roomid</h3>
<p>The unique ID of the room</p> <h3>eventurl</h3>
<p>The URL for the talk on the event's website. Only contains data if $eventurl_format is set in the config file; if it doesn't, returns the empty string.</p> <h3>output_video_urls</h3>
<p>An array of URLs for the output videos, as they will be published. Used by final review.</p> <h3>preview_exten</h3>
<p>The file extension of the preview file (.webm or .mp4)</p> <h3>scheduled_length</h3>
<p>The length of the talk, as scheduled</p> <h3>description</h3>
<p>The talk's description</p> <h3>track_name</h3>
<p>The name of the track this talk is in, if any</p> <h3>extra_data</h3>
<p>The contents of the &quot;extra_data&quot; field, as imported by sreview-import</p> <h2>METHODS</h2> <h3>by_nonce</h3>
<p>Looks up (and returns) the talk by nonce, rather than by talk ID</p> <h3>by_slug</h3>
<p>Looks up (and returns) the talk by slug, rather than by talk ID</p> <h3>add_correction</h3>
<p>Interpret a correction as a number, and add the passed parameter to it. The new value of the correction will be the sum of the parameter and the old correction.</p> <h3>done_correcting</h3>
<p>Commit the created corrections to the database. Also commits other things, like the comment and the flags.</p> <h3>set_state</h3>
<p>Override the state of the talk to a new state, ignoring the state transitions. Note, does not update the object, so this should be done just before destroying it.</p> <h3>state_done</h3>
<p>Set the progress to &quot;done&quot; in the given state. Does nothing if the talk has since moved to another state.</p> <h3>reset_corrections</h3>
<p>Clear all corrections, except the serial one. Used when a user requests that the talk be reset to default.</p> <h3>get_metadata</h3>
<p>Returns a hash that can be passed to &quot;metadata&quot; in Media::Convert::Asset. See the documentation on that property for more details.</p>
