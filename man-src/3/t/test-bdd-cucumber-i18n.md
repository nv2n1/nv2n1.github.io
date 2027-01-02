---
title: "Test::BDD::Cucumber::I18n(3)"
name: "test-bdd-cucumber-i18n"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-i18n/"
description: "Test::BDD::Cucumber::I18N – Internationalization"
---

<p>Test::BDD::Cucumber::I18N – Internationalization</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Internationalization of feature files and step definitions.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::BDD::Cucumber::I18n
      qw(languages has_language langdef);
  # get codes of supported languages
  my @supported_languages = languages();
  # look up if a language is supported
  my $language_is_supported = has_language('de');
  # get definition of a language
  my $langdef = langdef('de');
  # get readable keyword definitions
  my $string = readable_keywords</code></pre><h2>METHODS</h2> <h3>languages</h3>
<p>Get codes of supported languages.</p> <h3>has_language($language)</h3>
<p>Check if a language is supported. Takes as argument the language abbreviation defined in &quot;share/i18n.json&quot;.</p> <h3>langdef($language)</h3>
<p>Get definition of a language. Takes as argument the language abbreviation defined in &quot;share/i18n.json&quot;.</p> <h3>readable_keywords($string, $transform)</h3>
<p>Get readable keyword definitions.</p> <h3>keyword_to_subname</h3>
<p>Return a keyword into a subname with non-word characters removed.</p> <h2>LANGUAGES</h2>
<p>Languages are defined in Test::BDD::Cucumber::I18N::Data, and have been lifted from the Gherkin distribution.</p> <h2>AUTHOR</h2>
<p>Gregor Goldbach &quot;glauschwuffel@nomaden.org&quot; (based on the works of Pablo Duboue)</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2014-2019, Gregor Goldbach; Licensed under the same terms as Perl
</pre>
