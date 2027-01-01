---
title: "Mail::SpamAssassin::Util::Progress(3)"
name: "mail-spamassassin-util-progress"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-util-progress/"
description: "Mail::SpamAssassin::Util::Progress – Progress bar support for SpamAssassin"
---

<p>Mail::SpamAssassin::Util::Progress – Progress bar support for SpamAssassin</p> <h2>SYNOPSIS</h2>
<pre><code>  my $progress = Mail::SpamAssassin::Util::Progress-&gt;new({total =&gt; 100});
  $msgcount = 0;
  foreach my $message (@messages) {
    # do something here
    $msgcount++;
    $progress-&gt;update($msgcount);
  }
  $progress-&gt;final();</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a progress bar for use in SpamAssassin scripts and modules. It allows you to create the progress bar, update it and print out the final results of a particular run.</p> <h3>new</h3>
<p>public class (Mail::SpamAssassin::Util::Progress) new (\% $args)</p>
<p>Description: Creates a new Mail::SpamAssassin::Util::Progress object, valid values for the $args hashref are:</p>
<dl> 
<dt>total (required)</dt> 
<dd>The total number of messages expected to be processed. This item is required.</dd> 
<dt>fh [optional]</dt> 
<dd>An optional filehandle may be passed in, otherwise STDERR will be used by default.</dd> 
<dt>term [optional]</dt> 
<dd>The module will attempt to determine if a valid terminal exists on the STDIN filehandle. This item allows you to override that value.</dd>
</dl> <h3>init_bar</h3>
<p>public instance () <b>init_bar()</b></p>
<p>Description: This method creates the initial progress bar and is called automatically from new. In addition you can call init_bar on an existing object to reset the bar to it's original state.</p> <h3>update</h3>
<p>public instance () update ([Integer $num_done])</p>
<p>Description: This method is what gets called to update the progress bar. You may optionally pass in an integer value that indicates how many messages have been processed. If you do not pass anything in then the num_done value will be incremented by one.</p> <h3>final</h3>
<p>public instance () final ([Integer $num_done])</p>
<p>Description: This method should be called once all processing has finished. It will print out the final msgs per sec calculation and the total time taken. You can optionally pass in a num_done value, otherwise it will use the value calculated from the last call to update.</p>
