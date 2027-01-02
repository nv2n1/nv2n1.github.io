---
title: "Math::Base::Convert::Shortcuts(3)"
name: "math-base-convert-shortcuts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-base-convert-shortcuts/"
description: "Math::Base::Convert::Shortcuts – methods for converting powers of 2 bases"
---

<p>Math::Base::Convert::Shortcuts – methods for converting powers of 2 bases</p> <h2>DESCRIPTION</h2>
<p>This module contains two primary methods that convert bases that are exact powers of 2 to and from base 2^32 faster than can be done by pure perl math.</p>
<ul> <li>$bc-&gt;useFROMbaseShortcuts <p>This method converts FROM an input base number to a long n*32 bit register</p> </li> <li>$output = $bc-&gt;useTObaseShortcuts; <p>This method converts an n*32 bit registers TO an output base number.</p> </li> <li>EXPORTS <p>None</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Michael Robinton, michael@bizsystems.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2015, Michael Robinton</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
