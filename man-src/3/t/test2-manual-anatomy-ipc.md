---
title: "Test2::Manual::Anatomy::IPC(3)"
name: "test2-manual-anatomy-ipc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-anatomy-ipc/"
description: "Test2::Manual::Anatomy::IPC – Manual for the IPC system."
---

<p>Test2::Manual::Anatomy::IPC – Manual for the IPC system.</p> <h2>DESCRIPTION</h2>
<p>This document describes the IPC system.</p> <h2>WHAT IS THE IPC SYSTEM</h2>
<p>The IPC system is activated by loading Test2::IPC. This makes hubs process/thread aware, and makes them forward events along to the parent process/thread as necessary.</p> <h2>HOW DOES THE IPC SYSTEM AFFECT EVERYTHING?</h2>
<p>Test2::API and Test2::API::Instance have some behaviors that trigger if Test2::IPC is loaded before the global state is initialized. Mainly an IPC driver will be initiated and stored in the global state.</p>
<p>If an IPC driver is initialized then all hubs will be initialized with a reference to the driver instance. If a hub has an IPC driver instance it will use it to forward events to parent processes and threads.</p> <h2>WHAT DOES AN IPC DRIVER DO?</h2>
<p>An Test2::IPC::Driver provides a way to send event data to a destination process+thread+hub (or to all globally). The driver must also provide a way for a process/thread/hub to read in any pending events that have been sent to it.</p> <h2>HOW DOES THE DEFAULT IPC DRIVER WORK?</h2>
<p>The default IPC driver is Test2::IPC::Driver::Files. This default driver, when initialized, starts by creating a temporary directory. Any time an event needs to be sent to another process/thread/hub, the event will be written to a file using Storable. The file is written with the destination process, thread, and hub as part of the filename. All hubs will regularly check for pending IPC events and will process them.</p>
<p>This driver is further optimized using a small chunk of SHM. Any time a new event is sent via IPC the shm is updated to have a new value. Hubs will not bother checking for new IPC events unless the shm value has changed since their last poll. A result of this is that the IPC system is surprisingly fast, and does not waste time polling the hard drive when there are no pending events.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
