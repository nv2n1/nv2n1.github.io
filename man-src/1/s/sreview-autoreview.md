---
title: "sreview-autoreview(1)"
name: "sreview-autoreview"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-autoreview/"
description: "sreview-autoreview – SReview state script to automate review"
---

<p>sreview-autoreview – SReview state script to automate review</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-autoreview TALKID</code></pre><h2>DESCRIPTION</h2>
<p>This script should be used as a state script for cases where review can be automated. It should be called with a TALKID argument.</p>
<p>It expects the configuration value &quot;autoreview_detect&quot; to be set to the name of a script that will perform the actual review. This script will receive the TALKID and the filenames of the pre, main and post videos, in that order, on the command line. It should output a JSON object which can contain the following keys:</p>
<dl> 
<dt>done</dt> 
<dd>If this key exists in the JSON object, review will be assumed to have completed and the talk will be moved to the next state.</dd> 
<dt>broken</dt> 
<dd>If this key exists in the JSON object, the will be assumed to be a failure. The value of the &quot;broken&quot; key will be used as the comment to be set in the database for future reference; after that, the talk will be moved to the &quot;broken&quot; state.</dd> 
<dt>audio_channel</dt> 
 
<dt>length_adj</dt> 
 
<dt>offset_audio</dt> 
 
<dt>offset_start</dt> 
 
<dt>offset_end</dt> 
<dd>If any of these keys exist in the JSON object, the value of that key (which <i>must</i> be a numeric value) will be used as a correction value for the corresponding talk property. Once all these properties are processed, the talk's &quot;serial&quot; property will be incremented and the talk will be moved back to the &quot;cutting&quot; state.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 78:</dt> 
<dd>=over without closing =back</dd>
</dl>
