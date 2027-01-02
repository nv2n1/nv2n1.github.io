---
title: "App::CELL::Test::LogToFile(3)"
name: "app-cell-test-logtofile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-test-logtofile/"
description: "App::CELL::Test::LogToFile – really activate logging (for use within unit tests)"
---

<p>App::CELL::Test::LogToFile – really activate logging (for use within unit tests)</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Test::LogToFile;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;App::CELL::Test::LogToFile&quot; module provides an easy way to activate log-to-temporary-file for a given unit test. Just 'use' and be happy. It would probably work outside of unit tests, too, if it weren't for the call to &quot;diag&quot;.</p>
