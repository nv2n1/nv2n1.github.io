---
title: "Test2::Harness::Util::Queue(3)"
name: "test2-harness-util-queue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-queue/"
description: "Test2::Harness::Util::Queue – Representation of a queue."
---

<p>Test2::Harness::Util::Queue – Representation of a queue.</p> <h2>DESCRIPTION</h2>
<p>This module represents a queue, stored as a jsonl file.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::Queue;
    my $queue = Test2::Harness::Util::Queue-&gt;new(file =&gt; '/path/to/queue.jsonl');
    $queue-&gt;start(); # Create the queue
    $queue-&gt;enqueue({foo =&gt; 'bar', baz =&gt; 'bat'});
    $queue-&gt;enqueue({foo =&gt; 'bar2', baz =&gt; 'bat2'});
    ...
    $queue-&gt;end();</code></pre><p>Then in another processs:</p><pre><code>    use Test2::Harness::Util::Queue;
    my $queue = Test2::Harness::Util::Queue-&gt;new(file =&gt; '/path/to/queue.jsonl');
    my @items;
    while (1) {
        @items = $queue-&gt;poll();
        while (@items) {
            my $item = shift @items or last;
            ... process $item
        }
        # Queue ends with an 'undef' entry
        last if @items &amp;&amp; !defined($items[0]);
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt>$path = $queue-&gt;file</dt> 
<dd>The filename used for the queue</dd>
</dl> <h3>READING</h3>
<dl> 
<dt>$queue-&gt;<b>reset()</b></dt> 
<dd>Restart reading the queue.</dd> 
<dt>@items = $queue-&gt;<b>poll()</b></dt> 
<dd>Get more items from the queue. May need to call it multiple times, specially if another process is still writing to the queue. <p>Returns an empty list if no items are available yet.</p> <p>Returns 'undef' to terminate the list.</p> </dd> 
<dt>$bool = $queue-&gt;<b>ended()</b></dt> 
<dd>Check if the queue has ended.</dd>
</dl> <h2>WRITING</h2>
<dl> 
<dt>$queue-&gt;<b>start()</b></dt> 
<dd>Open the queue file for writing.</dd> 
<dt>$queue-&gt;enqueue(\%HASHREF)</dt> 
<dd>Add an item to the queue.</dd> 
<dt>$queue-&gt;<b>end()</b></dt> 
<dd>Terminate the queue.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
