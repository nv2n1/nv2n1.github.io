---
title: "XML::XQL::Date(3)"
name: "xml-xql-date"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xql-date/"
description: "XML::XQL::Date – Adds an XQL::Node type for representing and comparing dates and times"
---

<p>XML::XQL::Date – Adds an XQL::Node type for representing and comparing dates and times</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::XQL;
 use XML::XQL::Date;
 my $query = new XML::XQL::Query (Expr =&gt; "doc//timestamp[. &lt; date('12/31/1999')]");
 my @results = $query-&gt;solve ($doc);</code></pre><h2>DESCRIPTION</h2>
<p>This package uses the Date::Manip package to add an XQL node type (called XML::XQL::Date) that can be used to represent dates and times. The Date::Manip package can parse almost any date or time format imaginable. (I tested it with Date::Manip 5.33 and I know for sure that it doesn't work with 5.20 or lower.)</p>
<p>It also adds the XQL <b>date</b> function which creates an XML::XQL::Date object from a string. See XML::XQL::Tutorial for a description of the <b>date()</b> function.</p>
<p>You can plug in your own Date type, if you don't want to use Date::Manip <br/> for some reason. See XML::XQL and the XML::XQL::Date source file for more details.</p>
