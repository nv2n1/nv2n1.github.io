---
title: "mongoc_bulkwriteopts_set_verboseresults(3)"
name: "mongoc_bulkwriteopts_set_verboseresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_verboseresults/"
description: "mongoc_bulkwriteopts_set_verboseresults – If verboseresults is true, detailed results for each successful operation will be included in the returned results."
---

<pre><code>void
mongoc_bulkwriteopts_set_verboseresults (mongoc_bulkwriteopts_t *self, bool verboseresults);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>verboseresults</b> is true, detailed results for each successful operation will be included in the returned results.</p>
<p>By default, verbose results are not included.</p>
<p>Verbose results can be obtained with the following:</p> <ul> <li>mongoc_bulkwriteresult_insertresults()</li> <li>mongoc_bulkwriteresult_updateresults()</li> <li>mongoc_bulkwriteresult_deleteresults()</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
