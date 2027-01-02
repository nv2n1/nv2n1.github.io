---
title: "MongoDB::ChangeStream(3)"
name: "mongodb-changestream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-changestream/"
description: "MongoDB::ChangeStream – A stream providing update information for collections."
---

<p>MongoDB::ChangeStream – A stream providing update information for collections.</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    $stream = $collection-&gt;watch( $pipeline, $options );
    while(1) {
        # This inner loop will only iterate until there are no more
        # changes available.
        while (my $change = $stream-&gt;next) {
            ...
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class models change stream results as returned by the &quot;watch&quot; in MongoDB::Collection method.</p> <h2>STREAM METHODS</h2> <h3>next</h3>
<pre>    $change_stream = $collection-&gt;watch(...);
    $change = $change_stream-&gt;next;
</pre>
<p>Waits for the next change in the collection and returns it.</p>
<p><b>Note</b>: This method will wait for the amount of milliseconds passed as &quot;maxAwaitTimeMS&quot; to &quot;watch&quot; in MongoDB::Collection or the server's default wait-time. It will not wait indefinitely.</p> <h3>get_resume_token</h3>
<p>Users can inspect the &quot;_id&quot; on each &quot;ChangeDocument&quot; to use as a resume token. But since MongoDB 4.2, &quot;aggregate&quot; and &quot;getMore&quot; responses also include a &quot;postBatchResumeToken&quot;. Drivers use one or the other when automatically resuming.</p>
<p>This method retrieves the same resume token that would be used to automatically resume. Users intending to store the resume token should use this method to get the most up to date resume token.</p>
<p>For instance:</p>

<pre>    if ($local_change) {
        process_change($local_change);
    }
    eval {
        my $change_stream = $coll-&gt;watch([], { resumeAfter =&gt; $local_resume_token });
        while ( my $change = $change_stream-&gt;next) {
            $local_resume_token = $change_stream-&gt;get_resume_token;
            $local_change = $change;
            process_change($local_change);
        }
    };
    if (my $err = $@) {
        $log-&gt;error($err);
    }
</pre>
<p>In this case the current change is always persisted locally, including the resume token, such that on restart the application can still process the change while ensuring that the change stream continues from the right logical time in the oplog. It is the application's responsibility to ensure that &quot;process_change&quot; is idempotent, this design merely makes a reasonable effort to process each change at least once.</p> <h2>SEE ALSO</h2>
<p>The Change Streams manual section &lt;https://docs.mongodb.com/manual/changeStreams/&gt;.</p>
<p>The Change Streams specification &lt;https://github.com/mongodb/specifications/blob/master/source/change-streams.rst&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
