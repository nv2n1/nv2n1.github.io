---
title: "libdrop_ambient(7)"
name: "libdrop_ambient"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libdrop_ambient/"
description: "libdrop_ambient – force application started with ambient capabilities to drop them"
---

<p>libdrop_ambient – force application started with ambient capabilities to drop them</p>
 <h2>DESCRIPTION</h2>
<p>This library can be used via LD_PRELOAD to force an application started with ambient capabilities to drop them. It leaves other capabilities intact. This can also be linked against and automatically does the right thing. You do not need to make any calls into the library because all the work is done in the constructor which runs before main() is called.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
