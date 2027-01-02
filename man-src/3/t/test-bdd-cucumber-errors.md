---
title: "Test::BDD::Cucumber::Errors(3)"
name: "test-bdd-cucumber-errors"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-errors/"
description: "Test::BDD::Cucumber::Errors – Consistently formatted errors"
---

<p>Test::BDD::Cucumber::Errors – Consistently formatted errors</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Consistently formatted errors</p> <h2>NOTE</h2>
<p>This module is not intended to help throw error classes, simply to provide helpers for consistently formatting certain errors. Most of the errors thrown in practice are errors with the input test scenarios, and it's helpful to have the location of the error and context when debugging those. Perhaps in the future these can return error objects.</p>
<p>All current uses (2016-02-09) just pass the results straight to die, so I have decided to UTF8 encode the error message on the basis that this probably constitutes an application boundary.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::BDD::Cucumber::Errors qw/parse_error_from_line/;
  parse_error_from_line(
    "Your input was bad",
    $line
  );</code></pre><h2>PARSER ERRORS</h2> <h3>parse_error_from_line</h3>
<p>Generates a parser error from a Test::BDD::Cucumber::Model::Line object, and error reason:</p>

<pre>  parse_error_from_line(
    &quot;Your input was bad&quot;,
    $line
  );
</pre> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2014-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
