---
title: "JSON::Validator::Schema::Draft201909(3)"
name: "json-validator-schema-draft201909"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-schema-draft201909/"
description: "JSON::Validator::Schema::Draft201909 – JSON-Schema Draft 2019-09"
---

<p>JSON::Validator::Schema::Draft201909 – JSON-Schema Draft 2019-09</p> <h2>SYNOPSIS</h2>
<pre><code>See "SYNOPSIS" in JSON::Validator::Schema.</code></pre><h2>DESCRIPTION</h2>
<p>This class represents &lt;https://json-schema.org/specification-links.html#2019-09-formerly-known-as-draft-8&gt;.</p>
<p>Support for parsing the draft is not yet complete. Look at &lt;https://github.com/mojolicious/json-validator/blob/master/t/draft2019-09-acceptance.t&gt; for the most recent overview of what is not yet supported.</p>
<p>Currently less than 1% of the official test suite gets skipped. Here is a list of known limitations:</p>
<ul> <li>Float and integers are equal up to 64-bit representation limits <p>This module is unable to say that the 64-bit number &quot;9007199254740992.0&quot; is the same as &quot;9007199254740992&quot;.</p> </li> <li>unevaluatedItems <p>See &quot;unevaluatedProperties&quot;</p> </li> <li>unevaluatedProperties <p>&quot;unevaluatedItems&quot; and &quot;unevaluatedProperties&quot; needs to track what has been validated or not using annotations. This is not yet supported.</p> </li> <li>$recursiveAnchor <p>Basic support for $recursiveRef is supported, but using it together with $recursiveAnchor is not.</p> </li>
</ul> <h2>ATTRIBUTES</h2> <h3>specification</h3>
<pre>  my $str = $schema-&gt;specification;
</pre>
<p>Defaults to &quot;&lt;https://json-schema.org/draft/2019-09/schema&gt;&quot;.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator::Schema.</p>
