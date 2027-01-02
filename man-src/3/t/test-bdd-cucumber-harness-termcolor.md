---
title: "Test::BDD::Cucumber::Harness::TermColor(3)"
name: "test-bdd-cucumber-harness-termcolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-harness-termcolor/"
description: "Test::BDD::Cucumber::Harness::TermColor – Prints colorized text to the screen"
---

<p>Test::BDD::Cucumber::Harness::TermColor – Prints colorized text to the screen</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>A Test::BDD::Cucumber::Harness subclass that prints test output, colorized, to the terminal.</p> <h2>CONFIGURABLE ENV</h2> <h3>ANSI_COLORS_DISABLED</h3>
<p>You can use Term::ANSIColor's &quot;ANSI_COLORS_DISABLED&quot; to turn off colors in the output.</p> <h2>CONFIGURABLE ATTRIBUTES</h2> <h3>fh</h3>
<p>A filehandle to write output to; defaults to &quot;STDOUT&quot;</p> <h3>theme</h3>
<p>Name of the theme to use for colours. Defaults to `dark`. Themes are defined in the private attribute &quot;_themes&quot;, and currently include `light` and `dark`</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
