---
title: "libbson_legacy_extended_json(3)"
name: "libbson_legacy_extended_json"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libbson_legacy_extended_json/"
description: "libbson can produce a non-portable Legacy Extended JSON format."
---

<p>libbson can produce a non-portable Legacy Extended JSON format.</p>
<p><b>Warning:</b></p> <p>Use of the Legacy Extended JSON format is discouraged. Prefer Canonical Extended JSON or Relaxed Extended JSON for portability.</p><p>MongoDB Extended JSON (v2) &lt;https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/&gt; describes the preferred Relaxed Extended JSON format and Canonical Extended Formats</p>
<p>libbson's Legacy Extended JSON format matches Relaxed Extended JSON with the following exceptions. Notation is borrowed from MongoDB Extended JSON (v2) &lt;https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/&gt;:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td>Legacy Extended JSON</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Binary</td> <td>0.0 3.5 { &quot;$binary&quot;: &quot;&lt;payload&gt;&quot;, &quot;$type&quot;: &quot;&lt;t&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Date</td> <td>0.0 3.5 { &quot;$date&quot; : &quot;&lt;millis&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Regular Expression</td> <td>0.0 3.5 { &quot;$regex&quot; : &quot;&lt;regexPattern&gt;&quot;, &quot;$options&quot; : &quot;&lt;options&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DBPointer (deprecated)</td> <td>0.0 3.5 { &quot;$ref&quot; : &quot;&lt;collection namespace&gt;&quot;, &quot;$id&quot; : &quot;&lt;ObjectId bytes&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Symbol (deprecated)</td> <td>0.0 3.5 &quot;&lt;string&gt;&quot; 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Double infinity</td> <td><b>infinity</b> or <b>inf</b> without quotes. Implementation defined. Produces invalid JSON.</td> </tr> <tr> <td style="border-right-style: solid;">Double NaN</td> <td><b>nan</b> or <b>nan(n-char-sequence)</b>. Implementation defined. Produces invalid JSON.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
