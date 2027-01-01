---
title: "Template::Tools(3)"
name: "template-tools"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-tools/"
description: "Template::Tools – Command Line Tools for the Template Toolkit"
---

<p>Template::Tools – Command Line Tools for the Template Toolkit</p> <h2>Template Tools</h2>
<p>The Template Toolkit includes the following command line tools for processing templates.</p> <h3>tpage</h3>
<p>The tpage script can be used to process a single template using the Template Toolkit.</p>

<pre>    $ tpage --define msg=&quot;Hello World&quot; greeting.tt2
</pre>
<p>Use the &quot;-h&quot; option to get a summary of options:</p>

<pre>    $ tpage -h
</pre>
<p>See the Template::Tools::tpage documentation for further information and examples of use.</p> <h3>ttree</h3>
<p>The ttree script can be used to process an entire directory of templates.</p>

<pre>    $ ttree --src /path/to/templates --dest /path/to/output
</pre>
<p>Use the &quot;-h&quot; option to get a summary of options:</p>

<pre>    $ ttree -h
</pre>
<p>See the Template::Tools::ttree documentation for further information and examples of use.</p>
