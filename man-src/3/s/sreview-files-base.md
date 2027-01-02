---
title: "SReview::Files::Base(3)"
name: "sreview-files-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-base/"
description: "SReview::Files::Base – Base class for all SReview::Files classes"
---

<p>SReview::Files::Base – Base class for all SReview::Files classes</p> <h2>DESCRIPTION</h2>
<p>The SReview::Files::Base class is the base class for all &quot;SReview::Files&quot; classes. It should not be used directly, but it contains contains a few properties that are required for all &quot;SReview::Files&quot; classes.</p> <h2>PROPERTIES</h2> <h3>&quot;is_collection&quot;</h3>
<p>The &quot;is_collection&quot; property is a boolean indicating whether the object is a collection or not.</p> <h3>&quot;url&quot;</h3>
<p>The &quot;url&quot; property is the URL of the object. It is lazy and will be computed on demand.</p> <h3>&quot;download_verbose&quot;</h3>
<p>The &quot;download_verbose&quot; property is a boolean indicating whether verbose output should be printed when downloading files. Defaults to false.</p> <h2>AUTHOR</h2>
<p>Wouter Verhelst &lt;w@uter.be&gt;</p>
