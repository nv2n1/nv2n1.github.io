---
title: "Alzabo::Runtime(3)"
name: "alzabo-runtime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime/"
description: "Alzabo::Runtime – Loads all Alzabo::Runtime::* classes"
---

<p>Alzabo::Runtime – Loads all Alzabo::Runtime::* classes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime qw( schema_name );</code></pre><h2>DESCRIPTION</h2>
<p>Using this module loads Alzabo::Runtime::* modules.</p>
<p>These modules are what an end user of Alzabo uses to instantiate objects representing data in a given schema.</p> <h2>import METHOD</h2>
<p>This method is called when you &quot;use&quot; this class. You can pass an array of strings to the module via the &quot;use&quot; function. These strings are assumed to be the names of schema objects that you want to load. This can be useful if you are running under a mod_perl (or similar) environment and has the potential to save some memory by preloading the objects before a fork, hopefully increasing shared memory.</p>
<p>This method explicitly ignores errors that may occur when trying to load a particular schema. This means that later attempts to retrieve that schema will probably also fail. This is done so that the application that wants a particular schema can explicitly handle the failure later on.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
