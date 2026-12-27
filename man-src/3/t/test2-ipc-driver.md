---
title: "Test2::IPC::Driver(3)"
name: "test2-ipc-driver"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-ipc-driver/"
description: "Test2::IPC::Driver – Base class for Test2 IPC drivers."
---

<p>Test2::IPC::Driver – Base class for Test2 IPC drivers.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Test2::IPC::Driver::MyDriver;
    use base 'Test2::IPC::Driver';
    ...</code></pre><h2>METHODS</h2>
<dl> 
<dt>$self-&gt;abort($msg)</dt> 
<dd>If an IPC encounters a fatal error it should use this. This will print the message to STDERR with 'IPC Fatal Error: ' prefixed to it, then it will forcefully exit 255. IPC errors may occur in threads or processes other than the main one, this method provides the best chance of the harness noticing the error.</dd> 
<dt>$self-&gt;abort_trace($msg)</dt> 
<dd>This is the same as &quot;$ipc-&gt;abort($msg)&quot; except that it uses &quot;Carp::longmess&quot; to add a stack trace to the message.</dd>
</dl> <h2>LOADING DRIVERS</h2>
<p>Test2::IPC::Driver has an import() method. All drivers inherit this import method. This import method registers the driver.</p>
<p>In most cases you just need to load the desired IPC driver to make it work. You should load this driver as early as possible. A warning will be issued if you load it too late for it to be effective.</p>

<pre>    use Test2::IPC::Driver::MyDriver;
    ...
</pre> <h2>WRITING DRIVERS</h2>
<pre>    package Test2::IPC::Driver::MyDriver;
    use strict;
    use warnings;
    use base 'Test2::IPC::Driver';
    sub is_viable {
        return 0 if $^O eq 'win32'; # Will not work on windows.
        return 1;
    }
    sub add_hub {
        my $self = shift;
        my ($hid) = @_;
        ... # Make it possible to contact the hub
    }
    sub drop_hub {
        my $self = shift;
        my ($hid) = @_;
        ... # Nothing should try to reach the hub anymore.
    }
    sub send {
        my $self = shift;
        my ($hid, $e, $global) = @_;
        ... # Send the event to the proper hub.
        # This may notify other procs/threads that there is a pending event.
        Test2::API::test2_ipc_set_pending($uniq_val);
    }
    sub cull {
        my $self = shift;
        my ($hid) = @_;
        my @events = ...; # Here is where you get the events for the hub
        return @events;
    }
    sub waiting {
        my $self = shift;
        ... # Notify all listening procs and threads that the main
        ... # process/thread is waiting for them to finish.
    }
    1;
</pre> <h3>METHODS SUBCLASSES MUST IMPLEMENT</h3>
<dl> 
<dt>$ipc-&gt;is_viable</dt> 
<dd>This should return true if the driver works in the current environment. This should return false if it does not. This is a CLASS method.</dd> 
<dt>$ipc-&gt;add_hub($hid)</dt> 
<dd>This is used to alert the driver that a new hub is expecting events. The driver should keep track of the process and thread ids, the hub should only be dropped by the proc+thread that started it.  <pre>    sub add_hub {
        my $self = shift;
        my ($hid) = @_;
        ... # Make it possible to contact the hub
    }
    </pre> </dd> 
<dt>$ipc-&gt;drop_hub($hid)</dt> 
<dd>This is used to alert the driver that a hub is no longer accepting events. The driver should keep track of the process and thread ids, the hub should only be dropped by the proc+thread that started it (This is the drivers responsibility to enforce).  <pre>    sub drop_hub {
        my $self = shift;
        my ($hid) = @_;
        ... # Nothing should try to reach the hub anymore.
    }
    </pre> </dd> 
<dt>$ipc-&gt;send($hid, $event);</dt> 
 
<dt>$ipc-&gt;send($hid, $event, $global);</dt> 
<dd>Used to send events from the current process/thread to the specified hub in its process+thread.  <pre>    sub send {
        my $self = shift;
        my ($hid, $e) = @_;
        ... # Send the event to the proper hub.
        # This may notify other procs/threads that there is a pending event.
        Test2::API::test2_ipc_set_pending($uniq_val);
    }
    </pre> <p>If $global is true then the driver should send the event to all hubs in all processes and threads.</p> </dd> 
<dt>@events = $ipc-&gt;cull($hid)</dt> 
<dd>Used to collect events that have been sent to the specified hub.  <pre>    sub cull {
        my $self = shift;
        my ($hid) = @_;
        my @events = ...; # Here is where you get the events for the hub
        return @events;
    }
    </pre> </dd> 
<dt>$ipc-&gt;<b>waiting()</b></dt> 
<dd>This is called in the parent process when it is complete and waiting for all child processes and threads to complete.  <pre>    sub waiting {
        my $self = shift;
        ... # Notify all listening procs and threads that the main
        ... # process/thread is waiting for them to finish.
    }
    </pre> </dd>
</dl> <h3>METHODS SUBCLASSES MAY IMPLEMENT OR OVERRIDE</h3>
<dl> 
<dt>$ipc-&gt;driver_abort($msg)</dt> 
<dd>This is a hook called by &quot;Test2::IPC::Driver-&gt;abort()&quot;. This is your chance to cleanup when an abort happens. You cannot prevent the abort, but you can gracefully except it.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
