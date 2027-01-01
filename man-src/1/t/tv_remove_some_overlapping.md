---

title: "tv_remove_some_overlapping(1)"
name: "tv_remove_some_overlapping"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_remove_some_overlapping/"
description: "tv_remove_some_overlapping – Remove some overlapping programmes from XMLTV data."
---

<p>tv_remove_some_overlapping – Remove some overlapping programmes from XMLTV data.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_remove_some_overlapping [--help] [--output FILE] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Read one or more XMLTV files and write a file to standard output containing the same data, except that some 'magazine' programmes which seem to contain two or more other programmes are removed.</p>
<p>For example, if 'Schools TV' runs from 10:00 to 12:00, and there are two programmes 'History' from 10:00 to 11:00 and 'Geography' from 11:00 to 12:00 on the same channel, then 'Schools TV' could be removed. A programme is removed only if there are two or more other programmes which partition its timeslot, which implies that it and these other programmes must have stop times specified.</p>
<p>To avoid throwing away any real programmes, no programme will be discarded if it has content data other than title and URL.</p>
<p>Filtering this tool won't remove all overlapping programmes but it will deal with the 'big magazine programme containing smaller programmes' data commonly seen from listings sources.</p>
<p><b>--output FILE</b> write to FILE rather than standard output</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p>
