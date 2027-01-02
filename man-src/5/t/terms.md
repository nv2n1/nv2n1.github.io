---
title: "terms(5)"
name: "terms"
section: "5"
letter: "t"
url: "/docs/linux/man/5-terms/"
description: "terms – database of blessed terminals for xtermset."
---

<p>terms – database of blessed terminals for xtermset.</p> <h2>DESCRIPTION</h2>
<p>The terms database is a file whichs tells xtermset which terminals are controllable.</p>
<p><b>terms</b> is usually located in <i>/usr/share/xtermset</i> and it is an ASCII file. A blessed terminal is described in one line.</p>
<p>There are several modifiers which affect the way how xtermset interprets the <b>TERM</b> variable.</p>
<p><b>^&lt;term-name&gt;</b> tells xtermset that <b>$TERM</b> should begin with <i>&lt;term-name&gt;</i></p>
<p><b>&lt;term-name&gt;$</b> tells xtermset that <b>$TERM</b> should begin with <i>&lt;term-name&gt;</i></p>
<p><b>&lt;term-name&gt;</b> tells xtermset that <b>$TERM</b> must contain <i>&lt;term-name&gt;</i></p>
<p>You can combine the <i>^</i> and the <i>$</i> options to create an exact match for <b>$TERM</b></p>
