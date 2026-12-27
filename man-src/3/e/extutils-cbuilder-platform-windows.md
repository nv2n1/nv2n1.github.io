---
title: "ExtUtils::CBuilder::Platform::Windows(3)"
name: "extutils-cbuilder-platform-windows"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-cbuilder-platform-windows/"
description: "ExtUtils::CBuilder::Platform::Windows – Builder class for Windows platforms"
---

<p>ExtUtils::CBuilder::Platform::Windows – Builder class for Windows platforms</p> <h2>DESCRIPTION</h2>
<p>This module implements the Windows-specific parts of ExtUtils::CBuilder. Most of the Windows-specific stuff has to do with compiling and linking C code. Currently we support the 3 compilers perl itself supports: MSVC, BCC, and GCC.</p>
<p>This module inherits from &quot;ExtUtils::CBuilder::Base&quot;, so any functionality not implemented here will be implemented there. The interfaces are defined by the ExtUtils::CBuilder documentation.</p> <h2>AUTHOR</h2>
<p>Ken Williams &lt;ken@mathforum.org&gt;</p>
<p>Most of the code here was written by Randy W. Sims &lt;RandyS@ThePierianSpring.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>ExtUtils::CBuilder</b>(3), <b>ExtUtils::MakeMaker</b>(3)</p>
