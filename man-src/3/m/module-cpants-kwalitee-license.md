---
title: "Module::CPANTS::Kwalitee::License(3)"
name: "module-cpants-kwalitee-license"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-license/"
description: "Module::CPANTS::Kwalitee::License – Checks if there is a license"
---

<p>Module::CPANTS::Kwalitee::License – Checks if there is a license</p> <h2>SYNOPSIS</h2>
<pre><code>Checks if the distribution specifies a license.</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 100.</p>
<p><i>analyse</i></p>
<p>&quot;MCK::License&quot; checks if there's a &quot;license&quot; field &quot;META.yml&quot;. Additionally, it looks for a file called LICENSE and a POD section named LICENSE</p>
<p><i>kwalitee_indicators</i></p>
<p>Returns the Kwalitee Indicators data structure.</p>
<ul> <li>meta_yml_has_license</li> <li>has_known_license_in_source_file</li> <li>has_license_in_source_file</li> <li>has_human_readable_license</li> <li>has_separate_license_file</li>
</ul> <h3>License information</h3>
<p>Places where the license information is taken from:</p>
<p>Has a LICENSE file file_license 1|0</p>
<p>Content of LICENSE file matches License X from Software::License</p>
<p>License in META.yml</p>
<p>License in META.yml matches one of the known licenses</p>
<p>License in source files recognized by Software::LicenseUtils For each file keep where is was it recognized.</p>
<p>Has license or copyright entry in pod (that might not be recognized by Software::LicenseUtils)</p>
<p># has_license</p> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt; and Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>Copyright © 2006–2008 Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
