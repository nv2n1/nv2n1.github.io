---
title: "libbash(7)"
name: "libbash"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libbash/"
description: "libbash – A bash shared libraries package."
---

<p><code>libbash</code> – A bash shared libraries package.</p> <h2>DESCRIPTION</h2>
<p><code>libbash</code> is a package that enables bash dynamic-like shared libraries. Actually its a tool for managing bash scripts whose functions you may want to load and use in scripts of your own.</p><p>It contains a ‘<code>dynamic loader</code>’ for the shared libraries ( ldbash(1)), a configuration tool (ldbashconfig(8)), and some libraries.</p>
<p>Using ldbash(1) you are able to load loadable bash libraries, such as <a href="/docs/linux/man/1-getopts/">getopts</a>(1) and hashstash(1). A bash shared library that can be loaded using</p> <p>ldbash(1) must answer 4 requirments:</p>
<ol> <li>It must be installed in <var>$LIBBASH_PREFIX</var>/lib/bash (default is /usr/lib/bash).</li> <li>It must contain a line that begins with ‘<code>#EXPORT=</code>’. That line will contain (after the ‘<code>=</code>’) a list of functions that the library exports. I.e. all the function that will be usable after loading that library will be listed in that line.</li> <li>It must contain a line that begins with ‘<code>#REQUIRE=</code>’. That line will contain (after the ‘<code>=</code>’) a list of bash libraries that are required for our library. I.e. every bash library that is in use in our bash library must be listed there.</li> <li>The library must be listed (For more information, see ldbashconfig(8)).</li>
</ol> <h3>Basic guidelines for writing library of your own:</h3>
<ol> <li>Be aware, that your library will be actually sourced. So, basically, it should contain (i.e define) only functions.</li> <li>Try to declare all variables intended for internal use as local.</li> <li>Global variables and functions that are intended for internal use (i.e are not defined in ‘<code>#EXPORT=</code>’) should begin with: <p><code><b>__&lt;library_name&gt;_</b></code></p> For example, internal function <i>myfoosort</i> of <i>hashstash</i> library should be named as <p><code><b>__hashstash_myfoosort</b></code></p> This helps to avoid conflicts in global name space when using libraries that come from different vendors.</li> <li>See html manual for full version of this guide.</li>
</ol> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨ril@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), ldbashconfig(8), <a href="/docs/linux/man/1-getopts/">getopts</a>(1), hashstash(1) colors(1) <a href="/docs/linux/man/1-messages/">messages</a>(1) urlcoding(1) locks(1)</p>
