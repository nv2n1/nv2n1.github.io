---
title: "Linux::FD(3)"
name: "linux-fd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-fd/"
description: "Linux::FD – Linux specific special filehandles"
---

<p>Linux::FD – Linux specific special filehandles</p> <h2>VERSION</h2>
<p>version 0.017</p> <h2>DESCRIPTION</h2>
<p>Linux::FD provides you Linux specific special file handles. These are</p>
<ul> <li>Event filehandles</li> <li>Signal filehandles</li> <li>Timer filehandles</li>
</ul>
<p>These allow you to use conventional polling mechanisms to wait for a large variety of events.</p> <h2>FUNCTIONS</h2> <h3>eventfd($initial_value, @flags)</h3>
<p>This creates an eventfd handle. See Linux::FD::Event for more information on it.</p> <h3>signalfd($sigset)</h3>
<p>This creates an signalfd handle. See Linux::FD::Signal for more information on it.</p> <h3>timerfd($clock_id)</h3>
<p>This creates an timerfd handle. See Linux::FD::Timer for more information on it.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
