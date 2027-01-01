---
title: "Module::CPANTS::Kwalitee::MetaYML(3)"
name: "module-cpants-kwalitee-metayml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-metayml/"
description: "Module::CPANTS::Kwalitee::MetaYML – Checks data available in META.yml"
---

<p>Module::CPANTS::Kwalitee::MetaYML – Checks data available in META.yml</p> <h2>SYNOPSIS</h2>
<pre><code>Checks various pieces of information in META.yml</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 10. &quot;MetaYML&quot; should be checked earlier than &quot;Files&quot; to handle &quot;no_index&quot; correctly.</p>
<p><i>analyse</i></p>
<p>&quot;MCK::MetaYML&quot; checks &quot;META.yml&quot;.</p>
<p><i>kwalitee_indicators</i></p>
<p>Returns the Kwalitee Indicators data structure.</p>
<ul> <li>meta_yml_is_parsable</li> <li>meta_yml_has_provides</li> <li>meta_yml_conforms_to_known_spec</li> <li>meta_yml_declares_perl_version</li> <li>meta_yml_has_repository_resource</li> <li>meta_json_is_parsable</li> <li>meta_json_conforms_to_known_spec</li>
</ul> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt; and Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>Copyright © 2006–2008 Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
