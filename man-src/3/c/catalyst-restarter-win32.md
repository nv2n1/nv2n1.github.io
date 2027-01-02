---
title: "Catalyst::Restarter::Win32(3)"
name: "catalyst-restarter-win32"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-restarter-win32/"
description: "Catalyst::Restarter::Win32 – Uses Proc::Background to manage process restarts"
---

<p>Catalyst::Restarter::Win32 – Uses Proc::Background to manage process restarts</p> <h2>DESCRIPTION</h2>
<p>This class uses Proc::Background, which in turn uses Win32::Process. The new process is run using the same command-line as the original script, but without any restart-based options.</p>
<p>This is a big hack, but using forks just does not work on Windows.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Restarter, Catalyst, &lt;File::ChangeNotify&gt;</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
