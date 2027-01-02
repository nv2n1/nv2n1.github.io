---
title: "UR::BoolExpr::Template::PropertyComparison::Like(3)"
name: "ur-boolexpr-template-propertycomparison-like"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-boolexpr-template-propertycomparison-like/"
description: "UR::BoolExpr::Template::PropertyComparison::Like – perform an SQL-ish like test"
---

<p>UR::BoolExpr::Template::PropertyComparison::Like – perform an SQL-ish like test</p> <h2>DESCRIPTION</h2>
<p>The input test value is assumed to be an SQL 'like' value, where '_' represents a one character wildcard, and '%' means a 0 or more character wildcard. It gets converted to a perl regular expression and used to match against an object's properties.</p>
<p>If the property returns multiple values, this comparison returns true if any of the values match.</p>
