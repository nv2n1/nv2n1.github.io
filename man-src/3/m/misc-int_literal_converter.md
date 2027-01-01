---
title: "Misc.Int_literal_converter(3)"
name: "misc-int_literal_converter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-int_literal_converter/"
description: "Misc.Int_literal_converter – no description"
---

<p>Misc.Int_literal_converter – no description</p> <h2>Module</h2>
<p>Module Misc.Int_literal_converter</p> <h2>Documentation</h2>
<p>Module <b>Int_literal_converter</b> <br/> : <b>sig end</b></p>

<p><i>val int</i> : <b>string -&gt; int</b></p>
<p>Convert a string to an integer. Unlike <b>int_of_string</b> , this function accepts the string representation of <b>max_int + 1</b> and returns <b>min_int</b> in this case.</p>

<p><i>val int32</i> : <b>string -&gt; int32</b></p>
<p>Likewise, at type <b>int32</b></p>

<p><i>val int64</i> : <b>string -&gt; int64</b></p>
<p>Likewise, at type <b>int64</b></p>

<p><i>val nativeint</i> : <b>string -&gt; nativeint</b></p>
<p>Likewise, at type <b>nativeint</b></p>
