---
title: "mustache(5)"
name: "mustache"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mustache/"
description: "mustache – Logic-less templates."
---

<p><b>mustache</b> - Logic-less templates.</p> <h2>SYNOPSIS</h2>
<p>A typical Mustache template:</p><dl> 
 
<dd> <pre>Hello {{name}}
You have just won {{value}} dollars!
{{#in_ca}}
Well, {{taxed_value}} dollars, after taxes.
{{/in_ca}}</pre> </dd> 
 

</dl><p>Given the following hash:</p><dl> 
 
<dd> <pre>{
  &quot;name&quot;: &quot;Chris&quot;,
  &quot;value&quot;: 10000,
  &quot;taxed_value&quot;: 10000 - (10000 * 0.4),
  &quot;in_ca&quot;: true
}</pre> </dd> 
 

</dl><p>Will produce the following:</p><dl> 
 
<dd> <pre>Hello Chris
You have just won 10000 dollars!
Well, 6000.0 dollars, after taxes.</pre> </dd> 
 

</dl><h2>DESCRIPTION</h2>
<p>Mustache can be used for HTML, config files, source code - anything. It works by expanding tags in a template using values provided in a hash or object.</p>
<p>We call it &quot;logic-less&quot; because there are no if statements, else clauses, or for loops. Instead there are only tags. Some tags are replaced with a value, some nothing, and others a series of values. This document explains the different types of Mustache tags.</p>
<p>The Mustache language has a formal specification <i>https://github.com/mustache/spec</i>. The current manpage reflects version 1.3.0 of the specification, including the official-but-optional extensions for lambdas and inheritance.</p> <h2>TAG TYPES</h2>
<p>Tags are indicated by the double mustaches. <b>{{person}}</b> is a tag, as is <b>{{#person}}</b>. In both examples, we'd refer to <b>person</b> as the key or tag key. Let's talk about the different types of tags.</p> <h3>Variables</h3>
<p>The most basic tag type is the variable. A <b>{{name}}</b> tag in a basic template will try to find the <b>name</b> key in the current context. If there is no <b>name</b> key, the parent contexts will be checked recursively. If the top context is reached and the <b>name</b> key is still not found, nothing will be rendered.</p>
<p>All variables are HTML escaped by default. If you want to return raw contents without escaping, use the triple mustache: <b>{{{name}}}</b>.</p>
<p>You can also use <b>&amp;</b> to return its raw contents: <b>{{&amp; name}}</b>. This may be useful when changing delimiters (see &quot;Set Delimiter&quot; below).</p>
<p>By default a variable &quot;miss&quot; returns an empty string. This can usually be configured in your Mustache library. The Ruby version of Mustache supports raising an exception in this situation, for instance.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>* {{name}}
* {{age}}
* {{company}}
* {{{company}}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;name&quot;: &quot;Chris&quot;,
  &quot;company&quot;: &quot;&lt;b&gt;GitHub&lt;/b&gt;&quot;
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>* Chris
*
* &amp;lt;b&amp;gt;GitHub&amp;lt;/b&amp;gt;
* &lt;b&gt;GitHub&lt;/b&gt;</pre> </dd> 
 

</dl>
<p><b>Dotted Names</b></p>
<p>If the <b>name</b> contains dots, it is split on the dots to obtain multiple keys. The first key is looked up in the context as described above. If it is found, the next key is looked up within the previous result. This is repeated until a key is not found or until the last key is found. The final result is interpolated as above.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>* {{client.name}}
* {{age}}
* {{client.company.name}}
* {{{company.name}}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;client&quot;: {
    &quot;name&quot;: &quot;Chris &amp; Friends&quot;,
    &quot;age&quot;: 50
  },
  &quot;company&quot;: {
    &quot;name&quot;: &quot;&lt;b&gt;GitHub&lt;/b&gt;&quot;
  }
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>* Chris &amp;amp; Friends
*
*
* &lt;b&gt;GitHub&lt;/b&gt;</pre> </dd> 
 

</dl>
<p><b>Implicit Iterator</b></p>
<p>As a special case, if the <b>name</b> consists of only a dot and nothing else, the value that is the current context is interpolated as a whole. This is especially useful if the parent context is a list; see <b>Sections</b> below.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>* {{.}}</pre> </dd> 
 

</dl>
<p>Current context:</p>
<dl> 
 
<dd> <pre>&quot;Hello!&quot;</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>* Hello!</pre> </dd> 
 

</dl>
<p><b>Lambdas</b></p>
<p>If any value found during the lookup is a callable object, such as a function or lambda, this object will be invoked with zero arguments. The value that is returned is then used instead of the callable object itself.</p>
<p>An <b>optional</b> part of the specification states that if the final key in the <b>name</b> is a lambda that returns a string, then that string should be rendered as a Mustache template before interpolation. It will be rendered using the default delimiters (see <b>Set Delimiter</b> below) against the current context.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>* {{time.hour}}
* {{today}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;year&quot;: 1970,
  &quot;month&quot;: 1,
  &quot;day&quot;: 1,
  &quot;time&quot;: function() {
    return {
      &quot;hour&quot;: 0,
      &quot;minute&quot;: 0,
      &quot;second&quot;: 0
    }
  },
  &quot;today&quot;: function() {
    return &quot;{{year}}-{{month}}-{{day}}&quot;
  }
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>* 0
* 1970-1-1</pre> </dd> 
 

</dl> <h3>Sections</h3>
<p>Sections render blocks of text zero or more times, depending on the value of the key in the current context.</p>
<p>Lookup of dotted names works in the same way as with variables, except for slightly different treatment of lambdas. More on this below.</p>
<p>A section begins with a pound and ends with a slash. That is, <b>{{#person}}</b> begins a &quot;person&quot; section while <b>{{/person}}</b> ends it.</p>
<p>The behavior of the section is determined by the final value of the key lookup.</p>
<p><b>False Values or Empty Lists</b></p>
<p>If the <b>person</b> key exists and has a value of false or an empty list, the HTML between the pound and slash will not be displayed.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>Shown.
{{#person}}
  Never shown!
{{/person}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;person&quot;: false
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>Shown.</pre> </dd> 
 

</dl>
<p><b>Non-Empty Lists</b></p>
<p>If the <b>person</b> key exists and has a non-false value, the HTML between the pound and slash will be rendered and displayed one or more times.</p>
<p>When the value is a non-empty list, the text in the block will be displayed once for each item in the list. The context of the block will be set to the current item for each iteration. In this way we can loop over collections.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{#repo}}
  &lt;b&gt;{{name}}&lt;/b&gt;
{{/repo}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;repo&quot;: [
    { &quot;name&quot;: &quot;resque&quot; },
    { &quot;name&quot;: &quot;hub&quot; },
    { &quot;name&quot;: &quot;rip&quot; }
  ]
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>  &lt;b&gt;resque&lt;/b&gt;
  &lt;b&gt;hub&lt;/b&gt;
  &lt;b&gt;rip&lt;/b&gt;</pre> </dd> 
 

</dl>
<p>The same effect as above can be obtained without nested objects, by using the implicit iterator (see <b>Variables</b> above).</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{#repo}}
  &lt;b&gt;{{.}}&lt;/b&gt;
{{/repo}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;repo&quot;: [&quot;resque&quot;, &quot;hub&quot;, &quot;rip&quot;]
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>  &lt;b&gt;resque&lt;/b&gt;
  &lt;b&gt;hub&lt;/b&gt;
  &lt;b&gt;rip&lt;/b&gt;</pre> </dd> 
 

</dl>
<p><b>Lambdas</b></p>
<p>When any value found during the lookup is a callable object, such as a function or lambda, the object will be invoked and passed the block of text. The text passed is the literal block, unrendered. <b>{{tags}}</b> will not have been expanded.</p>
<p>An <b>optional</b> part of the specification states that if the final key in the <b>name</b> is a lambda that returns a string, then that string replaces the content of the section. It will be rendered using the same delimiters (see <b>Set Delimiter</b> below) as the original section content. In this way you can implement filters or caching.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{#wrapped}}{{name}} is awesome.{{/wrapped}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;name&quot;: &quot;Willy&quot;,
  &quot;wrapped&quot;: function(text) {
    return &quot;&lt;b&gt;&quot; + text + &quot;&lt;/b&gt;&quot;
  }
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>&lt;b&gt;Willy is awesome.&lt;/b&gt;</pre> </dd> 
 

</dl>
<p><b>Non-False Values</b></p>
<p>When the value is non-false but not a list, it will be used as the context for a single rendering of the block.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{#person?}}
  Hi {{name}}!
{{/person?}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;person?&quot;: { &quot;name&quot;: &quot;Jon&quot; }
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>  Hi Jon!</pre> </dd> 
 

</dl> <h3>Inverted Sections</h3>
<p>An inverted section begins with a caret (hat) and ends with a slash. That is <b>{{^person}}</b> begins a &quot;person&quot; inverted section while <b>{{/person}}</b> ends it.</p>
<p>While sections can be used to render text zero or more times based on the value of the key, inverted sections may render text once based on the inverse value of the key. That is, they will be rendered if the key doesn't exist, is false, or is an empty list.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{#repo}}
  &lt;b&gt;{{name}}&lt;/b&gt;
{{/repo}}
{{^repo}}
  No repos :(
{{/repo}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;repo&quot;: []
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>  No repos :(</pre> </dd> 
 

</dl> <h3>Comments</h3>
<p>Comments begin with a bang and are ignored. The following template:</p>
<dl> 
 
<dd> <pre>&lt;h1&gt;Today{{! ignore me }}.&lt;/h1&gt;</pre> </dd> 
 

</dl>
<p>Will render as follows:</p>
<dl> 
 
<dd> <pre>&lt;h1&gt;Today.&lt;/h1&gt;</pre> </dd> 
 

</dl>
<p>Comments may contain newlines.</p> <h3>Partials</h3>
<p>Partials begin with a greater than sign, like <b>{{&gt; box}}</b>.</p>
<p>Partials are rendered at runtime (as opposed to compile time), so recursive partials are possible. Just avoid infinite loops.</p>
<p>They also inherit the calling context. Whereas in ERB you may have this:</p>
<dl> 
 
<dd> <pre>&lt;%= partial :next_more, :start =&gt; start, :size =&gt; size %&gt;</pre> </dd> 
 

</dl>
<p>Mustache requires only this:</p>
<dl> 
 
<dd> <pre>{{&gt; next_more}}</pre> </dd> 
 

</dl>
<p>Why? Because the <b>next_more.mustache</b> file will inherit the <b>size</b> and <b>start</b> methods from the calling context.</p>
<p>In this way you may want to think of partials as includes, or template expansion, even though it's not literally true.</p>
<p>For example, this template and partial:</p>
<dl> 
 
<dd> <pre>base.mustache:
&lt;h2&gt;Names&lt;/h2&gt;
{{#names}}
  {{&gt; user}}
{{/names}}
user.mustache:
&lt;strong&gt;{{name}}&lt;/strong&gt;</pre> </dd> 
 

</dl>
<p>Can be thought of as a single, expanded template:</p>
<dl> 
 
<dd> <pre>&lt;h2&gt;Names&lt;/h2&gt;
{{#names}}
  &lt;strong&gt;{{name}}&lt;/strong&gt;
{{/names}}</pre> </dd> 
 

</dl>
<p><b>Dynamic Names</b></p>
<p>Partials can be loaded dynamically at runtime using Dynamic Names; an <b>optional</b> part of the Mustache specification which allows to dynamically determine a tag's content at runtime.</p>
<p>Dynamic Names consists of an asterisk, followed by a dotted name which follows the same notation and the same resolution as in an variable tag. That is <b>{{&gt;*dynamic}}</b>. It can be thought as the following <b>hypothetical</b> tag (which is <b>not allowed</b>!): <b>{{&gt;{{dynamic}}}}</b>.</p>
<p>Templates:</p>
<dl> 
 
<dd> <pre>main.mustache:
Hello {{&gt;*dynamic}}
world.template:
everyone!</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;dynamic&quot;: &quot;world&quot;
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>Hello everyone!</pre> </dd> 
 

</dl> <h3>Blocks</h3>
<p>A block begins with a dollar and ends with a slash. That is, <b>{{$title}}</b> begins a &quot;title&quot; block and <b>{{/title}}</b> ends it.</p>
<p>Blocks mark parts of the template that may be overridden. This can be done with a block of the same name within a parent section in the calling template (see <b>Parents</b> below). If not overridden, the contents of a block render just as if the <b>{{$title}}</b> and <b>{{/title}}</b> tags weren't there.</p>
<p>Blocks could be thought of as template parameters or as inline partials that may be passed to another template. They are part of the optional inheritance extension.</p>
<p>Template <b>article.mustache</b>:</p>
<dl> 
 
<dd> <pre>&lt;h1&gt;{{$title}}The News of Today{{/title}}&lt;/h1&gt;
{{$body}}
&lt;p&gt;Nothing special happened.&lt;/p&gt;
{{/body}}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>&lt;h1&gt;The News of Today&lt;/h1&gt;
&lt;p&gt;Nothing special happened.&lt;/p&gt;</pre> </dd> 
 

</dl> <h3>Parents</h3>
<p>A parent begins with a less than sign and ends with a slash. That is, <b>{{&lt;article}}</b> begins an &quot;article&quot; parent and <b>{{/article}}</b> ends it.</p>
<p>Like an <b>{{&gt;article}}</b> partial, a parent lets you expand another template inside the current one. Unlike a partial, a parent also lets you override blocks of the other template.</p>
<p>Blocks within a parent can again be overridden by another including template. Other content within a parent is ignored, like comments.</p>
<p>Template:</p>
<dl> 
 
<dd> <pre>{{&lt;article}}
  Never shown
  {{$body}}
    {{#headlines}}
    &lt;p&gt;{{.}}&lt;/p&gt;
    {{/headlines}}
  {{/body}}
{{/article}}
{{&lt;article}}
  {{$title}}Yesterday{{/title}}
{{/article}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;headlines&quot;: [
    &quot;A pug's handler grew mustaches.&quot;,
    &quot;What an exciting day!&quot;
  ]
}</pre> </dd> 
 

</dl>
<p>Output, assuming the <b>article.mustache</b> from before:</p>
<dl> 
 
<dd> <pre>&lt;h1&gt;The News of Today&lt;/h1&gt;
&lt;p&gt;A pug's handler grew mustaches.&lt;/p&gt;
&lt;p&gt;What an exciting day!&lt;/p&gt;
&lt;h1&gt;Yesterday&lt;/h1&gt;
&lt;p&gt;Nothing special happened.&lt;/p&gt;</pre> </dd> 
 

</dl>
<p><b>Dynamic Names</b></p>
<p>Some mustache implementations may allow the use of Dynamic Names in parent tags, similar to dynamic names in partials. Here's an example of how Dynamic Names in parent tags work.</p>
<p>Templates:</p>
<dl> 
 
<dd> <pre>{{!normal.mustache}}
{{$text}}Here goes nothing.{{/text}}
{{!bold.mustache}}
&lt;b&gt;{{$text}}Here also goes nothing but it's bold.{{/text}}&lt;/b&gt;
{{!dynamic.mustache}}
{{&lt;*dynamic}}
  {{$text}}Hello World!{{/text}}
{{/*dynamic}}</pre> </dd> 
 

</dl>
<p>Hash:</p>
<dl> 
 
<dd> <pre>{
  &quot;dynamic&quot;: &quot;bold&quot;
}</pre> </dd> 
 

</dl>
<p>Output:</p>
<dl> 
 
<dd> <pre>&lt;b&gt;Hello World!&lt;/b&gt;</pre> </dd> 
 

</dl> <h3>Set Delimiter</h3>
<p>Set Delimiter tags start with an equal sign and change the tag delimiters from <b>&#123;&#123;</b> and <b>}}</b> to custom strings.</p>
<p>Consider the following contrived example:</p>
<dl> 
 
<dd> <pre>* {{default_tags}}
{{=&lt;% %&gt;=}}
* &lt;% erb_style_tags %&gt;
&lt;%={{ }}=%&gt;
* {{ default_tags_again }}</pre> </dd> 
 

</dl>
<p>Here we have a list with three items. The first item uses the default tag style, the second uses erb style as defined by the Set Delimiter tag, and the third returns to the default style after yet another Set Delimiter declaration.</p>
<p>According to ctemplates <i>http://goog-ctemplate.sourceforge.net/doc/howto.html</i>, this &quot;is useful for languages like TeX, where double-braces may occur in the text and are awkward to use for markup.&quot;</p>
<p>Custom delimiters may not contain whitespace or the equals sign.</p> <h2>COPYRIGHT</h2>
<p>Mustache is Copyright (C) 2009 Chris Wanstrath</p>
<p>Original CTemplate by Google</p> <h2>SEE ALSO</h2>
<p>mustache(1), <i>http://mustache.github.io/</i></p>
