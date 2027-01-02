---
title: "Test2::Compare::Type(3)"
name: "test2-compare-type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-type/"
description: "Test2::Compare::Type – Use a type to validate values in a deep comparison."
---

<p>Test2::Compare::Type – Use a type to validate values in a deep comparison.</p> <h2>DESCRIPTION</h2>
<p>This allows you to validate a value's type in a deep comparison. Sometimes a value just needs to look right, it may not need to be exact. An example is that you care that your code always returns an integer, but you don't care whether it is 192 or 3.</p> <h2>CAVEATS</h2>
<p>The definitions of Boolean, integer and number are exactly the same as those in Scalar::Type, which this is a thin wrapper around.</p> <h2>SEE ALSO</h2>
<p>Scalar::Type</p>
<p>Test2::Tools::Type</p>
<p>Test2</p> <h2>BUGS</h2>
<p>If you find any bugs please report them on Github, preferably with a test case.</p> <h2>FEEDBACK</h2>
<p>I welcome feedback about my code, especially constructive criticism.</p> <h2>AUTHOR, COPYRIGHT and LICENCE</h2>
<p>Mostly cargo-culted from Test2::Compare::Pattern. Differences from that are Copyright 2024 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>CONSPIRACY</h2>
<p>This module is also free-as-in-mason software.</p>
