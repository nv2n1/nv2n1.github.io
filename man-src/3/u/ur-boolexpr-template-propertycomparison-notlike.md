---
title: "UR::BoolExpr::Template::PropertyComparison::NotLike(3)"
name: "ur-boolexpr-template-propertycomparison-notlike"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-boolexpr-template-propertycomparison-notlike/"
description: "UR::BoolExpr::Template::PropertyComparison::NotLike – perform a negated SQL-ish like test"
---

<p>UR::BoolExpr::Template::PropertyComparison::NotLike – perform a negated SQL-ish like test</p> <h2>DESCRIPTION</h2>
<p>The input test value is assumed to be an SQL 'like' value, where '_' represents a one character wildcard, and '%' means a 0 or more character wildcard. It gets converted to a perl regular expression and used in a negated match against an object's properties</p>
<p>If the property returns multiple values, this comparison returns false if any of the values matches the pattern</p>
