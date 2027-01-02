---
title: "UR::DBI::Report(3)"
name: "ur-dbi-report"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-dbi-report/"
description: "UR::DBI::Report – a database report interface"
---

<p>UR::DBI::Report – a database report interface</p> <h2>SYNOPSIS</h2>
<pre><code>  ##- use UR::DBI::Report;  
  UR::DBI::Report-&gt;use_standard_cmdline_options();
  UR::DBI::Report-&gt;generate(sql =&gt; \@ARGV);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a reporting interface which takes SQL queries in a variety of forms and prints their results with formatting options.</p>
