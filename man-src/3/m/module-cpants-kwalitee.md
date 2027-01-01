---
title: "Module::CPANTS::Kwalitee(3)"
name: "module-cpants-kwalitee"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee/"
description: "Module::CPANTS::Kwalitee – Interface to Kwalitee generators"
---

<p>Module::CPANTS::Kwalitee – Interface to Kwalitee generators</p> <h2>SYNOPSIS</h2>
<pre><code>  my $mck = Module::CPANTS::Kwalitee-&gt;new;
  my @generators = $mck-&gt;generators;</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>new</i></p>
<p>Plain old constructor.</p>
<p>Loads all Plugins.</p>
<p><i>get_indicators</i></p>
<p>Get the list of all Kwalitee indicators, either as an ARRAY or ARRAYREF.</p>
<p><i>get_indicators_hash</i></p>
<p>Get the list of all Kwalitee indicators as an HASHREF.</p>
<p><i>core_indicator_names</i></p>
<p>Get a list of core indicator names (NOT the whole indicator HASHREF).</p>
<p><i>optional_indicator_names</i></p>
<p>Get a list of optional indicator names (NOT the whole indicator HASHREF).</p>
<p><i>experimental_indicator_names</i></p>
<p>Get a list of experimental indicator names (NOT the whole indicator HASHREF).</p>
<p><i>all_indicator_names</i></p>
<p>Get a list of all indicator names (NOT the whole indicator HASHREF).</p>
<p><i>available_kwalitee</i></p>
<p>Get the number of available kwalitee points</p>
<p><i>total_kwalitee</i></p>
<p>Get the total number of kwalitee points. This is bigger the available_kwalitee as some kwalitee metrics are marked as 'extra' (e.g. &quot;is_prereq&quot;).</p> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2006, 2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
