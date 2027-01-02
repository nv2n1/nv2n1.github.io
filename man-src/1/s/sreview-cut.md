---
title: "sreview-cut(1)"
name: "sreview-cut"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-cut/"
description: "sreview-cut – cut a talk out of the raw recording data"
---

<p>sreview-cut – cut a talk out of the raw recording data</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-cut TALKID</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-cut&quot; performs the following actions:</p>
<ul> <li>Look up the talk with id TALKID in the database</li> <li>From the raw files, extract the amount of video that, according to the schedule, is part of the talk of which the event was given as the main video (with adjustments as specified by the reviewer, if any, applied).</li> <li>Extract the 20 minutes just before and the 20 minutes just after the main video into the pre and post videos.</li> <li>Apply A/V sync correction values if any exist.</li> <li>Perform audio normalization, if enabled in the configuration</li> <li>Extract sample videos from all three channels into preview audio streams, if enabled in the configuration</li> <li>Move the talk to the next state.</li>
</ul>
<p>sreview-cut will only re-encode those parts of the original video that <b>have</b> to be re-encoded in order to make sure that the video that is finally produced starts with a key frame, and will re-encode the original audio of the main video at most once, after audio normalization if that was enabled in the configuration.</p>
<p>Any re-transcodes should be performed by &quot;sreview-transcode&quot; (for production) and/or &quot;sreview-previews&quot; (for review previews)</p> <h2>CONFIGURATION</h2>
<p>&quot;sreview-cut&quot; considers the following configuration values:</p>
<dl> 
<dt>workdir</dt> 
<dd>The location where any temporary files are stored. Defaults to &quot;/tmp&quot;, but can be overridden if necessary. These temporary files are removed when &quot;sreview-cut&quot; finishes.</dd> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database.</dd> 
<dt>audio_multiplex_mode</dt> 
<dd>The way in which the primary and backup audio channels are encoded in the video. Can be one of:</dd>
</dl> <dl> 
<dt>stereo</dt> 
<dd>The primary audio is in the left channel, and the backup audio is in the right channel.</dd> 
<dt>stream</dt> 
<dd>The primary audio is in the first audio stream (a mono stream), and the backup audio is in the second audio stream (also a mono stream).</dd> 
<dt>none</dt> 
<dd>There is only one audio stream, and if it is a stereo channel then the right channel is not the backup audio.</dd>
</dl> 
<dl> 
<dt>inputglob</dt> 
<dd>The location of the (raw) input files. These files should have been put into the database by way of &quot;sreview-detect&quot;</dd> 
<dt>pubdir</dt> 
<dd>The location of the intermediate files that are published to reviewers.</dd> 
<dt>accessmethods</dt> 
<dd>The SReview::Files implementation used to access the input files and/or the intermediate files.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sreview-transcode, sreview-previews, sreview-skip, sreview-config</p>
