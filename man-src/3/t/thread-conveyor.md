---
title: "Thread::Conveyor(3)"
name: "thread-conveyor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-conveyor/"
description: "Thread::Conveyor – transport of any data-structure between threads"
---

<p>Thread::Conveyor – transport of any data-structure between threads</p> <h2>VERSION</h2>
<p>This documentation describes version 0.21.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Thread::Conveyor;
    my $belt = Thread::Conveyor-&gt;new(
     {
      maxboxes =&gt; 50,
      minboxes =&gt; 25,
      optimize =&gt; 'memory', # or 'cpu'
     }
    );
    $belt-&gt;put( "foo", ["bar"], {"zoo"} );
    my ($foo,$bar,$zoo) = $belt-&gt;take;
    my ($foo,$bar,$zoo) = $belt-&gt;take_dontwait;
    my ($foo,$bar,$zoo) = $belt-&gt;peek;
    my ($foo,$bar,$zoo) = $belt-&gt;peek_dontwait;
    my $onbelt = $belt-&gt;onbelt;
    my @box = $belt-&gt;clean;
    my @box = $belt-&gt;clean_dontwait;
    my ($foo,$bar,$zoo) = @{$box[0]};
    $belt-&gt;maxboxes( 100 );
    $belt-&gt;minboxes( 50 );
    $belt-&gt;shutdown;
    $belt-&gt;thread;
    $belt-&gt;tid;</code></pre><h2>DESCRIPTION</h2>
<pre>                  *** A note of CAUTION ***
 This module only functions on Perl versions 5.8.0 and later.
 And then only when threads are enabled with -Dusethreads.  It
 is of no use with any version of Perl before 5.8.0 or without
 threads enabled.
                  *************************
</pre>
<p>The Thread::Conveyor object is a thread-safe data structure that mimics the behaviour of a conveyor belt. One or more worker threads can put boxes with frozen values and references on one end of the belt to be taken off by one or more worker threads on the other end of the belt to be thawed and returned.</p>
<p>A box may consist of any combination of scalars and references to scalars, arrays (lists) and hashes. Freezing and thawing is currently done with the Thread::Serialize module, but that may change in the future. Objects and code references are currently <b>not</b> allowed.</p>
<p>By default, the maximum number of boxes on the belt is limited to <b>50</b>. Putting of boxes on the belt is halted if the maximum number of boxes is exceeded. This throttling feature was added because it was found that excessive memory usage could be caused by having the belt growing too large. Throttling can be disabled if so desired.</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<pre> $belt = Thread::Conveyor-&gt;new(
  {
   maxboxes =&gt; 50,
   minboxes =&gt; 25,
   optimize =&gt; 'memory', # or 'cpu'
  }
 );
</pre>
<p>The &quot;new&quot; function creates a new empty belt. It returns the instantiated Thread::Conveyor object.</p>
<p>The input parameter is a reference to a hash. The following fields are <b>optional</b> in the hash reference:</p>
<dl> 
<dt>maxboxes</dt> 
<dd> <pre> maxboxes =&gt; 50,
 maxboxes =&gt; undef,  # disable throttling
    </pre> <p>The &quot;maxboxes&quot; field specifies the <b>maximum</b> number of boxes that can be sitting on the belt to be handled (throttling). If a new put would exceed this amount, putting of boxes will be halted until the number of boxes waiting to be handled has become at least as low as the amount specified with the &quot;minboxes&quot; field.</p> <p>Fifty boxes will be assumed for the &quot;maxboxes&quot; field if it is not specified. If you do not want to have any throttling, you can specify the value &quot;undef&quot; for the field. But beware! If you do not have throttling active, you may wind up using excessive amounts of memory used for storing all of the boxes that have not been handled yet.</p> <p>The maxboxes method can be called to change the throttling settings during the lifetime of the object.</p> </dd> 
<dt>minboxes</dt> 
<dd> <pre> minboxes =&gt; 25, # default: maxboxes / 2
    </pre> <p>The &quot;minboxes&quot; field specifies the <b>minimum</b> number of boxes that can be waiting on the belt to be handled before the putting of boxes is allowed again (throttling).</p> <p>If throttling is active and the &quot;minboxes&quot; field is not specified, then half of the &quot;maxboxes&quot; value will be assumed.</p> <p>The minboxes method can be called to change the throttling settings during the lifetime of the object.</p> </dd> 
<dt>optimize</dt> 
<dd> <pre> optimize =&gt; 'cpu', # default: depends on Perl version
    </pre> <p>The &quot;optimize&quot; field specifies which implementation of the belt will be selected. Currently there are two choices: 'cpu' and 'memory'. For Perl 5.8.0 the default is &quot;memory&quot;. For higher versions of perl, the default optimization is &quot;cpu&quot;. The reason for this was that Perl 5.8.0 has a severe memory leak with shared arrays, which is what is being used with the &quot;cpu&quot; optimization.</p> <p>You can call the class method optimize to change the default optimization.</p> </dd>
</dl> <h3>optimize</h3>
<pre> Thread::Conveyor-&gt;optimize( 'cpu' );
 $optimize = Thread::Conveyor-&gt;optimize;
</pre>
<p>The &quot;optimize&quot; class method allows you to specify the default optimization type that will be used if no &quot;optimize&quot; field has been explicitly specified with a call to new. It returns the current default type of optimization.</p>
<p>Currently two types of optimization can be selected:</p>
<dl> 
<dt>memory</dt> 
<dd>Attempt to use as little memory as possible. Currently, this is achieved by starting a separate thread which hosts an unshared array. This uses the &quot;Thread::Conveyor::Thread&quot; sub-class.</dd> 
<dt>cpu</dt> 
<dd>Attempt to use as little CPU as possible. Currently, this is achieved by using a shared array (using the &quot;Thread::Conveyor::Array&quot; sub-class), encapsulated in a hash reference if throttling is activated (then also using the &quot;Thread::Conveyor::Throttled&quot; sub-class).</dd>
</dl> <h2>OBJECT METHODS</h2>
<p>The following methods operate on the instantiated Thread::Conveyor object.</p> <h3>put</h3>
<pre> $belt-&gt;put( 'string',$scalar,[],{} );
</pre>
<p>The &quot;put&quot; method freezes all the specified parameters together in a box and puts the box on the beginning of the belt.</p> <h3>take</h3>
<pre> ($string,$scalar,$listref,$hashref) = $belt-&gt;take;
</pre>
<p>The &quot;take&quot; method waits for a box to become available at the end of the belt, removes that box from the belt, thaws the contents of the box and returns the resulting values and references.</p> <h3>take_dontwait</h3>
<pre> ($string,$scalar,$listref,$hashref) = $belt-&gt;take_dontwait;
</pre>
<p>The &quot;take_dontwait&quot; method, like the take method, removes a box from the end of the belt if there is a box waiting at the end of the belt. If there is <b>no</b> box available, then the &quot;take_dontwait&quot; method will return immediately with an empty list. Otherwise the contents of the box will be thawed and the resulting values and references will be returned.</p> <h3>clean</h3>
<pre> @box = $belt-&gt;clean;
 ($string,$scalar,$listref,$hashref) = @{$box[0]};
</pre>
<p>The &quot;clean&quot; method waits for one or more boxes to become available at the end of the belt, removes <b>all</b> boxes from the belt, thaws the contents of the boxes and returns the resulting values and references as an array where each element is a reference to the original contents of each box.</p> <h3>clean_dontwait</h3>
<pre> @box = $belt-&gt;clean_dontwait;
 ($string,$scalar,$listref,$hashref) = @{$box[0]};
</pre>
<p>The &quot;clean_dontwait&quot; method, like the clean method, removes all boxes from the end of the belt if there are any boxes waiting at the end of the belt. If there are <b>no</b> boxes available, then the &quot;clean_dontwait&quot; method will return immediately with an empty list. Otherwise the contents of the boxes will be thawed and the resulting values and references will be returned an an array where each element is a reference to the original contents of each box.</p> <h3>peek</h3>
<pre> ($string,$scalar,$listref,$hashref) = $belt-&gt;peek;
 @lookahead = $belt-&gt;peek( $index );
</pre>
<p>The &quot;peek&quot; method waits for a box to become available at the end of the belt, but does <b>not</b> remove it from the belt like the take method does. It does however thaw the contents and returns the resulting values and references.</p>
<p>For advanced, and mostly internal, usages, it is possible to specify the ordinal number of the box in which to peek.</p>
<p>Please note that there is <b>no</b> guarantee that &quot;take&quot; will give you the same data as which is returned with this method, as any other thread can have taken the boxes off of the belt in the meantime.</p> <h3>peek_dontwait</h3>
<pre> ($string,$scalar,$listref,$hashref) = $belt-&gt;peek_dontwait;
 @lookahead = $belt-&gt;peek_dontwait( $index );
</pre>
<p>The &quot;peek_dontwait&quot; method is like the take_dontwait method, but does <b>not</b> remove the box from the belt if there is one available. If there is a box available, then the contents of the box will be thawed and the resulting values and references are returned. An empty list will be returned if there was no box available at the end of the belt.</p>
<p>For advanced, and mostly internal, usages, it is possible to specify the ordinal number of the box in which to peek.</p>
<p>Please note that there is <b>no</b> guarantee that &quot;take&quot; will give you the same data as which is returned with this method, as any other thread can have taken the boxes off of the belt in the meantime.</p> <h3>onbelt</h3>
<pre> $onbelt = $belt-&gt;onbelt;
</pre>
<p>The &quot;onbelt&quot; method returns the number of boxes that are still in the belt.</p> <h3>maxboxes</h3>
<pre> $belt-&gt;maxboxes( 100 );
 $maxboxes = $belt-&gt;maxboxes;
</pre>
<p>The &quot;maxboxes&quot; method returns the maximum number of boxes that can be on the belt before throttling sets in. The input value, if specified, specifies the new maximum number of boxes that may be on the belt. Throttling will be switched off if the value <b>undef</b> is specified.</p>
<p>Specifying the &quot;maxboxes&quot; field when creating the object with new is equivalent to calling this method.</p>
<p>The minboxes method can be called to specify the minimum number of boxes that must be on the belt before the putting of boxes is allowed again after reaching the maximum number of boxes. By default, half of the &quot;maxboxes&quot; value is assumed.</p> <h3>minboxes</h3>
<pre> $belt-&gt;minboxes( 50 );
 $minboxes = $belt-&gt;minboxes;
</pre>
<p>The &quot;minboxes&quot; method returns the minimum number of boxes that must be on the belt before the putting of boxes is allowed again after reaching the maximum number of boxes. The input value, if specified, specifies the new minimum number of boxes that must be on the belt.</p>
<p>Specifying the &quot;minboxes&quot; field when creating the object with new is equivalent to calling this method.</p>
<p>The maxboxes method can be called to set the maximum number of boxes that may be on the belt before the putting of boxes will be halted.</p> <h3>shutdown</h3>
<pre> $belt-&gt;shutdown;
</pre>
<p>The &quot;shutdown&quot; method performs an orderly shutdown of the belt. It waits until all of the boxes on the belt have been removed before it returns.</p> <h3>thread</h3>
<pre> $thread = $belt-&gt;thread;
</pre>
<p>The &quot;thread&quot; method returns the thread object that is being used for the belt. It returns undef if no separate thread is being used.</p> <h3>tid</h3>
<pre> $tid = $belt-&gt;tid;
</pre>
<p>The &quot;tid&quot; method returns the thread id of the thread object that is being used for the belt. It returns undef if no separate thread is being used.</p> <h2>REQUIRED MODULES</h2>
<pre> load (any)
 Thread::Serialize (any)
 Thread::Tie (0.09)
</pre> <h2>OPTIMIZATIONS</h2>
<p>This module uses load to reduce memory and CPU usage. This causes subroutines only to be compiled in a thread when they are actually needed at the expense of more CPU when they need to be compiled. Simple benchmarks however revealed that the overhead of the compiling single routines is not much more (and sometimes a lot less) than the overhead of cloning a Perl interpreter with a lot of subroutines pre-loaded.</p> <h2>CAVEATS</h2>
<p>Passing unshared values between threads is accomplished by serializing the specified values using Thread::Serialize. Please see the CAVEATS section there for an up-to-date status of what can be passed around between threads.</p> <h2>AUTHOR</h2>
<p>Elizabeth Mattijsen, &lt;liz@dijkmat.nl&gt;.</p>
<p>Maintained by LNATION &lt;email@lnation.org&gt;</p>
<p>Please report bugs to &lt;email@lnation.org&gt;.</p> <h2>HISTORY</h2>
<p>This module started life as Thread::Queue::Any and as a sub-class of Thread::Queue. Using the conveyor belt metaphore seemed more appropriate and therefore the name was changed. To cut the cord with Thread::Queue completely, the belt mechanism was implemented from scratch.</p>
<p>Why would you use Thread::Conveyor over Thread::Queue::Any? Well, Thread::Conveyor has the following extra features:</p>
<dl> 
<dt>It works with Perl 5.8.0</dt> 
<dd>Shared arrays leak memory very badly in Perl 5.8.0. Therefore, you cannot really use Thread::Queue in Perl 5.8.0, and consequently cannot use Thread::Queue::Any in any type of production environment.</dd> 
<dt>It provides throttling</dt> 
<dd>A thread that enqueues very many values quickly, can cause a large amount of memory to be used. With throttling, any thread that enqueues will have to wait until there is &quot;room&quot; on the belt again before continuing. See methods &quot;minboxes&quot; and &quot;maxboxes&quot;.</dd> 
<dt>You can check for a new value without removing it from the belt</dt> 
<dd>Sometimes it can be nice to check whether there is a new value on the belt without actually removing it from the belt. See the &quot;peek&quot; and &quot;peek_dontwait&quot; methods.</dd> 
<dt>You can reset the entire belt</dt> 
<dd>Sometimes you want to be able to reset the contents of the belt. See the &quot;clean&quot; and &quot;clean_dontwait&quot; methods for that.</dd> 
<dt>You can get everything from the belt in one go</dt> 
<dd>Sometimes you want everything that's on the belt in one go. That can also ba accomplished with the &quot;clean&quot; and &quot;clean_dontwait&quot; methods.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004, 2007, 2010 Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;. 2025 LNATION &lt;email@lnation.org&gt; All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>threads, threads::shared, Thread::Queue, Thread::Queue::Any, Thread::Serialize.</p>
