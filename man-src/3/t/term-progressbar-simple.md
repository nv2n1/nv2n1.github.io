---
title: "Term::ProgressBar::Simple(3)"
name: "term-progressbar-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-progressbar-simple/"
description: "Term::ProgressBar::Simple – simpler progress bars"
---

<p>Term::ProgressBar::Simple – simpler progress bars</p> <h2>SYNOPSIS</h2>
<pre><code>    # create some things to loop over
    my @things = (...);
    my $number_of_things = scalar @things;
    # create the progress bar object
    my $progress = Term::ProgressBar::Simple-&gt;new( $number_of_things );
    # loop
    foreach my $thing (@things) {
        # do some work
        $thing-&gt;do_something();
        # increment the progress bar object to tell it a step has been taken.
        $progress++;
    }
    # See also use of '$progress += $number' later in pod</code></pre><h2>DESCRIPTION</h2>
<p>Progress bars are handy - they tell you how much work has been done, how much is left to do and estimate how long it will take.</p>
<p>But they can be fiddly!</p>
<p>This module does the right thing in almost all cases in a really convenient way.</p> <h2>FEATURES</h2>
<p>Lots - does all the best practice:</p>
<p>Wraps Term::ProgressBar::Quiet so there is no output unless the code is running interactively - lets you put them in cron scripts.</p>
<p>Deals with minor updates - only refreshes the screen when it will change what the user sees so it is efficient.</p>
<p>Completes the progress bar when the progress object is destroyed (explicitly or by going out of scope) - no more '99%' done.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    # Either...
    my $progress = Term::ProgressBar::Simple-&gt;new($count);
    # ... or
    my $progress = Term::ProgressBar::Simple-&gt;new(
        {
            count =&gt; $count,               #
            name  =&gt; 'descriptive text',
        }
    );
</pre>
<p>Create a new progress bar. Either just pass in the number of things to do, or a config hash. See Term::ProgressBar for details.</p> <h3>increment ( ++ )</h3>
<pre>    $progress++;
</pre>
<p>Incrementing the object causes the progress display to be updated. It is smart about checking to see if the display needs to be updated.</p> <h3>increment ( += )</h3>
<pre>    $progress += $number_done;
</pre>
<p>Sometimes you'll have done more than one step between updates. A good example is processing logfiles, where the time taken is relative to the size of the file. In this case code like this would give a better feel for the progress made:</p>

<pre>    # Get the total size of all the files
    my $total_size = sum map { -s } @filenames;
    # Set up object with total size as steps to do
    my $progress = Term::ProgressBar::Simple-&gt;new($total_size);
    # process each file and increment by the size of each file
    foreach my $filename (@filenames) {
        process_the_file($filename);
        $progress += -s $filename;
    }
</pre> <h3>message</h3>
<pre>    $progress-&gt;message('Copying $filename');
</pre>
<p>Output a message. This is very much like print, but we try not to disturb the terminal.</p> <h2>SEE ALSO</h2>
<p>Term::ProgressBar &amp; Term::ProgressBar::Quiet</p> <h2>GOTCHAS</h2>
<p>Not all operators are overloaded, so things might blow up in interesting ways. Patches welcome.</p> <h2>THANKS</h2>
<p>Martyn J. Pearce for the orginal and great Term::ProgressBar.</p>
<p>Leon Brocard for doing the hard work in Term::ProgressBar::Quiet, and for submitting a patch with the code for &quot;+=&quot;..</p>
<p>YAPC::EU::2008 for providing the venue and coffee whilst the first version of this module was written.</p> <h2>AUTHOR</h2>
<p>Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;.</p>
<p>&lt;http://www.ecclestoad.co.uk/&gt;</p> <h2>BUGS</h2>
<p>There are no tests - there should be. The smart way would be to trap the output and check it is right.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2008, Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
