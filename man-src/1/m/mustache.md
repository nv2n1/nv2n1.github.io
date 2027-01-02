---
title: "mustache(1)"
name: "mustache"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mustache/"
description: "mustache – Mustache processor"
---

<p><b>mustache</b> - Mustache processor</p> <h2>SYNOPSIS</h2>
<pre><code>mustache &lt;YAML&gt; &lt;FILE&gt;
mustache --compile &lt;FILE&gt;
mustache --tokens &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Mustache is a logic-less templating system for HTML, config files, anything.</p>
<p>The <b>mustache</b> command processes a Mustache template preceded by YAML frontmatter from standard input and prints one or more documents to standard output.</p>
<p>YAML frontmatter begins with <b>---</b> on a single line, followed by YAML, ending with another <b>---</b> on a single line, e.g.</p>
<dl> 
 
<dd> <pre>---
names: [ {name: chris}, {name: mark}, {name: scott} ]
---</pre> </dd> 
 

</dl>
<p>If you are unfamiliar with YAML, it is a superset of JSON. Valid JSON should work fine.</p>
<p>After the frontmatter should come any valid Mustache template. See mustache(5) for an overview of Mustache templates.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>{{#names}}
  Hi {{name}}!
{{/names}}</pre> </dd> 
 

</dl>
<p>Now let´s combine them.</p>
<dl> 
 
<dd> <pre>$ cat data.yml
---
names: [ {name: chris}, {name: mark}, {name: scott} ]
---
$ cat template.mustache
{{#names}}
  Hi {{name}}!
{{/names}}
$ mustache data.yml template.mustache
Hi chris!
Hi mark!
Hi scott!</pre> </dd> 
 

</dl>
<p>If you provide multiple YAML documents (as delimited by <b>---</b>), your template will be rendered multiple times. Like a mail merge.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>$ cat data.yml
---
name: chris
---
name: mark
---
name: scott
---
$ cat template.mustache
Hi {{name}}!
$ mustache data.yml template.mustache
Hi chris!
Hi mark!
Hi scott!</pre> </dd> 
 

</dl> <h2>OPTIONS</h2>
<p>By default <b>mustache</b> will try to render a Mustache template using the YAML frontmatter you provide. It can do a few other things, however.</p>
<dl> 
<dt><b>-c</b>, <b>--compile</b></dt> 
<dd>Print the compiled Ruby version of a given template. This is the code that is actually used when rendering a template into a string. Useful for debugging but only if you are familiar with Mustache´s internals.</dd> 
<dt><b>-t</b>, <b>--tokens</b></dt> 
<dd>Print the tokenized form of a given Mustache template. This can be used to understand how Mustache parses a template. The tokens are handed to a generator which compiles them into a Ruby string. Syntax errors and confused tags, therefore, can probably be identified by examining the tokens produced.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you have RubyGems installed:</p>
<dl> 
 
<dd> <pre>gem install mustache</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<pre>$ mustache data.yml template.mustache
$ cat data.yml | mustache - template.mustache
$ mustache -c template.mustache
$ cat &lt;&lt;data | ruby mustache - template.mustache
---
name: Bob
age: 30
---
data</pre> <h2>COPYRIGHT</h2>
<p>Mustache is Copyright (C) 2009 Chris Wanstrath</p>
<p>Original CTemplate by Google</p> <h2>SEE ALSO</h2>
<p>mustache(5), <a href="/docs/linux/man/1-gem/">gem</a>(1), <i>http://mustache.github.io/</i></p>
