---
title: "AnyEvent::Processor(3)"
name: "anyevent-processor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-processor/"
description: "AnyEvent::Processor – Base class to define an event-driven (AnyEvent) task that could periodically be interrupted by a watcher"
---

<p>AnyEvent::Processor – Base class to define an event-driven (AnyEvent) task that could periodically be interrupted by a watcher</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>  package FridgeMonitoring;
  
  use Moose;
  extends 'AnyEvent::Processor';
  use TemperatureSensor;
  
  has sensors =&gt; (is =&gt; 'rw', isa =&gt; 'ArrayRef[TemperatureSensor]');
  has min =&gt; (is =&gt; 'rw', isa =&gt; 'Int', default =&gt; '10');
  has max =&gt; (is =&gt; 'rw', isa =&gt; 'Int', default =&gt; '20');
  
  
  sub process {
      my $self = shift;
  
      my @failed;
      for my $sensor ( @{$self-&gt;sensors} ) {
          next if $self-&gt;sensor-&gt;temperature &gt;= $self-&gt;min &amp;&amp;
                  $self-&gt;sensor-&gt;temperature &lt;= $self-&gt;max;
          push @failed, $sensor;
      }
      if ( @failed ) {
          # Send an email to someone with the list of failed fridges
      }
  }
  
  sub process_message {
      my $self = shift;
      say "[", $self-&gt;count, "] Fridges testing";
  }
package Main;
use FridgeMonitoring;
my $processor = FridgeMonitoring-&gt;new(
sensors =&gt; # Get a list of fridge sensors from somewhere
min =&gt; 0,
max =&gt; 40, ); $processor-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>A processor task based on this class process anything that can be divided into processing clusters. Each cluster is processed one by one by calling the <b>process()</b> method. A count is incremented at the end of each cluster. By default, a AnyEvent::Processor::Watcher is associated with the class, interrupting the processing each second for calling &quot;process_message&quot;.</p> <h2>ATTRIBUTES</h2> <h3>verbose</h3>
<p>Verbose mode. In this mode an AnyEvent::Processor::Watcher is automatically created, with a 1s timeout, and action directly sent to this class. You can create your own watcher subclassing AnyEvent::Processor::Watcher.</p> <h3>watcher</h3>
<p>An AnyEvent::Processor::Watcher.</p> <h3>count</h3>
<p>Number of items which have been processed.</p> <h3>blocking</h3>
<p>Is it a blocking task (not a task). False by default.</p> <h2>METHODS</h2> <h3>run</h3>
<p>Run the process.</p> <h3>start_process</h3>
<p>Something to do at beginning of the process.</p> <h3>start_message</h3>
<p>Something to say about the process. Called by default watcher when verbose mode is enabled. By default, just send to STDOUT 'Start process...'. Your class can display another message, or do something else, like sending an email, or a notification to a monitoring system like Nagios.</p> <h3>process</h3>
<p>Process something and increment count. This method has to be surclassed by you class if you want to do someting else than incrementing the &quot;count&quot; attribute.</p> <h3>process_message</h3>
<p>Say something about the process. Called by default watcher (verbose mode) each 1s. By default, just display the &quot;count&quot; value. Your processor can display something else than just the number of processing clusters already processed. If your processor monitor the temperature of your fridge, you can display it...</p> <h3>end_process</h3>
<p>Do something at the end of the process.</p> <h3>end_message</h3>
<p>Say something at the end of the process. Called by default watcher.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::Processor::Converion</li> <li>AnyEvent::Processor::Watcher</li>
</ul> <h2>AUTHOR</h2>
<p>Frédéric Demians &lt;f.demians@tamil.fr&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Fréderic Demians.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
