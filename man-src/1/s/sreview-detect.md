---
title: "sreview-detect(1)"
name: "sreview-detect"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-detect/"
description: "sreview-detect – detect new files for SReview"
---

<p>sreview-detect – detect new files for SReview</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-detect [--verbose] [--day-finish] [--help] [--process-max=N]</code></pre><h2>DESCRIPTION</h2>
<p>sreview-detect is used to detect new files in the SReview input directory, and add them to the database. Additionally, sreview-detect will update the length (but not the other metadata) of files that already exist in the database. This makes it safe to run on input files that are still being written to.</p>
<p>It is designed to be run from cron (or a similar scheduling system) on a regular basis. Care should be taken to not overload the server on which it runs; while at the same time it should run regularly enough so that review is not waiting for too long.</p> <h2>OPTIONS</h2> <h3>--verbose</h3>
<p>Produce verbose output. Will log which files are being examined.</p>
<p>Defaults to on if the environment variable &quot;KUBERNETES_PORT&quot; exists, off otherwise.</p> <h3>--day-finish</h3>
<p>Normally, &quot;sreview-detect&quot; migrates talks to the next state from &quot;waiting_for_files&quot; if there is enough content available to fill all the scheduled time for that talk (minus 5 seconds, to account for the fact that sometimes the video does not <i>exactly</i> add up to the correct length). This is normally what you want, when cameras record continuously and content is uploaded in between breaks in talks.</p>
<p>However, if the final talk of the day ends early, and the recording system is shut down immediately when the speaker stops speaking but before the scheduled time for the talk has arrived, then SReview will never see enough content for the talk to be considered &quot;complete&quot;, and that final talk will remain stuck in the &quot;waiting_for_files&quot; state.</p>
<p>To remedy this, use the &quot;--day-finish&quot; flag. This will migrate all talks that are still in the &quot;waiting_for_files&quot; state, but for which at least <i>some</i> content was found. This will correctly ignore talks that are scheduled for the next day, but will allow talks for which some content was found to move to the cutting state.</p> <h3>--process-max=<i>N</i></h3>
<p>Set the maximum number of files that will be processed in a single run; 0 means no limit. Defaults to 0.</p>
