---
title: "UR::BoolExpr::Template::Composite(3)"
name: "ur-boolexpr-template-composite"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-boolexpr-template-composite/"
description: "UR::BoolExpr::Composite – an \"and\" or \"or\" rule"
---

<p>UR::BoolExpr::Composite – an &quot;and&quot; or &quot;or&quot; rule</p> <h2>SYNOPSIS</h2>
<pre><code>@r = $r-&gt;get_underlying_rules(); for (@r) {
print $r-&gt;evaluate($c1); }</code></pre> <h2>SEE ALSO</h2>
<p><b>UR::Object</b>(3), UR::BoolExpr, UR::BoolExpr::Template, UR::BoolExpr::Template::And, UR::BoolExpr::Template::Or, UR::BoolExpr::Template::PropertyComparison</p>
