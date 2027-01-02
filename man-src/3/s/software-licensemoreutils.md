---
title: "Software::LicenseMoreUtils(3)"
name: "software-licensemoreutils"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-licensemoreutils/"
description: "Software::LicenseMoreUtils – More utilities and a summary for Software::License"
---

<p>Software::LicenseMoreUtils – More utilities and a summary for Software::License</p> <h2>VERSION</h2>
<p>version 1.009</p> <h2>SYNOPSIS</h2>
<pre><code> use Software::LicenseMoreUtils;
 my $lic = Software::LicenseMoreUtils-&gt;new_from_short_name({
    short_name =&gt; 'Apache-2.0', # or GPL-2+, Artistic-2 ...
    holder =&gt; 'X. Ample' # unlike Software::License, holder is optional
 });
 # On Debian, return a license summary, returns license text elsewhere
 # with ot without copyright notice, depending if holder is set.
 my $text = $lic-&gt;summary_or_text;
 # returns license full text
 my $text = $lic-&gt;text;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides more utilities for Software::License:</p>
<ul> <li>Method &quot;new_from_short_name&quot; returns a Software::LicenseMoreUtils::LicenseWithSummary object that provides all functionalities of &quot;Software::License::*&quot; objects and a summary on some Linux distribution (see below).</li> <li>&quot;new_from_short_name&quot; accepts more short names than Software::LicenseUtils</li> <li>&quot;new_from_short_name&quot; accepts &quot;or any later version&quot; variant of GPL licenses. When a short name like &quot;GPL-3+&quot; is used, the license summary contains &quot;or (at your option) any later version&quot; statement.</li> <li>Software::License::LGPL-2 license is also provided. Even though license &quot;LGPL-2.1&quot; is preferred over &quot;LGPL-2&quot;, some software in Debian use &quot;LGPL-2&quot;.</li>
</ul> <h2>License summary</h2>
<p>In some distribution like Debian, all packages should come with the full text of the licenses of the package software.</p>
<p>To avoid many duplication of long license text, the text of the most common licenses are provided in &quot;/usr/share/common-licenses&quot; directory. Then the license text of a package need only to provide a summary of the license that refer to the location of the common license.</p>
<p>All summaries are provided for Debian (so, for Ubuntu). Other distributions are welcome to send pull request for their license summaries.</p> <h2>Methods</h2> <h3>new_from_short_name</h3>
<pre> my $license_object = Software::LicenseMoreUtils-&gt;new_from_short_name({
      short_name =&gt; 'GPL-1', # mandatory
      holder =&gt; 'X. Ample' # optional
 }) ;
</pre>
<p>Unlike Software::License, the &quot;Holder&quot; parameter is optional. When set, &quot;summary_or_text&quot; in Software::LicenseMoreUtils::LicenseWithSummary returns a copyright notice with the text of the summary of the license.</p>
<p>Returns a new Software::LicenseMoreUtils::LicenseWithSummary object which is a Software::License wrapped with a summary. This is a drop-in replacement for the Software::License object as all methods are delegated to the underlying Software::License object.</p>
<p>Known short license names are &quot;GPL-*&quot;, &quot;LGPL-*&quot; , and their &quot;or later version&quot; variant &quot;GPL-*+&quot;, &quot;LGPL-*+&quot; &quot;Artistic&quot; and &quot;Artistic-*&quot;. Unlike vanilla Software::License, this module accepts license name with &quot;-&quot; (e.g. &quot;GPL-2&quot;) along with &quot;_&quot; (e.g. &quot;&quot;GPL_2&quot;&quot;).</p>
<p>SPDX v3 identifiers can also be used as short names. I.e. short names like &quot;GPL-2.0-only&quot; or &quot;LGPL-2.1-or-later&quot; are supported.</p>
<p>If the short name is not known, this method tries to create a license object with &quot;Software::License&quot; and the specified short name (e.g. &quot;Software::License::MIT&quot; with &quot;short_name =&gt; 'MIT'&quot; or &quot;Software::License::Apache_2_0&quot; with &quot;short_name =&gt; 'Apache-2.0'&quot;).</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018, 2022 by Dominique Dumont.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
