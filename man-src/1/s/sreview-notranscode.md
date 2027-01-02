---
title: "sreview-notranscode(1)"
name: "sreview-notranscode"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-notranscode/"
description: "sreview-notranscode – copy the output of sreview-cut into media files without transcodes or credits"
---

<p>sreview-notranscode – copy the output of sreview-cut into media files without transcodes or credits</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-notranscode TALKID</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-transcode&quot; performs the following actions:</p>
<ul> <li>Look up the talk with id TALKID in the database.</li> <li>Copy the talk's &quot;preview&quot; video into the output directory under the correct name</li>
</ul>
<p>sreview-notranscode can be used in situations where SReview is only used as an upload system for videos that are injected with sreview-inject and/or the /i/ URL, and where transcodes and/or credits are not necessary.</p> <h2>CONFIGURATION</h2>
<p>&quot;sreview-transcode&quot; considers the following configuration values:</p>
<dl> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database</dd> 
<dt>pubdir</dt> 
<dd>The directory in which to find the output of &quot;sreview-cut&quot;</dd> 
<dt>outputdir</dt> 
<dd>The directory in which to store production output data</dd> 
<dt>output_subdirs</dt> 
<dd>Array of fields on which to base subdirectories to be created under &quot;outputdir&quot;. The fields can be one or more of:</dd>
</dl> <dl> 
<dt>eventid</dt> 
<dd>The ID number of the event that this talk was recorded at</dd> 
<dt>event</dt> 
<dd>The name of the event that this talk was recorded at</dd> 
<dt>event_output</dt> 
<dd>The &quot;outputdir&quot; value in row of the events field of the event that this talk was recorded at.</dd> 
<dt>room</dt> 
<dd>The name of the room in which this talk was recorded</dd> 
<dt>date</dt> 
<dd>The date on which this talk occurred</dd> 
<dt>year</dt> 
<dd>The year in which this talk occurred</dd>
</dl> 
<dl> 
<dt>preview_exten</dt> 
<dd>The extension of the preview video, as well as the output video</dd>
</dl> <h2>SEE ALSO</h2>
<p>sreview-cut, sreview-previews, sreview-skip, sreview-config, Media::Convert::Asset::ProfileFactory, SReview::Talk, Mojo::Template. sreview-transcode</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 170:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
