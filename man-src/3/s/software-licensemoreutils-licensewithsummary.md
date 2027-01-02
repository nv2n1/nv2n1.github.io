---
title: "Software::LicenseMoreUtils::LicenseWithSummary(3)"
name: "software-licensemoreutils-licensewithsummary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-licensemoreutils-licensewithsummary/"
description: "Software::LicenseMoreUtils::LicenseWithSummary – Software::License with a summary"
---

<p>Software::LicenseMoreUtils::LicenseWithSummary – Software::License with a summary</p> <h2>VERSION</h2>
<p>version 1.009</p> <h2>SYNOPSIS</h2>
<p>See Software::LicenseMoreUtils. This class should be created with "new_from_short_name" in Software::LicenseMoreUtils</p><h2>DESCRIPTION</h2>
<p>This module provides a wrapper around all &quot;Software::License::*&quot; to add a summary.</p> <h2>Methods</h2>
<p>This class provides all the methods of the underlying Software::License object and the following methods.</p> <h3>summary</h3>
<p>Returns the license summary, or an empty string.</p> <h3>summary_or_text</h3>
<p>Returns the license summary or the text of the license. Like &quot;fulltext&quot; in Software::License, this method also returns the copyright notice <b>if</b> &quot;holder&quot; parameter was set when calling &quot;new_from_short_name&quot; in Software::LicenseMoreUtils.</p> <h3>distribution</h3>
<p>Returns the name of the Linux distribution found by this module. This method is intended for tests or debugging.</p> <h3>license_class</h3>
<p>Returns the Perl class name of the underlying Software::License object. E.g. &quot;Software::License::AGPL_3&quot;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018, 2022 by Dominique Dumont.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
