---
title: "Test2::API::Instance(3)"
name: "test2-api-instance"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-instance/"
description: "Test2::API::Instance – Object used by Test2::API under the hood"
---

<p>Test2::API::Instance – Object used by Test2::API under the hood</p> <h2>DESCRIPTION</h2>
<p>This object encapsulates the global shared state tracked by Test2. A single global instance of this package is stored (and obscured) by the Test2::API package.</p>
<p>There is no reason to directly use this package. This package is documented for completeness. This package can change, or go away completely at any time. Directly using, or monkeypatching this package is not supported in any way shape or form.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API::Instance;
    my $obj = Test2::API::Instance-&gt;new;</code></pre><dl> 
<dt>$pid = $obj-&gt;pid</dt> 
<dd>PID of this instance.</dd> 
<dt>$obj-&gt;tid</dt> 
<dd>Thread ID of this instance.</dd> 
<dt>$obj-&gt;<b>reset()</b></dt> 
<dd>Reset the object to defaults.</dd> 
<dt>$obj-&gt;<b>load()</b></dt> 
<dd>Set the internal state to loaded, and run and stored post-load callbacks.</dd> 
<dt>$bool = $obj-&gt;loaded</dt> 
<dd>Check if the state is set to loaded.</dd> 
<dt>$arrayref = $obj-&gt;post_load_callbacks</dt> 
<dd>Get the post-load callbacks.</dd> 
<dt>$obj-&gt;add_post_load_callback(sub { ... })</dt> 
<dd>Add a post-load callback. If load() has already been called then the callback will be immediately executed. If load() has not been called then the callback will be stored and executed later when load() is called.</dd> 
<dt>$hashref = $obj-&gt;<b>contexts()</b></dt> 
<dd>Get a hashref of all active contexts keyed by hub id.</dd> 
<dt>$arrayref = $obj-&gt;context_acquire_callbacks</dt> 
<dd>Get all context acquire callbacks.</dd> 
<dt>$arrayref = $obj-&gt;context_init_callbacks</dt> 
<dd>Get all context init callbacks.</dd> 
<dt>$arrayref = $obj-&gt;context_release_callbacks</dt> 
<dd>Get all context release callbacks.</dd> 
<dt>$arrayref = $obj-&gt;pre_subtest_callbacks</dt> 
<dd>Get all pre-subtest callbacks.</dd> 
<dt>$obj-&gt;add_context_init_callback(sub { ... })</dt> 
<dd>Add a context init callback. Subs are called every time a context is created. Subs get the newly created context as their only argument.</dd> 
<dt>$obj-&gt;add_context_release_callback(sub { ... })</dt> 
<dd>Add a context release callback. Subs are called every time a context is released. Subs get the released context as their only argument. These callbacks should not call release on the context.</dd> 
<dt>$obj-&gt;add_pre_subtest_callback(sub { ... })</dt> 
<dd>Add a pre-subtest callback. Subs are called every time a subtest is going to be run. Subs get the subtest name, coderef, and any arguments.</dd> 
<dt>$obj-&gt;<b>set_exit()</b></dt> 
<dd>This is intended to be called in an &quot;END { ... }&quot; block. This will look at test state and set $?. This will also call any end callbacks, and wait on child processes/threads.</dd> 
<dt>$obj-&gt;set_ipc_pending($val)</dt> 
<dd>Tell other processes and threads there is a pending event. $val should be a unique value no other thread/process will generate. <p><b>Note:</b> This will also make the current process see a pending event.</p> </dd> 
<dt>$pending = $obj-&gt;<b>get_ipc_pending()</b></dt> 
<dd>This returns -1 if it is not possible to know. <p>This returns 0 if there are no pending events.</p> <p>This returns 1 if there are pending events.</p> </dd> 
<dt>$timeout = $obj-&gt;ipc_timeout;</dt> 
 
<dt>$obj-&gt;set_ipc_timeout($timeout);</dt> 
<dd>How long to wait for child processes and threads before aborting.</dd> 
<dt>$drivers = $obj-&gt;ipc_drivers</dt> 
<dd>Get the list of IPC drivers.</dd> 
<dt>$obj-&gt;add_ipc_driver($DRIVER_CLASS)</dt> 
<dd>Add an IPC driver to the list. The most recently added IPC driver will become the global one during initialization. If a driver is added after initialization has occurred a warning will be generated:  <pre>    &quot;IPC driver $driver loaded too late to be used as the global ipc driver&quot;
    </pre> </dd> 
<dt>$bool = $obj-&gt;ipc_polling</dt> 
<dd>Check if polling is enabled.</dd> 
<dt>$obj-&gt;enable_ipc_polling</dt> 
<dd>Turn on polling. This will cull events from other processes and threads every time a context is created.</dd> 
<dt>$obj-&gt;disable_ipc_polling</dt> 
<dd>Turn off IPC polling.</dd> 
<dt>$bool = $obj-&gt;no_wait</dt> 
 
<dt>$bool = $obj-&gt;set_no_wait($bool)</dt> 
<dd>Get/Set no_wait. This option is used to turn off process/thread waiting at exit.</dd> 
<dt>$arrayref = $obj-&gt;exit_callbacks</dt> 
<dd>Get the exit callbacks.</dd> 
<dt>$obj-&gt;add_exit_callback(sub { ... })</dt> 
<dd>Add an exit callback. This callback will be called by set_exit().</dd> 
<dt>$bool = $obj-&gt;finalized</dt> 
<dd>Check if the object is finalized. Finalization happens when either ipc(), stack(), or format() are called on the object. Once finalization happens these fields are considered unchangeable (not enforced here, enforced by Test2).</dd> 
<dt>$ipc = $obj-&gt;ipc</dt> 
<dd>Get the one true IPC instance.</dd> 
<dt>$obj-&gt;ipc_disable</dt> 
<dd>Turn IPC off</dd> 
<dt>$bool = $obj-&gt;ipc_disabled</dt> 
<dd>Check if IPC is disabled</dd> 
<dt>$stack = $obj-&gt;stack</dt> 
<dd>Get the one true hub stack.</dd> 
<dt>$formatter = $obj-&gt;formatter</dt> 
<dd>Get the global formatter. By default this is the 'Test2::Formatter::TAP' package. This could be any package that implements the write() method. This can also be an instantiated object.</dd> 
<dt>$bool = $obj-&gt;<b>formatter_set()</b></dt> 
<dd>Check if a formatter has been set.</dd> 
<dt>$obj-&gt;add_formatter($class)</dt> 
 
<dt>$obj-&gt;add_formatter($obj)</dt> 
<dd>Add a formatter. The most recently added formatter will become the global one during initialization. If a formatter is added after initialization has occurred a warning will be generated:  <pre>    &quot;Formatter $formatter loaded too late to be used as the global formatter&quot;
    </pre> </dd> 
<dt>$obj-&gt;set_add_uuid_via(sub { ... })</dt> 
 
<dt>$sub = $obj-&gt;<b>add_uuid_via()</b></dt> 
<dd>This allows you to provide a UUID generator. If provided UUIDs will be attached to all events, hubs, and contexts. This is useful for storing, tracking, and linking these objects. <p>The sub you provide should always return a unique identifier. Most things will expect a proper UUID string, however nothing in Test2::API enforces this.</p> <p>The sub will receive exactly 1 argument, the type of thing being tagged 'context', 'hub', or 'event'. In the future additional things may be tagged, in which case new strings will be passed in. These are purely informative, you can (and usually should) ignore them.</p> </dd>
</dl><h2>SOURCE</h2>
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
