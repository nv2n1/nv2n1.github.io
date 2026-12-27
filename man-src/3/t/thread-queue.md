---
title: "Thread::Queue(3)"
name: "thread-queue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-queue/"
description: "Thread::Queue – Thread-safe queues"
---

<p>Thread::Queue – Thread-safe queues</p> <h2>VERSION</h2>
<p>This document describes Thread::Queue version 3.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use threads;
    use Thread::Queue;
    my $q = Thread::Queue-&gt;new();    # A new empty queue
    # Worker thread
    my $thr = threads-&gt;create(
        sub {
            # Thread will loop until no more work
            while (defined(my $item = $q-&gt;dequeue())) {
                # Do work on $item
                ...
            }
        }
    );
    # Send work to the thread
    $q-&gt;enqueue($item1, ...);
    # Signal that there is no more work to be sent
    $q-&gt;end();
    # Join up with the thread when it finishes
    $thr-&gt;join();
    ...
    # Count of items in the queue
    my $left = $q-&gt;pending();
    # Non-blocking dequeue
    if (defined(my $item = $q-&gt;dequeue_nb())) {
        # Work on $item
    }
    # Blocking dequeue with 5-second timeout
    if (defined(my $item = $q-&gt;dequeue_timed(5))) {
        # Work on $item
    }
    # Set a size for a queue
    $q-&gt;limit = 5;
    # Get the second item in the queue without dequeuing anything
    my $item = $q-&gt;peek(1);
    # Insert two items into the queue just behind the head
    $q-&gt;insert(1, $item1, $item2);
    # Extract the last two items on the queue
    my ($item1, $item2) = $q-&gt;extract(-2, 2);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides thread-safe FIFO queues that can be accessed safely by any number of threads.</p>
<p>Any data types supported by threads::shared can be passed via queues:</p>
<dl> 
<dt>Ordinary scalars</dt> 
 
<dt>Array refs</dt> 
 
<dt>Hash refs</dt> 
 
<dt>Scalar refs</dt> 
 
<dt>Objects based on the above</dt> 

</dl>
<p>Ordinary scalars are added to queues as they are.</p>
<p>If not already thread-shared, the other complex data types will be cloned (recursively, if needed, and including any &quot;bless&quot;ings and read-only settings) into thread-shared structures before being placed onto a queue.</p>
<p>For example, the following would cause Thread::Queue to create a empty, shared array reference via &amp;shared([]), copy the elements 'foo', 'bar' and 'baz' from @ary into it, and then place that shared reference onto the queue:</p>

<pre> my @ary = qw/foo bar baz/;
 $q-&gt;enqueue(\@ary);
</pre>
<p>However, for the following, the items are already shared, so their references are added directly to the queue, and no cloning takes place:</p>

<pre> my @ary :shared = qw/foo bar baz/;
 $q-&gt;enqueue(\@ary);
 my $obj = &amp;shared({});
 $$obj{'foo'} = 'bar';
 $$obj{'qux'} = 99;
 bless($obj, 'My::Class');
 $q-&gt;enqueue($obj);
</pre>
<p>See &quot;LIMITATIONS&quot; for caveats related to passing objects via queues.</p> <h2>QUEUE CREATION</h2>
<dl> 
<dt>-&gt;<b>new()</b></dt> 
<dd>Creates a new empty queue.</dd> 
<dt>-&gt;new(LIST)</dt> 
<dd>Creates a new queue pre-populated with the provided list of items.</dd>
</dl> <h2>BASIC METHODS</h2>
<p>The following methods deal with queues on a FIFO basis.</p>
<dl> 
<dt>-&gt;enqueue(LIST)</dt> 
<dd>Adds a list of items onto the end of the queue.</dd> 
<dt>-&gt;<b>dequeue()</b></dt> 
 
<dt>-&gt;dequeue(COUNT)</dt> 
<dd>Removes the requested number of items (default is 1) from the head of the queue, and returns them. If the queue contains fewer than the requested number of items, then the thread will be blocked until the requisite number of items are available (i.e., until other threads &quot;enqueue&quot; more items).</dd> 
<dt>-&gt;<b>dequeue_nb()</b></dt> 
 
<dt>-&gt;dequeue_nb(COUNT)</dt> 
<dd>Removes the requested number of items (default is 1) from the head of the queue, and returns them. If the queue contains fewer than the requested number of items, then it immediately (i.e., non-blocking) returns whatever items there are on the queue. If the queue is empty, then &quot;undef&quot; is returned.</dd> 
<dt>-&gt;dequeue_timed(TIMEOUT)</dt> 
 
<dt>-&gt;dequeue_timed(TIMEOUT, COUNT)</dt> 
<dd>Removes the requested number of items (default is 1) from the head of the queue, and returns them. If the queue contains fewer than the requested number of items, then the thread will be blocked until the requisite number of items are available, or until the timeout is reached. If the timeout is reached, it returns whatever items there are on the queue, or &quot;undef&quot; if the queue is empty. <p>The timeout may be a number of seconds relative to the current time (e.g., 5 seconds from when the call is made), or may be an absolute timeout in <i>epoch</i> seconds the same as would be used with <b>cond_timedwait()</b>. Fractional seconds (e.g., 2.5 seconds) are also supported (to the extent of the underlying implementation).</p> <p>If &quot;TIMEOUT&quot; is missing, &quot;undef&quot;, or less than or equal to 0, then this call behaves the same as &quot;dequeue_nb&quot;.</p> </dd> 
<dt>-&gt;<b>pending()</b></dt> 
<dd>Returns the number of items still in the queue. Returns &quot;undef&quot; if the queue has been ended (see below), and there are no more items in the queue.</dd> 
<dt>-&gt;limit</dt> 
<dd>Sets the size of the queue. If set, calls to enqueue() will block until the number of pending items in the queue drops below the &quot;limit&quot;. The &quot;limit&quot; does not prevent enqueuing items beyond that count:  <pre> my $q = Thread::Queue-&gt;new(1, 2);
 $q-&gt;limit = 4;
 $q-&gt;enqueue(3, 4, 5);   # Does not block
 $q-&gt;enqueue(6);         # Blocks until at least 2 items are
                         # dequeued
 my $size = $q-&gt;limit;   # Returns the current limit (may return
                         # 'undef')
 $q-&gt;limit = 0;          # Queue size is now unlimited
    </pre> <p>Calling any of the dequeue methods with &quot;COUNT&quot; greater than a queue's &quot;limit&quot; will generate an error.</p> </dd> 
<dt>-&gt;<b>end()</b></dt> 
<dd>Declares that no more items will be added to the queue. <p>All threads blocking on dequeue() calls will be unblocked with any remaining items in the queue and/or &quot;undef&quot; being returned. Any subsequent calls to dequeue() will behave like dequeue_nb().</p> <p>Once ended, no more items may be placed in the queue.</p> </dd>
</dl> <h2>ADVANCED METHODS</h2>
<p>The following methods can be used to manipulate items anywhere in a queue.</p>
<p>To prevent the contents of a queue from being modified by another thread while it is being examined and/or changed, lock the queue inside a local block:</p>

<pre> {
     lock($q);   # Keep other threads from changing the queue's contents
     my $item = $q-&gt;peek();
     if ($item ...) {
         ...
     }
 }
 # Queue is now unlocked
</pre>
<dl> 
<dt>-&gt;<b>peek()</b></dt> 
 
<dt>-&gt;peek(INDEX)</dt> 
<dd>Returns an item from the queue without dequeuing anything. Defaults to the head of queue (at index position 0) if no index is specified. Negative index values are supported as with arrays (i.e., -1 is the end of the queue, -2 is next to last, and so on). <p>If no items exists at the specified index (i.e., the queue is empty, or the index is beyond the number of items on the queue), then &quot;undef&quot; is returned.</p> <p>Remember, the returned item is not removed from the queue, so manipulating a &quot;peek&quot;ed at reference affects the item on the queue.</p> </dd> 
<dt>-&gt;insert(INDEX, LIST)</dt> 
<dd>Adds the list of items to the queue at the specified index position (0 is the head of the list). Any existing items at and beyond that position are pushed back past the newly added items:  <pre> $q-&gt;enqueue(1, 2, 3, 4);
 $q-&gt;insert(1, qw/foo bar/);
 # Queue now contains:  1, foo, bar, 2, 3, 4
    </pre> <p>Specifying an index position greater than the number of items in the queue just adds the list to the end.</p> <p>Negative index positions are supported:</p>  <pre> $q-&gt;enqueue(1, 2, 3, 4);
 $q-&gt;insert(-2, qw/foo bar/);
 # Queue now contains:  1, 2, foo, bar, 3, 4
    </pre> <p>Specifying a negative index position greater than the number of items in the queue adds the list to the head of the queue.</p> </dd> 
<dt>-&gt;<b>extract()</b></dt> 
 
<dt>-&gt;extract(INDEX)</dt> 
 
<dt>-&gt;extract(INDEX, COUNT)</dt> 
<dd>Removes and returns the specified number of items (defaults to 1) from the specified index position in the queue (0 is the head of the queue). When called with no arguments, &quot;extract&quot; operates the same as &quot;dequeue_nb&quot;. <p>This method is non-blocking, and will return only as many items as are available to fulfill the request:</p>  <pre> $q-&gt;enqueue(1, 2, 3, 4);
 my $item  = $q-&gt;extract(2)     # Returns 3
                                # Queue now contains:  1, 2, 4
 my @items = $q-&gt;extract(1, 3)  # Returns (2, 4)
                                # Queue now contains:  1
    </pre> <p>Specifying an index position greater than the number of items in the queue results in &quot;undef&quot; or an empty list being returned.</p>  <pre> $q-&gt;enqueue('foo');
 my $nada = $q-&gt;extract(3)      # Returns undef
 my @nada = $q-&gt;extract(1, 3)   # Returns ()
    </pre> <p>Negative index positions are supported. Specifying a negative index position greater than the number of items in the queue may return items from the head of the queue (similar to &quot;dequeue_nb&quot;) if the count overlaps the head of the queue from the specified position (i.e. if queue size + index + count is greater than zero):</p>  <pre> $q-&gt;enqueue(qw/foo bar baz/);
 my @nada = $q-&gt;extract(-6, 2);  # Returns ()      - (3+(-6)+2) &lt;= 0
 my @some = $q-&gt;extract(-6, 4);  # Returns (foo)   - (3+(-6)+4) &gt; 0
                                 # Queue now contains:  bar, baz
 my @rest = $q-&gt;extract(-3, 4);  # Returns (bar, baz) -
                                 #                   (2+(-3)+4) &gt; 0
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p>Queues created by Thread::Queue can be used in both threaded and non-threaded applications.</p> <h2>LIMITATIONS</h2>
<p>Passing objects on queues may not work if the objects' classes do not support sharing. See &quot;BUGS AND LIMITATIONS&quot; in threads::shared for more.</p>
<p>Passing array/hash refs that contain objects may not work for Perl prior to 5.10.0.</p> <h2>SEE ALSO</h2>
<p>Thread::Queue on MetaCPAN: &lt;https://metacpan.org/release/Thread-Queue&gt;</p>
<p>Code repository for CPAN distribution: &lt;https://github.com/Dual-Life/Thread-Queue&gt;</p>
<p>threads, threads::shared</p>
<p>Sample code in the <i>examples</i> directory of this distribution on CPAN.</p> <h2>MAINTAINER</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
