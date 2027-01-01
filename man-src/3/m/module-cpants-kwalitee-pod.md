---
title: "Module::CPANTS::Kwalitee::Pod(3)"
name: "module-cpants-kwalitee-pod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-pod/"
description: "Module::CPANTS::Kwalitee::Pod – Check Pod"
---

<p>Module::CPANTS::Kwalitee::Pod – Check Pod</p> <h2>SYNOPSIS</h2>
<p>Some of the check in this module has moved to Module::CPANTS::SiteKwalitee::Pod &lt;https://github.com/cpants/Module-CPANTS-SiteKwalitee&gt; to double-check the pod correctness on the server side.</p><p>If you do care, it is recommended to add a test to test pod (with Test::Pod) in "xt/" directory in your distribution.</p><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 100.</p>
<p><i>analyse</i></p>
<p>Parses pod to see if it has a proper abstract.</p>
<p><i>kwalitee_indicators</i></p>
<p>Returns the Kwalitee Indicators data structure.</p>
<ul> <li>has_abstract_in_pod</li> <li>no_abstract_stub_in_pod</li>
</ul> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2006, 2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
