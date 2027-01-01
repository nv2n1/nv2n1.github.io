---
title: "Date::Manip::TZ_Base(3)"
name: "date-manip-tz_base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-tz_base/"
description: "Date::Manip::TZ_Base – Methods common to the TZ and Base classes"
---

<p>Date::Manip::TZ_Base – Methods common to the TZ and Base classes</p> <h2>SYNOPSIS</h2>
<p>The Date::Manip::TZ_Base class is a second base class used for the following Date::Manip classes:</p><dl> 
<dt>Date::Manip::Base</dt> 
 
<dt>Date::Manip::TZ</dt> 

</dl><p>This module is not intended to be called directly and performs no useful function by itself. Instead, use the various derived classes which inherit from it.</p><h2>DESCRIPTION</h2>
<p>This module contains no public methods and is used internally by the Base and TZ classes. In some instances, basic date operations depend on timezone information, and all timezone operations depend on the base class. In order to avoid a circular dependency, I created this class which allowed me to avoid that.</p> <h2>KNOWN BUGS</h2>
<p>None known.</p> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
