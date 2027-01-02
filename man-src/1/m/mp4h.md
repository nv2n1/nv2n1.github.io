---
title: "mp4h(1)"
name: "mp4h"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp4h/"
description: "mp4h – Macro Processor for HTML Documents"
---

<p>mp4h – Macro Processor for HTML Documents</p> <h2>VERSION</h2>
<p>This documentation describes mp4h version 1.3.1.</p> <h2>INTRODUCTION</h2>
<p>The <b>mp4h</b> software is a macro-processor specifically designed to deal with HTML documents. It allows powerful programming constructs, with a syntax familiar to HTML authors.</p>
<p>This software is based on <b>Meta-HTML</b> &quot;&lt;URL:http://www.metahtml.org/&gt;&quot;, written by Brian J. Fox, Even if both syntaxes look similar, source code is completely different. Indeed, a subset of <b>Meta-HTML</b> was used as a part of a more complex program, <b>WML</b> (Website Meta Language &quot;&lt;URL:http://www.thewml.org/&gt;&quot;) written by Ralf S. Engelschall and which I maintain since January 1999. For licensing reasons, it was hard to hack <b>Meta-HTML</b> and so I decided to write my own macro-processor.</p>
<p>Instead of rewriting it from scratch, I preferred using another macro-processor engine. I chose GNU <b>m4</b> &quot;&lt;URL:http://www.gnu.org/software/m4/&gt;&quot;, written by Rene Seindal, because of its numerous advantages : this software is stable, robust and very well documented. This version of <b>mp4h</b> is derived from GNU <b>m4</b> version 1.4n, which is a development version.</p>
<p>The <b>mp4h</b> software is not an HTML editor; its unique goal is to provide an easy way to define its own macros inside HTML documents. There is no plan to add functionalities to automagically produce valid HTML documents, if you want to clean up your code or validate it, simply use a post-processor like tidy &quot;&lt;URL:http://www.w3.org/People/Raggett/tidy/&gt;&quot;.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>Optional arguments are enclosed within square brackets. All option synonyms have a similar syntax, so when a long option accepts an argument, short option do too.</p>
<p>Syntax call is</p>

<pre>   mp4h [options] [filename [filename] ...]
</pre>
<p>Options are described below. If no filename is specified, or if its name is &quot;-&quot;, then characters are read on standard input.</p> <h3>Operation modes</h3>
<dl> 
<dt><b>--help</b> display an help message and exit</dt> 
 
<dt><b>--version</b> output <b>mp4h</b> version information and exit</dt> 
 
<dt><b>-E --fatal-warnings</b> stop execution after first warning</dt> 
 
<dt><b>-Q --quiet --silent</b> suppress some warnings for builtins</dt> 
 
<dt><b>-S --safety-level=</b><b>&quot;NUMBER&quot;</b> disable risky functions; 0 means no filtering, 1 disable &quot;execute&quot; and 2 disable this one too plus all filesystem related functions: &quot;file-exists&quot;, &quot;real-path&quot;, &quot;get-file-properties&quot;, &quot;directory-contents&quot; and &quot;include&quot;.</dt> 

</dl> <h3>Preprocessor features</h3>
<dl> 
<dt><b>-I --include=</b><b>&quot;DIRECTORY&quot;</b> search this directory for includes and packages</dt> 
 
<dt><b>-D --define=</b><b>&quot;NAME&quot;[=VALUE]&quot;&quot;</b> set variable NAME to VALUE, or empty</dt> 
 
<dt><b>-U --undefine=</b><b>&quot;COMMAND&quot;</b> delete builtin COMMAND</dt> 
 
<dt><b>-s --synclines</b> generate `#line NO &quot;FILE&quot;' lines</dt> 

</dl> <h3>Parser features</h3>
<dl> 
<dt><b>-c --caseless=</b><b>&quot;NUMBER&quot;</b> set case sensitiveness according to the bits of &quot;NUMBER&quot;. A null bit means symbol is case sensitive, and bits are defined as followed: 0 for tags, 1 for variables and 2 for entities. Default value is 3, i.e. only entities are case sensitive.</dt> 
 
<dt><b>-e --encoding=</b><b>&quot;NAME&quot;</b> specify document encoding. Valid options are `8bit' (default) or `utf8'.</dt> 
 
<dt><b>-X --expansion=</b><b>&quot;NUMBER&quot;</b> set parser behaviour according to the bits of &quot;NUMBER&quot;</dt> 

</dl>
<p>NUMBER is a combination of</p>
<dl> 
<dt><b>1</b> do not parse unknown tags</dt> 
 
<dt><b>2</b> unknown tags are assumed being simple</dt> 
 
<dt><b>4</b> trailing star in tag name do not make this tag simple</dt> 
 
<dt><b>8</b> an unmatched end tag closes all previous unmatched begin tags</dt> 
 
<dt><b>16</b> interpret backslashes as printf</dt> 
 
<dt><b>32</b> remove trailing slash in tag attributes</dt> 
 
<dt><b>64</b> do not remove trailing star in tag name</dt> 
 
<dt><b>128</b> do not remove leading star in tag name</dt> 
 
<dt><b>256</b> do not add a space before trailing slash in tag attributes</dt> 
 
<dt><b>1024</b> suppress warnings about bad nested tags</dt> 
 
<dt><b>2048</b> suppress warnings about missing trailing slash</dt> 

</dl>
<p>In version 1.3.1, default value is 3114=2+8+32+1024+2048.</p> <h3>Limits control</h3>
<dl> 
<dt><b>-H --hashsize=</b><b>&quot;PRIME&quot;</b> set symbol lookup hash table size (default 509)</dt> 
 
<dt><b>-L -nesting-limit=</b><b>&quot;NUMBER&quot;</b> change artificial nesting limit (default 250)</dt> 

</dl> <h3>Debugging</h3>
<dl> 
<dt><b>-d --debug=</b><b>&quot;FLAGS&quot;</b> set debug level (no FLAGS implies `aeq')</dt> 
 
<dt><b>-t --trace=</b><b>&quot;NAME&quot;</b> trace NAME when it will be defined</dt> 
 
<dt><b>-l --arglength=</b><b>&quot;NUMBER&quot;</b> restrict macro tracing size</dt> 
 
<dt><b>-o --error-output=</b><b>&quot;FILE&quot;</b> redirect debug and trace output</dt> 

</dl>
<p>Flags are any of:</p>
<dl> 
<dt><b>t</b> trace for all macro calls, not only debugging-on'ed</dt> 
 
<dt><b>a</b> show actual arguments</dt> 
 
<dt><b>e</b> show expansion</dt> 
 
<dt><b>c</b> show before collect, after collect and after call</dt> 
 
<dt><b>x</b> add a unique macro call id, useful with c flag</dt> 
 
<dt><b>f</b> say current input file name</dt> 
 
<dt><b>l</b> say current input line number</dt> 
 
<dt><b>p</b> show results of path searches</dt> 
 
<dt><b>m</b> show results of module operations</dt> 
 
<dt><b>i</b> show changes in input files</dt> 
 
<dt><b>V</b> shorthand for all of the above flags</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>The <b>mp4h</b> software is a macro-processor, which means that keywords are replaced by other text. This chapter describes all primitives. As <b>mp4h</b> has been specially designed for HTML documents, its syntax is very similar to HTML, with tags and attributes. One important feature has no equivalent in HTML: comments until end of line. All text following three colons is discarded until end of line, like</p>

<pre>   ;;;  This is a comment
</pre> <h3>Function Macros</h3>
<p><b>Note:</b> All examples in this documentation are processed through <b>mp4h</b> with expansion flags set to zero (see a description of possible expansion flags at the end of document), it is why simple tags contain a trailing slash. But <b>mp4h</b> can output plain HTML files with other expansion flags.</p>
<p>The definition of new tags is the most common task provided by <b>mp4h</b>. As with HTML, macro names are case insensitive, unless &quot;-c&quot; option is used to change this default behaviour. In this documentation, only lowercase letters are used. There are two kinds of tags: simple and complex. A simple tag has the following form:</p>

<pre>   &lt;name [attributes] /&gt;
</pre>
<p>whereas a complex tag looks like:</p>

<pre>   &lt;name [attributes]&gt;
   body
   &lt;/name&gt;
</pre>
<p>Since version 0.9.1, <b>mp4h</b> knows XHTML syntax too, so your input file may conform to HTML or XHTML syntax. In this manual, we adopt the latter, which is why simple tags have a trailing slash in attributes. If you want to produce HTML files with this input file, you may either choose an adequate &quot;--expansion&quot; flag or use a post-processor like tidy &quot;&lt;URL:http://www.w3.org/People/Raggett/tidy/&gt;&quot;.</p>
<p>When a simple tag is defined by <b>mp4h</b>, it can be parsed even if the trailing slash is omitted, because <b>mp4h</b> knows that this tag is simple. But it is a good practice to always append a trailing slash to simple tags.</p>
<p>In macro descriptions below, a slash indicates a simple tag, and a V letter that attributes are read verbatim (without expansion) (see the chapter on macro expansion for further details).</p>
<dl> 
<dt>•</dt> 
<dd>define-tag <p>&quot;<i>name</i>&quot; &quot;[attributes=verbatim]&quot; &quot;[endtag=required]&quot; &quot;[whitespace=delete]&quot;</p> </dd>
</dl>
<p>This function lets you define your own tags. First argument is the command name. Replacement text is the function body.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;bar&lt;/define-tag&gt;
   &lt;foo/&gt;
</pre>
<p>Output:</p>

<pre>   bar
</pre>
<p>Even if spaces have usually few incidence on HTML syntax, it is important to note that</p>

<pre>   &lt;define-tag foo&gt;bar&lt;/define-tag&gt;
</pre>
<p>and</p>

<pre>   &lt;define-tag foo&gt;
   bar
   &lt;/define-tag&gt;
</pre>
<p>are not equivalent, the latter form contains two newlines that were not present in the former.</p>
<dl> 
<dt>&quot;whitespace=delete&quot;</dt> 
<dd>Some spaces are suppressed in replacement text, in particular any leading or trailing spaces, and newlines not enclosed within angle brackets.</dd> 
<dt>&quot;endtag=required&quot;</dt> 
<dd>Define a complex tag <p>Source:</p>  <pre>   &lt;define-tag foo&gt;bar&lt;/define-tag&gt;
   &lt;foo/&gt;
    </pre> <p>Output:</p>  <pre>   bar
    </pre> <p>Source:</p>  <pre>   &lt;define-tag bar endtag=required&gt;;;;
   body is: %body&lt;/define-tag&gt;
   &lt;bar&gt;Here it is&lt;/bar&gt;
    </pre> <p>Output:</p>  <pre>   body is: Here it is
    </pre> </dd> 
<dt>&quot;attributes=verbatim&quot;</dt> 
<dd>By default attributes are expanded before text is replaced. If this attribute is used, attributes are inserted into replacement text without expansion. <p>Source:</p>  <pre>   &lt;define-tag foo&gt;quux&lt;/define-tag&gt;
   &lt;define-tag bar attributes=verbatim endtag=required&gt;
   Body: %Ubody
   Attributes: %Uattributes
   &lt;/define-tag&gt;
   &lt;bar txt=&quot;&lt;foo/&gt;&quot;&gt;Here we go&lt;/bar&gt;
    </pre> <p>Output:</p>  <pre>   Body: Here we go
   Attributes: txt=&lt;foo/&gt;
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>provide-tag <p>&quot;<i>name</i>&quot; &quot;[attributes=verbatim]&quot; &quot;[endtag=required]&quot; &quot;[whitespace=delete]&quot;</p> </dd>
</dl>
<p>This command is similar to the previous one, except that no operation is performed if this command was already defined.</p>
<dl> 
<dt>•</dt> 
<dd>let &quot;S&quot; <p>&quot;<i>new</i>=<i>old</i>&quot;</p> </dd>
</dl>
<p>Copy a function. This command is useful to save a macro definition before redefining it.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;one&lt;/define-tag&gt;
   &lt;let bar=foo /&gt;
   &lt;define-tag foo&gt;two&lt;/define-tag&gt;
   &lt;foo/&gt;&lt;bar/&gt;
</pre>
<p>Output:</p>

<pre>   twoone
</pre>
<dl> 
<dt>•</dt> 
<dd>undef &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Delete a command definition.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;one&lt;/define-tag&gt;
   &lt;undef foo /&gt;
   &lt;foo/&gt;
</pre>
<p>Output:</p>

<pre>   &lt;foo /&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>set-hook <p>&quot;<i>name</i>&quot; &quot;[position=before|after]&quot; &quot;[action=insert|append|replace]&quot;</p> </dd>
</dl>
<p>Add text to a predefined macro. This mechanism allows modifications of existing macros without having to worry about its type, whether it is complex or not.</p>
<p>Source:</p>

<pre>   &lt;let foo=add /&gt;
   &lt;set-hook foo position=before&gt;
   Before&lt;/set-hook&gt;
   &lt;set-hook foo position=after&gt;
   After&lt;/set-hook&gt;
   &lt;foo 1 2 3 4 /&gt;
</pre>
<p>Output:</p>

<pre>   Before10
   After
</pre>
<dl> 
<dt>•</dt> 
<dd>get-hook &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[position=before|after]&quot;</p> </dd>
</dl>
<p>Print current hooks of a macro.</p>
<p>Source:</p>

<pre>   Text inserted with position=before:&lt;get-hook foo position=before /&gt;!
   Text inserted with position=after:&lt;get-hook foo position=after /&gt;!
</pre>
<p>Output:</p>

<pre>   Text inserted with position=before:
   Before!
   Text inserted with position=after:
   After!
</pre>
<dl> 
<dt>•</dt> 
<dd>attributes-quote &quot;S&quot; <p>&quot;%attributes&quot;</p> </dd>
</dl>
<p>Like %attributes, except that &quot;attr=value&quot; pairs are printed with double quotes surrounding attribute values, and a leading space is added if some text is printed.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;;;;
   %attributes
   &lt;img&lt;attributes-quote %attributes /&gt;/&gt;
   &lt;/define-tag&gt;
   &lt;foo id=&quot;logo&quot; src=&quot;logo.gif&quot; name=&quot;Logo&quot; alt=&quot;Our logo&quot; /&gt;
   &lt;foo/&gt;
</pre>
<p>Output:</p>

<pre>   id=logo src=logo.gif name=Logo alt=Our logo
   &lt;img id=&quot;logo&quot; src=&quot;logo.gif&quot; name=&quot;Logo&quot; alt=&quot;Our logo&quot;/&gt;
   
   &lt;img/&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>attributes-extract &quot;S&quot; <p>&quot;<i>name1</i>&quot; &quot;[,<i>name2</i>[,<i>name3</i>...]]&quot; &quot;%attributes&quot;</p> </dd>
</dl>
<p>Extract from %attributes the &quot;attr=value&quot; pairs for names matching any of <i>name1</i>, <i>name2</i>....</p>
<p>Source:</p>

<pre>   &lt;define-tag img whitespace=delete&gt;
   &lt;img* &lt;attributes-extract name,src,alt %attributes /&gt;  /&gt;
   &lt;/define-tag&gt;
   &lt;img id=&quot;logo&quot; src=&quot;logo.gif&quot; name=&quot;Logo&quot; alt=&quot;Our logo&quot;  /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;img src=logo.gif name=Logo alt=Our logo    /&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>attributes-remove &quot;S&quot; <p>&quot;<i>name1</i>&quot; &quot;[,<i>name2</i>[,<i>name3</i>...]]&quot; &quot;%attributes&quot;</p> </dd>
</dl>
<p>Remove from %attributes the &quot;attr=value&quot; pairs for names matching any of <i>name1</i>, <i>name2</i>....</p>
<p>Source:</p>

<pre>   &lt;define-tag img whitespace=delete&gt;
   &lt;img* &lt;attributes-quote &lt;attributes-remove name,src,alt %attributes /&gt;/&gt; /&gt;
   &lt;/define-tag&gt;
   &lt;img id=&quot;logo&quot; src=&quot;logo.gif&quot; name=&quot;Logo&quot; alt=&quot;Our logo&quot;  /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;img  id=&quot;logo&quot;   /&gt;
</pre>
<p><b>Note:</b> The two previous functions are special, because unlike all other macros, their expansion do not form a group. This is necessary to parse the resulting list of attributes.</p>
<p>In those two functions, names of attributes may be regular expressions. Main goal of these primitives is to help writing macros accepting any kind of attributes without having to declare them. A canonical example is</p>
<p>Source:</p>

<pre>   &lt;define-tag href whitespace=delete&gt;
   &lt;preserve url name /&gt;
   &lt;set-var &lt;attributes-extract url,name %attributes /&gt;/&gt;
   &lt;a &lt;attributes-quote &lt;attributes-remove url,name %attributes /&gt;/&gt;
      href=&quot;&lt;get-var url /&gt;&quot;&gt;&lt;get-var name /&gt;&lt;/a&gt;
   &lt;restore  url name /&gt;
   &lt;/define-tag&gt;
   &lt;href class=web url=&quot;http://www.foo.com&quot; name=&quot;Welcome&quot;  /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;a  class=&quot;web&quot;
      href=&quot;http://www.foo.com&quot;&gt;Welcome&lt;/a&gt;
</pre>
<p>But we want now to add an image attribute. So we may write</p>
<p>Source:</p>

<pre>   &lt;define-tag href whitespace=delete&gt;
   &lt;preserve url name image /&gt;
   &lt;set-var &lt;attributes-extract url,name,image %attributes /&gt;/&gt;
   &lt;a &lt;attributes-quote &lt;attributes-remove url,name,image %attributes /&gt;/&gt;
      href=&quot;&lt;get-var url /&gt;&quot;&gt;
   &lt;if &lt;get-var image /&gt;
      &lt;img &lt;attributes-quote &lt;attributes-remove url,name,image %attributes /&gt;/&gt;
         src=&quot;&lt;get-var image /&gt;&quot; alt=&quot;&lt;get-var name /&gt;&quot; border=0  /&gt;
     &lt;get-var name /&gt;
   /&gt;
   &lt;/a&gt;
   &lt;restore  url name image /&gt;
   &lt;/define-tag&gt;
   &lt;href class=web url=&quot;http://www.foo.com&quot; name=&quot;Welcome&quot; image=&quot;foo.png&quot;/&gt;
</pre>
<p>Output:</p>

<pre>   &lt;a  class=&quot;web&quot;
      href=&quot;http://www.foo.com&quot;&gt;&lt;img  class=&quot;web&quot;
         src=&quot;foo.png&quot; alt=&quot;Welcome&quot; border=0      /&gt;&lt;/a&gt;
</pre>
<p>We need a mechanism to tell <b>mp4h</b> that some attributes refer to specific HTML tags. A solution is to prepend attribute with tag name, e.g.</p>
<p>Source:</p>

<pre>   &lt;define-tag href whitespace=delete&gt;
   &lt;preserve url name image /&gt;
   &lt;set-var &lt;attributes-extract url,name,image %attributes /&gt;/&gt;
   &lt;a &lt;attributes-quote &lt;attributes-extract a:.* %attributes /&gt;/&gt;
      href=&quot;&lt;get-var url /&gt;&quot;&gt;
   &lt;if &lt;get-var image /&gt;
      &lt;img &lt;attributes-quote &lt;attributes-extract img:.* %attributes /&gt;/&gt;
         src=&quot;&lt;get-var image /&gt;&quot; alt=&quot;&lt;get-var name /&gt;&quot;  /&gt;
     &lt;get-var name /&gt;
   /&gt;
   &lt;/a&gt;
   &lt;restore  url name image /&gt;
   &lt;/define-tag&gt;
   &lt;href a:class=web img:id=logo img:border=1
         url=&quot;http://www.foo.com&quot; name=&quot;Welcome&quot; image=&quot;foo.png&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;a  a:class=&quot;web&quot;
      href=&quot;http://www.foo.com&quot;&gt;&lt;img  img:id=&quot;logo&quot; img:border=&quot;1&quot;
         src=&quot;foo.png&quot; alt=&quot;Welcome&quot;      /&gt;&lt;/a&gt;
</pre>
<p>This example shows that regular expressions may be used within attributes names, but it is still incomplete, because we want to remove prefix from attributes. One solution is with &quot;subst-in-string&quot;, but there is a more elegant one:</p>
<p>Source:</p>

<pre>   &lt;define-tag href whitespace=delete&gt;
   &lt;preserve url name image /&gt;
   &lt;set-var &lt;attributes-extract url,name,image %attributes /&gt;/&gt;
   &lt;a &lt;attributes-quote &lt;attributes-extract :a:(.*) %attributes /&gt;/&gt;
      href=&quot;&lt;get-var url /&gt;&quot;&gt;
   &lt;if &lt;get-var image /&gt;
      &lt;img &lt;attributes-quote &lt;attributes-extract :img:(.*) %attributes /&gt;/&gt;
         src=&quot;&lt;get-var image /&gt;&quot; alt=&quot;&lt;get-var name /&gt;&quot;  /&gt;
     &lt;get-var name /&gt;
   /&gt;
   &lt;/a&gt;
   &lt;restore  url name image /&gt;
   &lt;/define-tag&gt;
   &lt;href :a:class=web :img:id=logo :img:border=1
         url=&quot;http://www.foo.com&quot; name=&quot;Welcome&quot; image=&quot;foo.png&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;a  class=&quot;web&quot;
      href=&quot;http://www.foo.com&quot;&gt;&lt;img  id=&quot;logo&quot; border=&quot;1&quot;
         src=&quot;foo.png&quot; alt=&quot;Welcome&quot;      /&gt;&lt;/a&gt;
</pre>
<p>When there are subexpressions within regular expressions, they are printed instead of the whole expression. Note also that I put a colon before the prefix in order not to mix them with XML namespaces.</p> <h3>Entities</h3>
<p>Entities are macros in the same way as tags, but they do not take any arguments. Whereas tags are normally used to mark up text, entities contain already marked up text. Also note that unlike tags, entities are by default case sensitive.</p>
<p>An entity has the following form:</p>

<pre>   &amp;entity;
</pre>
<dl> 
<dt>•</dt> 
<dd>define-entity <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>This function lets you define your own entities. First argument is the entity name. Replacement text is the function body.</p>
<p>Source:</p>

<pre>   &lt;define-entity foo&gt;bar&lt;/define-entity&gt;
   &amp;foo;
</pre>
<p>Output:</p>

<pre>   bar
</pre> <h3>Variables</h3>
<p>Variables are a special case of simple tags, because they do not accept attributes. In fact their use is different, because variables contain text whereas macros act like operators. A nice feature concerning variables is their manipulation as arrays. Indeed variables can be considered like newline separated lists, which will allow powerful manipulation functions as we will see below.</p>
<dl> 
<dt>•</dt> 
<dd>set-var &quot;S&quot; <p>&quot;<i>name</i>[=<i>value</i>]&quot; &quot;[<i>name</i>[=<i>value</i>]] ...&quot;</p> </dd>
</dl>
<p>This command sets variables.</p>
<dl> 
<dt>•</dt> 
<dd>set-var-verbatim &quot;S&quot;&quot;V&quot; <p>&quot;<i>name</i>[=<i>value</i>]&quot; &quot;[<i>name</i>[=<i>value</i>]] ...&quot;</p> </dd>
</dl>
<p>As above but attributes are read verbatim.</p>
<dl> 
<dt>•</dt> 
<dd>set-var-x <p>&quot;name=<i>variable-name</i>&quot;</p> </dd>
</dl>
<p>This command assigns a variable the value of the body of the command. This is particularly useful when variable values contain newlines and/or quotes.</p>
<p>Note that the variable can not be indexed with this command. Note also, that this command behaves as set-var-verbatim: The body is not expanded until the variable is shown with get-var.</p>
<dl> 
<dt>•</dt> 
<dd>get-var &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>Show variable contents. If a numeric value within square brackets is appended to a variable name, it represents the index of an array. The first index of arrays is 0 by convention.</p>
<p>Source:</p>

<pre>   &lt;set-var version=&quot;0.10.1&quot; /&gt;
   This is version &lt;get-var version /&gt;
   &lt;set-var-x name=&quot;osversion&quot;&gt;Operating system is
   &quot;&lt;include command=&quot;uname&quot; /&gt;&quot;&lt;/set-var-x&gt;
   &lt;get-var osversion /&gt;
</pre>
<p>Output:</p>

<pre>   This is version 0.10.1
</pre>
<p>Operating system is <br/> &quot;Linux <br/> &quot;</p>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;0
   1
   2
   3&quot; /&gt;
   &lt;get-var foo[2] foo[0] foo /&gt;
</pre>
<p>Output:</p>

<pre>   200
   1
   2
   3
</pre>
<dl> 
<dt>•</dt> 
<dd>get-var-once &quot;S&quot;&quot;V&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>As above but attributes are not expanded.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;0.10.1&lt;/define-tag&gt;
   &lt;set-var version=&quot;&lt;foo/&gt;&quot; /&gt;;;;
   Here is version &lt;get-var version /&gt;
   &lt;set-var-verbatim version=&quot;&lt;foo/&gt;&quot; /&gt;;;;
   Here is version &lt;get-var version /&gt;
   &lt;set-var-verbatim version=&quot;&lt;foo/&gt;&quot; /&gt;;;;
   Here is version &lt;get-var-once version /&gt;
</pre>
<p>Output:</p>

<pre>   Here is version 0.10.1
   Here is version 0.10.1
   Here is version &lt;foo/&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>preserve &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>All variables are global, there is no variable or macro scope. For this reason a stack is used to preserve variables. When this command is invoked, arguments are names of variables, whose values are put at the top of the stack and variables are reset to an empty string.</p>
<dl> 
<dt>•</dt> 
<dd>restore &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>This is the opposite: arguments are names of variables, which are set to the value found at the top of the stack, and stack is popped down.</p>
<p><b>Note:</b> The &quot;preserve&quot; tag pushes its last argument first, whereas &quot;restore&quot; first pops its first argument.</p>
<p>Source:</p>

<pre>   &lt;define-tag foo whitespace=delete&gt;
   &lt;preserve src name text /&gt;
   &lt;set-var %attributes /&gt;
   Inside: src=&lt;get-var src /&gt; name=&lt;get-var name /&gt; text=&lt;get-var text /&gt;
   &lt;restore  src name text /&gt;
   &lt;/define-tag&gt;
   &lt;set-var src=foo.png text=&quot;Hello, World!&quot; /&gt;
   Before: src=&lt;get-var src /&gt; name=&lt;get-var name /&gt; text=&lt;get-var text /&gt;
   &lt;foo src=bar name=quux /&gt;
   After: src=&lt;get-var src /&gt; name=&lt;get-var name /&gt; text=&lt;get-var text /&gt;
</pre>
<p>Output:</p>

<pre>   Before: src=foo.png name= text=Hello, World!
   Inside: src=bar name=quux text=
   After: src=foo.png name= text=Hello, World!
</pre>
<dl> 
<dt>•</dt> 
<dd>unset-var &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>Undefine variables.</p>
<dl> 
<dt>•</dt> 
<dd>var-exists &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; when this variable exists.</p>
<dl> 
<dt>•</dt> 
<dd>increment &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[by=<i>value</i>]&quot;</p> </dd>
</dl>
<p>Increment the variable whose name is the first argument. Default increment is one.</p>
<dl> 
<dt>&quot;by=<i>value</i>&quot;</dt> 
<dd>Change increment amount.</dd>
</dl>
<p>Source:</p>

<pre>   &lt;set-var i=10 /&gt;
   &lt;get-var i /&gt;
   &lt;increment i /&gt;&lt;get-var i /&gt;
   &lt;increment i by=&quot;-3&quot; /&gt;&lt;get-var i /&gt;
</pre>
<p>Output:</p>

<pre>   10
   11
   8
</pre>
<dl> 
<dt>•</dt> 
<dd>decrement &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[by=<i>value</i>]&quot;</p> </dd>
</dl>
<p>Decrement the variable whose name is the first argument. Default decrement is one.</p>
<dl> 
<dt>&quot;by=<i>value</i>&quot;</dt> 
<dd>Change decrement amount.</dd>
</dl>
<p>Source:</p>

<pre>   &lt;set-var i=10 /&gt;
   &lt;get-var i /&gt;
   &lt;decrement i /&gt;&lt;get-var i /&gt;
   &lt;decrement i by=&quot;3&quot; /&gt;&lt;get-var i /&gt;
</pre>
<p>Output:</p>

<pre>   10
   9
   6
</pre>
<dl> 
<dt>•</dt> 
<dd>copy-var &quot;S&quot; <p>&quot;<i>src</i>&quot; &quot;<i>dest</i>&quot;</p> </dd>
</dl>
<p>Copy a variable into another.</p>
<p>Source:</p>

<pre>   &lt;set-var i=10 /&gt;
   &lt;copy-var i j /&gt;
   &lt;get-var j /&gt;
</pre>
<p>Output:</p>

<pre>   10
</pre>
<dl> 
<dt>•</dt> 
<dd>defvar &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>value</i>&quot;</p> </dd>
</dl>
<p>If this variable is not defined or is defined to an empty string, then it is set to the second argument.</p>
<p>Source:</p>

<pre>   &lt;unset-var title /&gt;
   &lt;defvar title &quot;Title&quot; /&gt;&lt;get-var title /&gt;
   &lt;defvar title &quot;New title&quot; /&gt;&lt;get-var title /&gt;
</pre>
<p>Output:</p>

<pre>   Title
   Title
</pre>
<dl> 
<dt>•</dt> 
<dd>symbol-info &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Show information on symbols. If it is a variable name, the &quot;STRING&quot; word is printed as well as the number of lines contained within this variable.</p>
<p>If it is a macro name, one of the following messages is printed: &quot;PRIM COMPLEX&quot;, &quot;PRIM TAG&quot;, &quot;USER COMPLEX&quot; or &quot;USER TAG&quot;</p>
<p>Source:</p>

<pre>   &lt;set-var x=&quot;0\n1\n2\n3\n4&quot; /&gt;
   &lt;define-tag foo&gt;bar&lt;/define-tag&gt;
   &lt;define-tag bar endtag=required&gt;quux&lt;/define-tag&gt;
   &lt;symbol-info x /&gt;
   &lt;symbol-info symbol-info /&gt;
   &lt;symbol-info define-tag /&gt;
   &lt;symbol-info foo /&gt;
   &lt;symbol-info bar /&gt;
</pre>
<p>Output:</p>

<pre>   STRING
   5
   PRIM TAG
   PRIM COMPLEX
   USER TAG
   USER COMPLEX
</pre> <h3>String Functions</h3>
<dl> 
<dt>•</dt> 
<dd>string-length &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Prints the length of the string.</p>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;0
   1
   2
   3&quot; /&gt;;;;
   &lt;string-length &lt;get-var foo /&gt; /&gt;
   &lt;set-var foo=&quot;0 1 2 3&quot; /&gt;;;;
   &lt;set-var l=&lt;string-length &lt;get-var foo /&gt; /&gt; /&gt;;;;
   &lt;get-var l /&gt;
</pre>
<p>Output:</p>

<pre>   7
   7
</pre>
<dl> 
<dt>•</dt> 
<dd>downcase &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Convert to lowercase letters.</p>
<p>Source:</p>

<pre>   &lt;downcase &quot;Does it work?&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   does it work?
</pre>
<dl> 
<dt>•</dt> 
<dd>upcase &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Convert to uppercase letters.</p>
<p>Source:</p>

<pre>   &lt;upcase &quot;Does it work?&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   DOES IT WORK?
</pre>
<dl> 
<dt>•</dt> 
<dd>capitalize &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Convert to a title, with a capital letter at the beginning of every word.</p>
<p>Source:</p>

<pre>   &lt;capitalize &quot;Does it work?&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   Does It Work?
</pre>
<dl> 
<dt>•</dt> 
<dd>substring &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;[<i>start</i> [<i>end</i>]]&quot;</p> </dd>
</dl>
<p>Extracts a substring from a string. First argument is original string, second and third are respectively start and end indexes. By convention first character has a null index.</p>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;abcdefghijk&quot; /&gt;
   &lt;substring &lt;get-var foo /&gt; 4 /&gt;
   &lt;substring &lt;get-var foo /&gt; 4 6 /&gt;
</pre>
<p>Output:</p>

<pre>   efghijk
   ef
</pre>
<dl> 
<dt>•</dt> 
<dd>string-eq &quot;S&quot; <p>&quot;<i>string1</i>&quot; &quot;<i>string2</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if first two arguments are equal.</p>
<p>Source:</p>

<pre>   1:&lt;string-eq &quot;aAbBcC&quot; &quot;aabbcc&quot; /&gt;
   2:&lt;string-eq &quot;aAbBcC&quot; &quot;aAbBcC&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   1:
   2:true
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<p>Source:</p>

<pre>   1:&lt;string-eq &quot;aAbBcC&quot; &quot;aabbcc&quot; caseless=true /&gt;
   2:&lt;string-eq &quot;aAbBcC&quot; &quot;aAbBcC&quot; caseless=true /&gt;
</pre>
<p>Output:</p>

<pre>   1:true
   2:true
</pre>
<dl> 
<dt>•</dt> 
<dd>string-neq &quot;S&quot; <p>&quot;<i>string1</i>&quot; &quot;<i>string2</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if the first two arguments are not equal.</p>
<p>Source:</p>

<pre>   1:&lt;string-neq &quot;aAbBcC&quot; &quot;aabbcc&quot; /&gt;
   2:&lt;string-neq &quot;aAbBcC&quot; &quot;aAbBcC&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   1:true
   2:
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<p>Source:</p>

<pre>   1:&lt;string-neq &quot;aAbBcC&quot; &quot;aabbcc&quot; caseless=true /&gt;
   2:&lt;string-neq &quot;aAbBcC&quot; &quot;aAbBcC&quot; caseless=true /&gt;
</pre>
<p>Output:</p>

<pre>   1:
   2:
</pre>
<dl> 
<dt>•</dt> 
<dd>string-compare &quot;S&quot; <p>&quot;<i>string1</i>&quot; &quot;<i>string2</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>Compares two strings and returns one of the values less, greater or equal depending on this comparison.</p>
<p>Source:</p>

<pre>   1:&lt;string-compare &quot;aAbBcC&quot; &quot;aabbcc&quot; /&gt;
   2:&lt;string-compare &quot;aAbBcC&quot; &quot;aAbBcC&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   1:less
   2:equal
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<p>Source:</p>

<pre>   1:&lt;string-compare &quot;aAbBcC&quot; &quot;aabbcc&quot; caseless=true /&gt;
</pre>
<p>Output:</p>

<pre>   1:equal
</pre>
<dl> 
<dt>•</dt> 
<dd>char-offsets &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;<i>character</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>Prints an array containing indexes where the character appear in the string.</p>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<p>Source:</p>

<pre>   1:&lt;char-offsets &quot;abcdAbCdaBcD&quot; a /&gt;
   2:&lt;char-offsets &quot;abcdAbCdaBcD&quot; a caseless=true /&gt;
</pre>
<p>Output:</p>

<pre>   1:0
   8
   2:0
   4
   8
</pre>
<dl> 
<dt>•</dt> 
<dd>printf &quot;S&quot; <p>&quot;<i>format</i>&quot; &quot;<i>string</i>&quot; &quot;[<i>string</i> ...]&quot;</p> </dd>
</dl>
<p>Prints according to a given format. Currently only the %s flag character is recognized, and &quot;$&quot; extension is supported to change order of arguments.</p>
<p>Source:</p>

<pre>   1:&lt;printf &quot;foo %s bar %s&quot; baz 10 /&gt;
   2:&lt;printf &quot;foo %2$s bar %1$s&quot; baz 10 /&gt;
</pre>
<p>Output:</p>

<pre>   1:foo baz bar 10
   2:foo 10 bar baz
</pre> <h3>Regular Expressions</h3>
<p>Regular expression support is provided by the PCRE (Perl Compatible Regular Expressions) library package, which is open source software, copyright by the University of Cambridge. This is a very nice piece of software, latest versions are available at <br/> &quot;&lt;URL:ftp://ftp.csx.cam.ac.uk/pub/software/programming/pcre/&gt;&quot;.</p>
<p>Before version 1.0.6, POSIX regular expressions were implemented. For this reason, the following macros recognize two attributes, &quot;caseless=true&quot; and &quot;singleline=true|false&quot;. But Perl allows a much better control on regular expressions with so called modifiers, which are assed to the new &quot;reflags&quot; attribute. It may contain one or more modifiers:</p>
<dl> 
<dt><b>i</b> Matching is case insensitive</dt> 
 
<dt><b>m</b> Treat string as multiple lines. When set, a &quot;^&quot; matches any beginning of line, and &quot;$&quot; any end of line. By default, they match begin and end of string.</dt> 
 
<dt><b>s</b> Treat string as single line. A dot (&quot;.&quot;) may also match a newline, whereas it does not by default.</dt> 
 
<dt><b>x</b> Allow formatted regular expression, that means whitespaces, newlines and comments are removed from regular expression before processing.</dt> 

</dl>
<p><b>Note:</b> Attribute &quot;singleline=true&quot; is a synonym for the &quot;s&quot; modifier, whereas &quot;singleline=false&quot; is a synonym for the &quot;m&quot; modifier. This behaviour was different up to <b>mp4h</b> 1.0.6.</p>
<dl> 
<dt>•</dt> 
<dd>subst-in-string &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;<i>regexp</i>&quot; &quot;[<i>replacement</i>]&quot; &quot;[caseless=true]&quot; &quot;[singleline=true|false]&quot; &quot;[reflags=[imsx]]&quot;</p> </dd>
</dl>
<p>Replace a regular expression in a string by a replacement text.</p>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;abcdefghijk&quot; /&gt;
   &lt;subst-in-string &lt;get-var foo /&gt; &quot;[c-e]&quot; /&gt;
   &lt;subst-in-string &lt;get-var foo /&gt; &quot;([c-e])&quot; &quot;\\1 &quot; /&gt;
</pre>
<p>Output:</p>

<pre>   abfghijk
   abc d e fghijk
</pre>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;abcdefghijk\nabcdefghijk\nabcdefghijk&quot; /&gt;
   &lt;subst-in-string &lt;get-var foo /&gt; &quot;.$&quot; &quot;&quot; /&gt;
   &lt;subst-in-string &lt;get-var foo /&gt; &quot;.$&quot; &quot;&quot; singleline=false /&gt;
   &lt;subst-in-string &lt;get-var foo /&gt; &quot;
      ([a-c]) | [0-9]
        &quot; &quot;:\\1:&quot; reflags=x /&gt;
</pre>
<p>Output:</p>

<pre>   abcdefghijk
   abcdefghijk
   abcdefghij
   abcdefghij
   abcdefghij
   abcdefghij
   :a::b::c:defghijk
   :a::b::c:defghijk
   :a::b::c:defghijk
</pre>
<dl> 
<dt>•</dt> 
<dd>subst-in-var &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>regexp</i>&quot; &quot;[<i>replacement</i>]&quot; &quot;[caseless=true]&quot; &quot;[singleline=true|false]&quot; &quot;[reflags=[imsx]]&quot;</p> </dd>
</dl>
<p>Performs substitutions inside variable content.</p>
<dl> 
<dt>•</dt> 
<dd>match &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;<i>regexp</i>&quot; &quot;[caseless=true]&quot; &quot;[singleline=true|false]&quot; &quot;[reflags=[imsx]]&quot; &quot;[action=report|extract|delete|startpos|endpos|length]&quot;</p> </dd>
</dl>
<dl> 
<dt>&quot;action=report&quot;</dt> 
<dd>Prints &quot;true&quot; if string contains regexp.</dd> 
<dt>&quot;action=extract&quot;</dt> 
<dd>Prints the expression matching regexp in string.</dd> 
<dt>&quot;action=delete&quot;</dt> 
<dd>Prints the string without the expression matching regexp in string.</dd> 
<dt>&quot;action=startpos&quot;</dt> 
<dd>Prints the first char of the expression matching regexp in string. If there is no match, returns -1.</dd> 
<dt>&quot;action=endpos&quot;</dt> 
<dd>Prints the last char of the expression matching regexp in string. If there is no match, returns -1.</dd> 
<dt>&quot;action=length&quot;</dt> 
<dd>Prints the length of the expression matching regexp in string.</dd>
</dl>
<p>Source:</p>

<pre>   1:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; /&gt;
   2:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; action=extract /&gt;
   3:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; action=delete /&gt;
   4:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; action=startpos /&gt;
   5:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; action=endpos /&gt;
   6:&lt;match &quot;abcdefghijk&quot; &quot;[c-e]+&quot; action=length /&gt;
</pre>
<p>Output:</p>

<pre>   1:true
   2:cde
   3:abfghijk
   4:2
   5:5
   6:3
</pre> <h3>Arrays</h3>
<p>With <b>mp4h</b> one can easily deal with string arrays. Variables can be treated as a single value or as a newline separated list of strings. Thus after defining</p>
<p>&lt;set-var digits=&quot;0 <br/> 1 <br/> 2 <br/> 3&quot; /&gt;</p>
<p>one can view its content or one of these values:</p>
<p>Source:</p>

<pre>   &lt;get-var digits /&gt;
   &lt;get-var digits[2] /&gt;
</pre>
<p>Output:</p>

<pre>   0
   1
   2
   3
   2
</pre>
<dl> 
<dt>•</dt> 
<dd>array-size &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Returns an array size which is the number of lines present in the variable.</p>
<p>Source:</p>

<pre>   &lt;array-size digits /&gt;
</pre>
<p>Output:</p>

<pre>   4
</pre>
<dl> 
<dt>•</dt> 
<dd>array-push &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>value</i>&quot;</p> </dd>
</dl>
<p>Add a value (or more if this value contains newlines) at the end of an array.</p>
<p>Source:</p>

<pre>   &lt;array-push digits &quot;10\n11\n12&quot; /&gt;
   &lt;get-var digits /&gt;
</pre>
<p>Output:</p>

<pre>   0
   1
   2
   3
   10
   11
   12
</pre>
<dl> 
<dt>•</dt> 
<dd>array-pop &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Remove the toplevel value of an array and returns this string.</p>
<dl> 
<dt>•</dt> 
<dd>array-topvalue &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Prints the last entry of an array.</p>
<p>Source:</p>

<pre>   &lt;array-topvalue digits /&gt;
</pre>
<p>Output:</p>

<pre>   12
</pre>
<dl> 
<dt>•</dt> 
<dd>array-add-unique &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>value</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>Add a value at the end of an array if this value is not already present in this variable.</p>
<p>Source:</p>

<pre>   &lt;array-add-unique digits 2 /&gt;
   &lt;get-var digits /&gt;
</pre>
<p>Output:</p>

<pre>   0
   1
   2
   3
   10
   11
   12
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>array-concat &quot;S&quot; <p>&quot;<i>name1</i>&quot; &quot;[<i>name2</i>] ...&quot;</p> </dd>
</dl>
<p>Concatenates all arrays into the first one.</p>
<p>Source:</p>

<pre>   &lt;set-var foo=&quot;foo&quot; /&gt;
   &lt;set-var bar=&quot;bar&quot; /&gt;
   &lt;array-concat foo bar /&gt;&lt;get-var foo /&gt;
</pre>
<p>Output:</p>

<pre>   foo
   bar
</pre>
<dl> 
<dt>•</dt> 
<dd>array-member &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>value</i>&quot; &quot;[caseless=true]&quot;</p> </dd>
</dl>
<p>If value is contained in array, returns its index otherwise returns -1.</p>
<p>Source:</p>

<pre>   &lt;array-member digits 11 /&gt;
</pre>
<p>Output:</p>

<pre>   5
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>array-shift &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;<i>offset</i>&quot; &quot;[start=<i>start</i>]&quot;</p> </dd>
</dl>
<p>Shifts an array. If offset is negative, indexes below 0 are lost. If offset is positive, first indexes are filled with empty strings.</p>
<p>Source:</p>

<pre>   &lt;array-shift digits 2 /&gt;
   Now: &lt;get-var digits /&gt;
   &lt;array-shift digits -4 /&gt;
   And: &lt;get-var digits /&gt;
</pre>
<p>Output:</p>

<pre>   Now:
</pre>
<p>0 <br/> 1 <br/> 2 <br/> 3 <br/> 10 <br/> 11 <br/> 12</p>
<p>And: 2 <br/> 3 <br/> 10 <br/> 11 <br/> 12</p>
<dl> 
<dt>&quot;start=<i>start</i>&quot;</dt> 
<dd>Change origin of shifts (default is 0). <p>Source:</p>  <pre>   &lt;array-shift digits -2 start=2 /&gt;&lt;get-var digits /&gt;
    </pre> <p>Output:</p>  <pre>   2
   3
   12
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>sort &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[caseless=true]&quot; &quot;[numeric=true]&quot; &quot;[sortorder=reverse]&quot;</p> </dd>
</dl>
<p>Sort lines of an array in place. Default is to sort lines alphabetically.</p>
<p>Source:</p>

<pre>   &lt;sort digits /&gt;&lt;get-var digits /&gt;
</pre>
<p>Output:</p>

<pre>   12
   2
   3
</pre>
<dl> 
<dt>&quot;caseless=true&quot;</dt> 
<dd>Comparison is case insensitive.</dd> 
<dt>&quot;numeric=true&quot;</dt> 
<dd>Sort lines numerically <p>Source:</p>  <pre>   &lt;sort digits numeric=true /&gt;&lt;get-var digits /&gt;
    </pre> <p>Output:</p>  <pre>   2
   3
   12
    </pre> </dd> 
<dt>&quot;sortorder=reverse&quot;</dt> 
<dd>Reverse sort order <p>Source:</p>  <pre>   &lt;sort digits numeric=true sortorder=reverse /&gt;;;;
   &lt;get-var digits /&gt;
    </pre> <p>Output:</p>  <pre>   12
   3
   2
    </pre> </dd>
</dl> <h3>Numerical operators</h3>
<p>These operators perform basic arithmetic operations. When all operands are integers result is an integer too, otherwise it is a float. These operators are self-explanatory.</p>
<ul> <li>add &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li> <li>substract &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li> <li>multiply &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li> <li>divide &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li> <li>min &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li> <li>max &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot; &quot;[<i>number3</i>] ...&quot;</p> </li>
</ul>
<p>Source:</p>

<pre>   &lt;add 1 2 3 4 5 6 /&gt;
   &lt;add 1 2 3 4 5 6. /&gt;
</pre>
<p>Output:</p>

<pre>   21
   21.000000
</pre>
<p>Source:</p>

<pre>   &lt;define-tag factorial whitespace=delete&gt;
   &lt;ifeq %0 1 1 &lt;multiply %0 &quot;&lt;factorial &lt;substract %0 1 /&gt; /&gt;&quot; /&gt; /&gt;
   &lt;/define-tag&gt;
   &lt;factorial 6 /&gt;
</pre>
<p>Output:</p>

<pre>   720
</pre>
<dl> 
<dt>•</dt> 
<dd>modulo &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot;</p> </dd>
</dl>
<p>Unlike functions listed above the modulo function cannot handle more than 2 arguments, and these arguments must be integers.</p>
<p>Source:</p>

<pre>   &lt;modulo 345 7 /&gt;
</pre>
<p>Output:</p>

<pre>   2
</pre>
<p>Those functions compare two numbers and returns &quot;true&quot; when this comparison is true. If one argument is not a number, comparison is false.</p>
<dl> 
<dt>•</dt> 
<dd>gt &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if first argument is greater than second.</p>
<dl> 
<dt>•</dt> 
<dd>lt &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if first argument is lower than second.</p>
<dl> 
<dt>•</dt> 
<dd>eq &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if arguments are equal.</p>
<dl> 
<dt>•</dt> 
<dd>neq &quot;S&quot; <p>&quot;<i>number1</i>&quot; &quot;<i>number2</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if arguments are not equal.</p> <h3>Relational operators</h3>
<dl> 
<dt>•</dt> 
<dd>not &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if string is empty, otherwise returns an empty string.</p>
<dl> 
<dt>•</dt> 
<dd>and &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;[<i>string</i>] ...&quot;</p> </dd>
</dl>
<p>Returns the last argument if all arguments are non empty.</p>
<dl> 
<dt>•</dt> 
<dd>or &quot;S&quot; <p>&quot;<i>string</i>&quot; &quot;[<i>string</i>] ...&quot;</p> </dd>
</dl>
<p>Returns the first non empty argument.</p> <h3>Flow functions</h3>
<dl> 
<dt>•</dt> 
<dd>group &quot;S&quot;&quot;V&quot; <p>&quot;<i>expression</i>&quot; &quot;[<i>expression</i>] ...&quot; &quot;[separator=<i>string</i>]&quot;</p> </dd>
</dl>
<p>This function groups multiple statements into a single one. Some examples will be seen below with conditional operations.</p>
<p>A less intuitive but very helpful use of this macro is to preserve newlines when &quot;whitespace=delete&quot; is specified.</p>
<p>Source:</p>

<pre>   &lt;define-tag text1&gt;
   Text on
   3 lines without
   whitespace=delete
   &lt;/define-tag&gt;
   &lt;define-tag text2 whitespace=delete&gt;
   Text on
   3 lines with
   whitespace=delete
   &lt;/define-tag&gt;
   &lt;define-tag text3 whitespace=delete&gt;
   &lt;group &quot;Text on
   3 lines with
   whitespace=delete&quot; /&gt;
   &lt;/define-tag&gt;
   &lt;text1/&gt;
   &lt;text2/&gt;
   &lt;text3/&gt;
</pre>
<p>Output:</p>

<pre>   Text on
   3 lines without
   whitespace=delete
</pre>
<p>Text on3 lines withwhitespace=delete <br/> Text on <br/> 3 lines with <br/> whitespace=delete</p>
<p>Note that newlines are suppressed in &quot;text2&quot; and result is certainly unwanted.</p>
<dl> 
<dt>•</dt> 
<dd>compound <p>&quot;<i>expression</i>&quot; &quot;[<i>expression</i>] ...&quot; &quot;[separator=<i>string</i>]&quot;</p> </dd>
</dl>
<p>Like &quot;group&quot;, but this tag is complex.</p>
<dl> 
<dt>&quot;separator=<i>string</i>&quot;</dt> 
<dd>By default arguments are put aside. This attribute define a separator inserted between arguments.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>disjoin &quot;S&quot; <p>&quot;<i>expression</i>&quot;</p> </dd>
</dl>
<p>Does the opposite job to &quot;group&quot;, its argument is no more treated as a single object when processed by another command.</p>
<dl> 
<dt>•</dt> 
<dd>noexpand &quot;S&quot;&quot;V&quot; <p>&quot;<i>command</i>&quot; &quot;[<i>command</i>] ...&quot;</p> </dd>
</dl>
<p>Prints its arguments without expansion. They will never be expanded unless the &quot;expand&quot; tag is used to cancel this &quot;noexpand&quot; tag.</p>
<dl> 
<dt>•</dt> 
<dd>expand &quot;S&quot; <p>&quot;<i>command</i>&quot; &quot;[<i>command</i>] ...&quot;</p> </dd>
</dl>
<p>Cancels the &quot;noexpand&quot; tag.</p>
<p>Source:</p>

<pre>   &lt;subst-in-string &quot;=LT=define-tag foo&gt;bar=LT=/define-tag&gt;&quot; &quot;=LT=&quot; &quot;&lt;&quot; /&gt;
   &lt;foo/&gt;
   &lt;subst-in-string &quot;=LT=define-tag foo&gt;quux=LT=/define-tag&gt;&quot; &quot;=LT=&quot;
      &quot;&lt;noexpand &quot;&lt;&quot; /&gt;&quot; /&gt;
   &lt;foo/&gt;
</pre>
<p>Output:</p>

<pre>   bar
   &lt;define-tag foo&gt;quux&lt;/define-tag&gt;
   bar
</pre>
<dl> 
<dt>•</dt> 
<dd>if &quot;S&quot;&quot;V&quot; <p>&quot;<i>string</i>&quot; &quot;<i>then-clause</i>&quot; &quot;[<i>else-clause</i>]&quot;</p> </dd>
</dl>
<p>If string is non empty, second argument is evaluated otherwise third argument is evaluated.</p>
<p>Source:</p>

<pre>   &lt;define-tag test whitespace=delete&gt;
   &lt;if %0 &quot;yes&quot; &quot;no&quot; /&gt;
   &lt;/define-tag&gt;
   &lt;test &quot;string&quot; /&gt;
   &lt;test &quot;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   yes
   no
</pre>
<dl> 
<dt>•</dt> 
<dd>ifeq &quot;S&quot;&quot;V&quot; <p>&quot;<i>string1</i>&quot; &quot;<i>string2</i>&quot; &quot;<i>then-clause</i>&quot; &quot;[<i>else-clause</i>]&quot;</p> </dd>
</dl>
<p>If first two arguments are identical strings, third argument is evaluated otherwise fourth argument is evaluated.</p>
<dl> 
<dt>•</dt> 
<dd>ifneq &quot;S&quot;&quot;V&quot; <p>&quot;<i>string1</i>&quot; &quot;<i>string2</i>&quot; &quot;<i>then-clause</i>&quot; &quot;[<i>else-clause</i>]&quot;</p> </dd>
</dl>
<p>If first two arguments are not identical strings, third argument is evaluated otherwise fourth argument is evaluated.</p>
<dl> 
<dt>•</dt> 
<dd>when <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>When argument is not empty, its body is evaluated.</p>
<dl> 
<dt>•</dt> 
<dd>while &quot;V&quot; <p>&quot;<i>cond</i>&quot;</p> </dd>
</dl>
<p>While condition is true, body function is evaluated.</p>
<p>Source:</p>

<pre>   &lt;set-var i=10 /&gt;
   &lt;while &lt;gt &lt;get-var i /&gt; 0 /&gt;&gt;;;;
     &lt;get-var i /&gt; &lt;decrement i /&gt;;;;
   &lt;/while&gt;
</pre>
<p>Output:</p>

<pre>   10 9 8 7 6 5 4 3 2 1
</pre>
<dl> 
<dt>•</dt> 
<dd>foreach <p>&quot;<i>variable</i>&quot; &quot;<i>array</i>&quot; &quot;[start=<i>start</i>]&quot; &quot;[end=<i>end</i>]&quot; &quot;[step=<i>pas</i>]&quot;</p> </dd>
</dl>
<p>This macro is similar to the &quot;foreach&quot; Perl's macro: a variable loops over array values and function body is evaluated for each value.</p>
<p>first argument is a generic variable name, and second is the name of an array.</p>
<p>Source:</p>

<pre>   &lt;set-var x=&quot;1\n2\n3\n4\n5\n6&quot; /&gt;
   &lt;foreach i x&gt;&lt;get-var i /&gt; &lt;/foreach&gt;
</pre>
<p>Output:</p>

<pre>   1 2 3 4 5 6
</pre>
<dl> 
<dt>&quot;start=<i>start</i>&quot;</dt> 
<dd>Skips first indexes. <p>Source:</p>  <pre>   &lt;set-var x=&quot;1\n2\n3\n4\n5\n6&quot; /&gt;
   &lt;foreach i x start=3&gt;&lt;get-var i /&gt; &lt;/foreach&gt;
    </pre> <p>Output:</p>  <pre>   4 5 6
    </pre> </dd> 
<dt>&quot;end=<i>end</i>&quot;</dt> 
<dd>Stops after index has reached that value. <p>Source:</p>  <pre>   &lt;set-var x=&quot;1\n2\n3\n4\n5\n6&quot; /&gt;
   &lt;foreach i x end=3&gt;&lt;get-var i /&gt; &lt;/foreach&gt;
    </pre> <p>Output:</p>  <pre>   1 2 3
    </pre> </dd> 
<dt>&quot;step=<i>step</i>&quot;</dt> 
<dd>Change index increment (default is 1). If step is negative, array is treated in reverse order. <p>Source:</p>  <pre>   &lt;set-var x=&quot;1\n2\n3\n4\n5\n6&quot; /&gt;
   &lt;foreach i x step=2&gt;&lt;get-var i /&gt; &lt;/foreach&gt;
   &lt;foreach i x step=-2&gt;&lt;get-var i /&gt; &lt;/foreach&gt;
    </pre> <p>Output:</p>  <pre>   1 3 5 
   6 4 2
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>var-case &quot;S&quot;&quot;V&quot; <p>&quot;<i>var1</i>=<i>value1</i> <i>action1</i>&quot; &quot;[<i>var2</i>=<i>value2</i> <i>action2</i> ...&quot;</p> </dd>
</dl>
<p>This command performs multiple conditions with a single instruction.</p>
<p>Source:</p>

<pre>   &lt;set-var i=0 /&gt;
   &lt;define-tag test&gt;
   &lt;var-case
     x=1   &lt;group &lt;increment i /&gt; x&lt;get-var i /&gt; /&gt;
     x=2   &lt;group &lt;decrement i /&gt; x&lt;get-var i /&gt; /&gt;
     y=1   &lt;group &lt;increment i /&gt; y&lt;get-var i /&gt; /&gt;
     y=2   &lt;group &lt;decrement i /&gt; y&lt;get-var i /&gt; /&gt;
   /&gt;
   &lt;/define-tag&gt;
   &lt;set-var x=1 y=2 /&gt;&lt;test/&gt;
   &lt;set-var x=0 y=2 /&gt;&lt;test/&gt;
</pre>
<p>Output:</p>

<pre>   x1y0
   
   y-1
</pre>
<dl> 
<dt>•</dt> 
<dd>break &quot;S&quot;</dd>
</dl>
<p>Breaks the innermost &quot;while&quot; loop.</p>
<p>Source:</p>

<pre>   &lt;set-var i=10 /&gt;
   &lt;while &lt;gt &lt;get-var i /&gt; 0 /&gt;&gt;;;;
     &lt;get-var i /&gt; &lt;decrement i /&gt;;;;
     &lt;ifeq &lt;get-var i /&gt; 5 &lt;break/&gt; /&gt;;;;
   &lt;/while&gt;
</pre>
<p>Output:</p>

<pre>   10 9 8 7 6
</pre>
<dl> 
<dt>•</dt> 
<dd>return &quot;S&quot; <p>&quot;[up=number]&quot; &quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>This command immediately exits from the innermost macro. A message may also be inserted. But this macro changes token parsing so its use may become very hazardous in some situations.</p>
<dl> 
<dt>&quot;up=<i>number</i>&quot;</dt> 
<dd>This attribute determines how much levels have to be exited. By default only one level is skipped. With a null value, all current macros are exited from. A negative value do the same, and stops processing current file.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>warning &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>Prints a warning on standard error.</p>
<dl> 
<dt>•</dt> 
<dd>exit &quot;S&quot; <p>&quot;[status=<i>rc</i>]&quot; &quot;[message=<i>string</i>]&quot;</p> </dd>
</dl>
<p>Immediately exits program.</p>
<dl> 
<dt>&quot;message=<i>string</i>&quot;</dt> 
<dd>Prints a message to the standard error.</dd> 
<dt>&quot;status=<i>rc</i>&quot;</dt> 
<dd>Selects the code returned by the program (-1 by default).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>at-end-of-file</dd>
</dl>
<p>This is a special command: its content is stored and will be expanded after end of input.</p> <h3>File functions</h3>
<dl> 
<dt>•</dt> 
<dd>directory-contents &quot;S&quot; <p>&quot;<i>dirname</i>&quot; &quot;[matching=regexp]&quot;</p> </dd>
</dl>
<p>Returns a newline separated list of files contained in a given directory.</p>
<p>Source:</p>

<pre>   &lt;directory-contents . matching=&quot;.*\\.mp4h$&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   mp4h.mp4h
</pre>
<dl> 
<dt>•</dt> 
<dd>real-path &quot;S&quot; <p>&quot;patname=<i>pathname</i>&quot;</p> </dd>
</dl>
<p>Resolves all symbolic links, extra ``/'' characters and references to /./ and /../ in pathname, and expands into the resulting absolute pathname. All but the last component of pathname must exist when real-path is called.</p>
<p>This tag is particularly useful when comparing if file or directory names are identical.</p>
<p>Source:</p>

<pre>   &lt;real-path pathname=&lt;__file__/&gt; /&gt;
</pre>
<p>Output:</p>

<pre>   /build/mp4h-hnTJlJ/mp4h-1.3.1/doc/mp4h.mp4h
</pre>
<dl> 
<dt>•</dt> 
<dd>file-exists &quot;S&quot; <p>&quot;<i>filename</i>&quot;</p> </dd>
</dl>
<p>Returns &quot;true&quot; if file exists.</p>
<dl> 
<dt>•</dt> 
<dd>get-file-properties &quot;S&quot; <p>&quot;<i>filename</i>&quot;</p> </dd>
</dl>
<p>Returns an array of information on this file. These information are: size, type, ctime, mtime, atime, owner and group.</p>
<p>Source:</p>

<pre>   &lt;get-file-properties &lt;__file__/&gt; /&gt;
</pre>
<p>Output:</p>

<pre>   68604
   FILE
   1767645040
   1767645040
   1767645040
   root
   root
</pre>
<dl> 
<dt>•</dt> 
<dd>include &quot;S&quot; <p>&quot;file=<i>filename</i> | command=<i>command-line</i>&quot; &quot;[alt=<i>action</i>]&quot; &quot;[verbatim=true]&quot;</p> </dd>
</dl>
<p>Insert the contents of a file in the file system - if the &quot;file&quot; attribute is given -, or the output from executing a system command - if the &quot;command&quot; attribute is given - into the input stream. For backwards compatibility, if neither the &quot;file&quot; nor the &quot;command&quot; attributes are given, the first argument is taken as a file to include.</p>
<dl> 
<dt>&quot;file=<i>filename</i>&quot;</dt> 
<dd>The given file is read and inserted into the input stream. This attribute cannot be combined with the command attribute. <p>Files are first searched in current directory, then in directories specified on command-line with the &quot;-I&quot; option, next in directories listed in the &quot;MP4HLIB&quot; environment variable (it used to be &quot;MP4HPATH&quot; for versions prior to 1.3), and last under the compile-time location (&quot;/usr/local/lib/mp4h/1.3.1:/usr/local/share/mp4h&quot; by default).</p> </dd> 
<dt>&quot;command=<i>command-line</i>&quot;</dt> 
<dd>The given command line is executed on the operating system, and the output of it is inserted in the input stream. This attribute cannot be combined with the file attribute. <p>The given command line is executed using the <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) standard C library routine. The command is executed using the standard system shell, which on Posix compliant systems is <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).</p> </dd> 
<dt>&quot;alt=<i>action</i>&quot;</dt> 
<dd>If file is not found, this alternate action is handled. If this attribute is not set and file is not found, then an error is raised. This attribute has no effect when the command attribute is specified.</dd> 
<dt>&quot;verbatim=true&quot;</dt> 
<dd>File content is included without expansion. This is similar to using the <b>m4</b> undivert macro with a filename as argument.</dd>
</dl>
<p>Source:</p>

<pre>   &lt;include command=&quot;uname -s&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   Linux
</pre>
<dl> 
<dt>•</dt> 
<dd>use &quot;S&quot; <p>&quot;name=<i>package</i>&quot;</p> </dd>
</dl>
<p>Load definitions from a package file.</p>
<dl> 
<dt>•</dt> 
<dd>comment</dd>
</dl>
<p>This tag does nothing, its body is simply discarded.</p>
<dl> 
<dt>•</dt> 
<dd>set-eol-comment &quot;S&quot; <p>&quot;[<i>string</i>]&quot;</p> </dd>
</dl>
<p>Change comment characters.</p>
<dl> 
<dt>•</dt> 
<dd>set-quotes &quot;S&quot; <p>&quot;[<i>string</i> <i>string</i>]&quot; &quot;[display=visible]&quot;</p> </dd>
</dl>
<p>By default, all characters between &quot;&lt;@[&quot; and &quot;]@&quot;&gt; pairs are read without parsing. When called without argument, this macro inhibates this feature. When called with two arguments, it redefines begin and end delimiters. Begin delimiter must begin with a left-angle bracket, and end delimiter must end with a right-angle bracket.</p>
<dl> 
<dt>&quot;display=visible&quot;</dt> 
<dd>Delimiters are also written into output.</dd>
</dl> <h3>Diversion functions</h3>
<p>Diversions are a way of temporarily saving output. The output of <b>mp4h</b> can at any time be diverted to a temporary file, and be reinserted into the output stream, undiverted, again at a later time.</p>
<p>Numbered diversions are counted from 0 upwards, diversion number 0 being the normal output stream. The number of simultaneous diversions is limited mainly by the memory used to describe them, because <b>mp4h</b> tries to keep diversions in memory. However, there is a limit to the overall memory usable by all diversions taken altogether. When this maximum is about to be exceeded, a temporary file is opened to receive the contents of the biggest diversion still in memory, freeing this memory for other diversions. So, it is theoretically possible that the number of diversions be limited by the number of available file descriptors.</p>
<dl> 
<dt>•</dt> 
<dd>divert &quot;S&quot; <p>&quot;[ divnum=<i>diversion-number</i> ]&quot;</p> </dd>
</dl>
<p>Output is diverted using this tag, where diversion-number is the diversion to be used. If the divnum attribute is left out, diversion-number is assumed to be zero. If output is diverted to a non-existent diversion, it is simply discarded. This can be used to suppress unwanted output. See the example below.</p>
<p>When all <b>mp4h</b> input will have been processed, all existing diversions are automatically undiverted, in numerical order.</p>
<p>Several calls of divert with the same argument do not overwrite the previous diverted text, but append to it.</p>
<p>Source:</p>

<pre>   &lt;divert divnum=&quot;-1&quot;/&gt;
   This is sent nowhere...
   &lt;divert/&gt;
   This is output.
</pre>
<p>Output:</p>

<pre>   This is sent nowhere...
</pre>
<p>This is output.</p>
<dl> 
<dt>•</dt> 
<dd>undivert &quot;S&quot; <p>&quot;[ divnum=<i>diversion-number</i> ]&quot;</p> </dd>
</dl>
<p>This tag explicitly undiverts diverted text saved in the diversion with the specified number. If the divnum attribute is not given, all diversions are undiverted, in numerical order.</p>
<p>When diverted text is undiverted, it is not reread by <b>mp4h</b>, but rather copied directly to the current output. It is therefore not an error to undivert into a diversion.</p>
<p>Unlike <b>m4</b>, the <b>mp4h</b> undivert tag does not allow a file name as argument. The same can be accomplished with the include tag with the verbatim=&quot;true&quot; attribute.</p>
<p>Source:</p>

<pre>   &lt;divert divnum=&quot;1&quot;/&gt;
   This text is diverted.
   &lt;divert/&gt;
   This text is not diverted.
   &lt;undivert divnum=&quot;1&quot;/&gt;
</pre>
<p>Output:</p>

<pre>   This text is diverted.
</pre>
<p>This text is not diverted.</p>
<dl> 
<dt>•</dt> 
<dd>divnum &quot;S&quot;</dd>
</dl>
<p>This tag expands to the number of the current diversion.</p>
<p>Source:</p>

<pre>   Initial &lt;divnum/&gt;
   &lt;divert divnum=&quot;1&quot;/&gt;
   Diversion one: &lt;divnum/&gt;
   &lt;divert divnum=&quot;2&quot;/&gt;
   Diversion two: &lt;divnum/&gt;
   &lt;divert/&gt;
</pre>
<p>Output:</p>

<pre>   Initial 0
</pre>
<p>Diversion one: 1</p>
<p>Diversion two: 2</p> <h3>Debugging functions</h3>
<p>When constructs become complex it could be hard to debug them. Functions listed below are very useful when you could not figure what is wrong. These functions are not perfect yet and must be improved in future releases.</p>
<dl> 
<dt>•</dt> 
<dd>function-def &quot;S&quot; <p>&quot;<i>name</i>&quot;</p> </dd>
</dl>
<p>Prints the replacement text of a user defined macro. For instance, the macro used to generate all examples of this documentation is</p>
<p>Source:</p>

<pre>   &lt;function-def example /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;set-var-verbatim verb-body=%ubody /&gt;&lt;subst-in-var verb-body &quot;&lt;&quot; &quot;&lt;&quot; /&gt;
   &lt;subst-in-var verb-body &quot;&gt;&quot; &quot;&gt;&quot; /&gt;&lt;subst-in-var verb-body &quot;^\n*&quot; &quot;&quot; /&gt;&lt;subst-in-var verb-body &quot;^&quot; &quot;   &quot; reflags=m /&gt;&lt;set-var body=%body /&gt;&lt;subst-in-var body &quot;&lt;three-colon/&gt;[^;\n]*\n[ \t]*&quot; &quot;&quot; /&gt;&lt;subst-in-var body &quot;&lt;three-colon/&gt;$&quot; &quot;&quot; reflags=m /&gt;&lt;subst-in-var body &quot;^\n*&quot; &quot;&quot; /&gt;&lt;subst-in-var body &quot;^&quot; &quot;   &quot; reflags=m /&gt;&lt;group &quot;Source:
</pre>
<p>&lt;get-var-once verb-body /&gt;</p>
<p>Output:</p>
<p>&lt;get-var-once body /&gt;</p>
<p>&quot; /&gt;</p>
<dl> 
<dt>•</dt> 
<dd>debugmode &quot;S&quot; <p>&quot;<i>string</i>&quot;</p> </dd>
</dl>
<p>This command acts like the &quot;-d&quot; flag but can be ynamically changed.</p>
<dl> 
<dt>•</dt> 
<dd>debugfile &quot;S&quot; <p>&quot;<i>filename</i>&quot;</p> </dd>
</dl>
<p>Selects a file where debugging messages are diverted. If this filename is empty, debugging messages are sent back to standard error, and if it is set to &quot;-&quot; these messages are discarded.</p>
<p><b>Note:</b> There is no way to print these debugging messages into the document being processed.</p>
<dl> 
<dt>•</dt> 
<dd>debugging-on &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>Declare these macros traced, i.e. information about these macros will be printed if &quot;-d&quot; flag or &quot;debugmode&quot; macro are used.</p>
<dl> 
<dt>•</dt> 
<dd>debugging-off &quot;S&quot; <p>&quot;<i>name</i>&quot; &quot;[<i>name</i>] ...&quot;</p> </dd>
</dl>
<p>These macros are no more traced.</p> <h3>Miscellaneous</h3>
<dl> 
<dt>•</dt> 
<dd>__file__ &quot;S&quot; <p>&quot;[<i>name</i>]&quot;</p> </dd>
</dl>
<p>Without argument this macro prints current input filename. With an argument, this macro sets the string returned by future invocation of this macro.</p>
<dl> 
<dt>•</dt> 
<dd>__line__ &quot;S&quot; <p>&quot;[<i>number</i>]&quot;</p> </dd>
</dl>
<p>Without argument this macro prints current number line in input file. With an argument, this macro sets the number returned by future invocation of this macro.</p>
<p>Source:</p>

<pre>   This is &lt;__file__/&gt;, line &lt;__line__/&gt;.
</pre>
<p>Output:</p>

<pre>   This is ./mp4h.mp4h, line 2201.
</pre>
<p>If you closely look at source code you will see that this number is wrong. Indeed the number line is the end of the entire block containing this instruction.</p>
<dl> 
<dt>•</dt> 
<dd>__version__ &quot;S&quot;</dd>
</dl>
<p>Prints the version of <b>mp4h</b>.</p>
<dl> 
<dt>•</dt> 
<dd>dnl &quot;S&quot;</dd>
</dl>
<p>Discard all characters until newline is reached. This macro ensures that following string is a comment and does not depend of the value of comment characters.</p>
<p>Source:</p>

<pre>   &lt;dnl/&gt;This is a comment
   foo
   &lt;dnl/&gt;This is a comment
   bar
</pre>
<p>Output:</p>

<pre>   foo
   bar
</pre>
<dl> 
<dt>•</dt> 
<dd>date &quot;S&quot; <p>&quot;[epoch]&quot;</p> </dd>
</dl>
<p>Prints local time according to the epoch passed on argument. If there is no argument, current local time is printed.</p>
<dl> 
<dt>&quot;time&quot;</dt> 
<dd>An epoch time specification.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>A format specification as used with the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) C library routine.</dd>
</dl>
<p>Source:</p>

<pre>   &lt;date/&gt;
   &lt;set-var info=&lt;get-file-properties &lt;__file__/&gt; /&gt; /&gt;
   &lt;date &lt;get-var info[2] /&gt; /&gt;
   &lt;date time=&quot;&lt;get-var info[2] /&gt;&quot; format=&quot;%Y-%m-%d %H:%M:%S&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   Mon Jan  5 20:30:40 2026
</pre>
<p>Mon Jan 5 20:30:40 2026 <br/> 2026-01-05 20:30:40</p>
<dl> 
<dt>•</dt> 
<dd>timer &quot;S&quot;</dd>
</dl>
<p>Prints the time spent since last call to this macro. The printed value is the number of clock ticks, and so is dependent of your CPU.</p>
<p>Source:</p>

<pre>   &lt;timer/&gt;
   The number of clock ticks since the beginning of the parsing of
   this example by &amp;mp4h; is:
   &lt;timer/&gt;
</pre>
<p>Output:</p>

<pre>   user 23
   sys 23
</pre>
<p>The number of clock ticks since the beginning of the parsing of <br/> this example by <b>mp4h</b> is: <br/> user 23 <br/> sys 23</p>
<dl> 
<dt>•</dt> 
<dd>mp4h-l10n &quot;S&quot; <p>&quot;<i>name</i>=<i>value</i>&quot;</p> </dd>
</dl>
<p>Set locale-specific variables. By default, the portable &quot;C&quot; locale is selected. As locales have different names on different platforms, you must refer to your system documentation to find which values are adapted to your system.</p>
<dl> 
<dt>•</dt> 
<dd>mp4h-output-radix &quot;S&quot; <p>&quot;<i>number</i>&quot;</p> </dd>
</dl>
<p>Change the output format of floats by setting the number of digits after the decimal point. Default is to print numbers in the &quot;%6.f&quot; format.</p>
<p>Source:</p>

<pre>   &lt;add 1.2 3.4 /&gt;
   &lt;mp4h-output-radix 2 /&gt;
   &lt;add 1.2 3.4 /&gt;
</pre>
<p>Output:</p>

<pre>   4.600000
</pre>
<p>4.60</p> <h2>EXTERNAL PACKAGES</h2>
<p>It is possible to include external files with the &quot;include&quot; command. Files are first searched in current directory, then in directories specified on command-line with the &quot;-I&quot; option, next in directories listed in the &quot;MP4HLIB&quot; environment variable (it used to be &quot;MP4HPATH&quot; for versions prior to 1.3), and last under the compile-time location (&quot;/usr/local/lib/mp4h/1.3.1:/usr/local/share/mp4h&quot; by default).</p>
<p>Another way to include packages is with the &quot;use&quot; command. There are two differences between &quot;use&quot; and &quot;include&quot;: first, package name has no suffix; and more important, a package cannot be loaded more than once.</p> <h2>MACRO EXPANSION</h2>
<p>This part describes internal mechanism of macro expansion. It must be as precise and exhaustive as possible so contact me &quot;&lt;URL:mailto:barbier@linuxfr.org&gt;&quot; if you have any suggestion.</p> <h3>Basics</h3>
<p>Let us begin with some examples:</p>
<p>Source:</p>

<pre>   &lt;define-tag foo&gt;
   This is a simple tag
   &lt;/define-tag&gt;
   &lt;define-tag bar endtag=required&gt;
   This is a complex tag
   &lt;/define-tag&gt;
   &lt;foo/&gt;
   &lt;bar&gt;Body function&lt;/bar&gt;
</pre>
<p>Output:</p>

<pre>   This is a simple tag
   
   This is a complex tag
</pre>
<p>User defined macros may have attributes like HTML tags. To handle these attributes in replacement text, following conventions have been adopted (mostly derived from <b>Meta-HTML</b>):</p>
<ul> <li>Sequence %name is replaced by the command name.</li> <li>Attributes are numbered from 0. In replacement text, %0 is replaced by first argument, %1 by the 2nd, etc. As there is no limitation on the number of arguments, %20 is the 21st argument and not the third followed by the 0 letter. <p>Source:</p>  <pre>   &lt;define-tag href&gt;
   &lt;a href=&quot;%0&quot;&gt;%1&lt;/a&gt;
   &lt;/define-tag&gt;
   &lt;href http://www.gimp.org &quot;The Gimp&quot; /&gt;
    </pre> <p>Output:</p>  <pre>   &lt;a href=&quot;http://www.gimp.org&quot;&gt;The Gimp&lt;/a&gt;
    </pre> </li> <li>Sequence &quot;%#&quot; prints number of attributes.</li> <li>Sequence &quot;%%&quot; is replaced by &quot;%&quot;, which is useful in nested definitions. <p>Source:</p>  <pre>   &lt;define-tag outer&gt;;;;
   outer, # attributes: %#
   &lt;define-tag inner1&gt;;;;
   inner1, # attributes: %#;;;
   &lt;/define-tag&gt;;;;
   &lt;define-tag inner2&gt;;;;
   inner2, # attributes: %%#;;;
   &lt;/define-tag&gt;;;;
   &lt;inner1 %attributes and some others /&gt;
   &lt;inner2 %attributes and some others /&gt;
   &lt;/define-tag&gt;
   &lt;outer list attributes /&gt;
    </pre> <p>Output:</p>  <pre>   outer, # attributes: 2
   inner1, # attributes: 2
   inner2, # attributes: 5
    </pre> </li> <li>Sequence %attributes is replaced by the space separated list of attributes. <p>Source:</p>  <pre>   &lt;define-tag mail1&gt;
   &lt;set-var %attributes /&gt;
   &lt;get-var name /&gt;
   &lt;get-var mail /&gt;
   &lt;/define-tag&gt;
   &lt;set-var name=&quot;&quot; mail=&quot;&quot; /&gt;
   &lt;mail1 name=&quot;Dr. Foo&quot; mail=&quot;hello@foo.com&quot; /&gt;
    </pre> <p>Output:</p>  <pre>   Dr. Foo
   hello@foo.com
    </pre> </li> <li>Sequence %body is replaced by the body of a complex macro. <p>Source:</p>  <pre>   &lt;define-tag mail2 endtag=required whitespace=delete&gt;
   &lt;set-var %attributes /&gt;
   &lt;a href=&quot;mailto:&lt;get-var mail /&gt;&quot;&gt;%body&lt;/a&gt;
   &lt;/define-tag&gt;
   &lt;mail2 mail=&quot;hello@foo.com&quot;&gt;
   &lt;img src=&quot;photo.png&quot; alt=&quot;Dr. Foo&quot; border=0    /&gt;
   &lt;/mail2&gt;
    </pre> <p>Output:</p>  <pre>   &lt;a href=&quot;mailto:hello@foo.com&quot;&gt;
   &lt;img src=&quot;photo.png&quot; alt=&quot;Dr. Foo&quot; border=0      /&gt;
   &lt;/a&gt;
    </pre> </li> <li>The two forms above accept modifiers. When %Aattributes or %Abody is used, a newline separated list of attributes is printed. <p>Source:</p>  <pre>   &lt;define-tag show-attributes whitespace=delete&gt;
   &lt;set-var list=&quot;%Aattributes&quot; i=0 /&gt;
   &lt;foreach attr list&gt;
   &lt;group &quot;%&lt;get-var i /&gt;: &lt;get-var attr /&gt;&quot; /&gt;
   &lt;increment i /&gt;
   &lt;/foreach&gt;
   &lt;/define-tag&gt;
   &lt;show-attributes name=&quot;Dr. Foo&quot; mail=&quot;hello@foo.com&quot; /&gt;
    </pre> <p>Output:</p>  <pre>   %0: name=Dr. Foo%1: mail=hello@foo.com
    </pre> </li> <li>Another alternate form is obtained by replacing &quot;A&quot; by &quot;U&quot;, in which case text is replaced but will not be expanded. This does make sense only when macro has been defined with &quot;attributes=verbatim&quot;, otherwise attributes are expanded before replacement. <p>Source:</p>  <pre>   &lt;define-tag show1&gt;
   Before expansion: %Uattributes
   After expansion: %attributes
   &lt;/define-tag&gt;
   &lt;define-tag show2 attributes=verbatim&gt;
   Before expansion: %Uattributes
   After expansion: %attributes
   &lt;/define-tag&gt;
   &lt;define-tag bar&gt;and here %attributes&lt;/define-tag&gt;
   &lt;show1 &lt;bar we go /&gt; /&gt;
   &lt;show2 &lt;bar we go /&gt; /&gt;
    </pre> <p>Output:</p>  <pre>   Before expansion: and here we go
   After expansion: and here we go
   
   Before expansion: &lt;bar we go /&gt;
   After expansion: and here we go
    </pre> </li> <li>Modifiers &quot;A&quot; and &quot;U&quot; can be combined.</li>
</ul>
<p><b>Note:</b> Input expansion is completely different in <b>Meta-HTML</b> and in <b>mp4h</b>. With <b>Meta-HTML</b> it is sometimes necessary to use other constructs like %xbody and %qbody. In order to improve compatibity with <b>Meta-HTML</b>, these constructs are recognized and are interpreted like %body. Another feature provided for compatibility reason is the fact that for simple tags %body and %attributes are equivalent. These features are in the current <b>mp4h</b> version but may disappear in future releases.</p> <h3>Attributes</h3>
<p>Attributes are separated by spaces, tabulations or newlines, and each attribute must be a valid <b>mp4h</b> entity. For instance with the definitions above, &quot;&lt;bar&gt;&quot; can not be an attribute since it must be finished by &quot;&lt;/bar&gt;&quot;. But this is valid:</p>

<pre>   &lt;foo &lt;foo/&gt; /&gt;
</pre>
<p>or even</p>

<pre>   &lt;foo &lt;foo name=src url=ici /&gt; /&gt;
</pre>
<p>In these examples, the &quot;foo&quot; tag has only one argument.</p>
<p>Under certain circumstances it is necessary to group multiple statements into a single one. This can be done with double quotes or with the &quot;group&quot; primitive, e.g.</p>

<pre>   &lt;foo &quot;This is the 1st attribute&quot;
              &lt;group and the second /&gt; /&gt;
</pre>
<p><b>Note:</b> Unlike HTML single quotes can not replace doube quotes for this purpose.</p>
<p>If double quotes appear in an argument, they must be escaped by a backslash &quot;\&quot;.</p>
<p>Source:</p>

<pre>     &lt;set-var text=&quot;Text with double quotes \&quot; inside&quot; /&gt;
     &lt;get-var text /&gt;
</pre>
<p>Output:</p>

<pre>     Text with double quotes &quot; inside
</pre> <h3>Macro evaluation</h3>
<p>Macros are characterized by</p>
<ul> <li>name</li> <li>container status (simple or complex)</li> <li>if attributes are expanded or not</li> <li>function type (primitive or user defined macro)</li> <li>for primitives, address of corresponding code in memory and for user defined macros the replacement text</li>
</ul>
<p>Characters are read on input until a left angle bracket is found. Then macro name is read. After that attributes are read, verbatim or not depending on how this macro as been defined. And if this macro is complex, its body is read verbatim. When this is finished, some special sequences in replacement text are replaced (like %body, %attributes, %0, %1, etc.) and resulting text is put on input stack in order to be rescanned.</p>
<p><b>Note:</b> By default attributes are evaluated before any replacement.</p>
<p>Consider the following example, to change text in typewriter font:</p>
<p>&lt;define-tag text-tt endtag=required whitespace=delete&gt; <br/> &lt;tt&gt;%body&lt;/tt&gt; <br/> &lt;/define-tag&gt;</p>
<p>This definition has a major drawback:</p>
<p>Source:</p>

<pre>   &lt;text-tt&gt;This is an &lt;text-tt&gt;example&lt;/text-tt&gt;&lt;/text-tt&gt;
</pre>
<p>Output:</p>

<pre>   &lt;tt&gt;This is an &lt;tt&gt;example&lt;/tt&gt;&lt;/tt&gt;
</pre>
<p>We would like the inner tags be removed.</p>
<p>First idea is to use an auxiliary variable to know whether we still are inside such an environment:</p>
<p>&lt;set-var _text:tt=0 /&gt; <br/> &lt;define-tag text-tt endtag=required whitespace=delete&gt; <br/> &lt;increment _text:tt /&gt; <br/> &lt;ifeq &lt;get-var _text:tt /&gt; 1 &quot;&lt;tt*&gt;&quot; /&gt; <br/> %body <br/> &lt;ifeq &lt;get-var _text:tt /&gt; 1 &quot;&lt;/tt*&gt;&quot; /&gt; <br/> &lt;decrement _text:tt /&gt; <br/> &lt;/define-tag&gt;</p>
<p>(the presence of asterisks in HTML tags is explained in next section).</p>
<p>Source:</p>

<pre>   &lt;text-tt&gt;This is an &lt;text-tt&gt;example&lt;/text-tt&gt;&lt;/text-tt&gt;
</pre>
<p>Output:</p>

<pre>   &lt;tt&gt;This is an example&lt;/tt&gt;
</pre>
<p>But if we use simple tags, as in the example below, our definition does not seem to work. It is because attributes are expanded before they are put into replacement text.</p>
<p>Source:</p>

<pre>   &lt;define-tag opt&gt;&lt;text-tt&gt;%attributes&lt;/text-tt&gt;&lt;/define-tag&gt;
   &lt;opt &quot;This is an &lt;opt example /&gt;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;tt&gt;This is an &lt;tt&gt;example&lt;/tt&gt;&lt;/tt&gt;
</pre>
<p>If we want to prevent this problem we have to forbid attributes expansion with</p>
<p>Source:</p>

<pre>   &lt;define-tag opt attributes=verbatim&gt;;;;
   &lt;text-tt&gt;%attributes&lt;/text-tt&gt;;;;
   &lt;/define-tag&gt;
   &lt;opt &quot;This is an &lt;opt example /&gt;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>   &lt;tt&gt;This is an example&lt;/tt&gt;
</pre> <h3>Expansion flags</h3>
<p>When you want to embed some server-side scripting language in your pages, you face up some weird problems, like in</p>
<p>&lt;a href=&lt;%= $url %&gt;&gt;Hello&lt;/a&gt;</p>
<p>The question is how do <b>mp4h</b> know that this input has some extra delimiters? The answer is that <b>mp4h</b> should not try to handle some special delimiters, because it cannot handle all of them (there are ASP, ePerl, PHP,... and some of them are customizable). Now, remember that <b>mp4h</b> is a macro-processor, not an XML parser. So we must focus on macros,and format our input file so that it can be parsed without any problem. Previous example may be written</p>
<p>&lt;a href=&quot;&lt;%= $url %&gt;&quot;&gt;Hello&lt;/a&gt;</p>
<p>because quotes prevent inner right-angle bracket from closing the &quot;a&quot; tag.</p>
<p>Another common problem is when we need to print only a begin or an end tag alone. For instance it is very desirable to define its own headers and footers with</p>
<p>&lt;define-tag header&gt; <br/> &lt;html*&gt; <br/> &lt;head&gt; <br/> ... put here some information .... <br/> &lt;/head&gt; <br/> &lt;body* bgcolor=&quot;#ffffff&quot; text=&quot;#000000&quot;&gt; <br/> &lt;/define-tag&gt; <br/> &lt;define-tag footer&gt; <br/> &lt;/body*&gt; <br/> &lt;/html*&gt; <br/> &lt;/define-tag&gt;</p>
<p>Asterisks mark these tags as pseudo-simple tags, which means that they are complex HTML tags, but used as simple tags within <b>mp4h</b> because tags would not be well nested otherwise.</p>
<p>This asterisk is called ``trailing star'', it appears at the end of the tag name.</p>
<p>Sometimes HTML tags are not parsable, as in this javascript code:</p>

<pre>  ...
       document.write('&lt;*img src=&quot;foo.gif&quot;');
       if (text) document.write(' alt=&quot;'+text+'&quot;');
       document.write('&gt;');
     ...
</pre>
<p>The ``leading star'' is an asterisk between left-angle bracket and tag name, which prevents this tag from being parsed.</p>
<p>That said we can now understand what the &quot;--expansion&quot; flag is for. It controls how expansion is performed by mp4h. It is followed by an integer, which is a bit sum of the following values</p>
<dl> 
<dt><b>1</b> do not parse unknown tags.</dt> 
<dd>When set, HTML tags are not parsed. When unset, HTML tags are parsed, i.e. that attributes and/or body is collected.</dd> 
<dt><b>2</b> unknown tags are assumed being simple.</dt> 
<dd>When set, HTML tags are simple by default. When unset, HTML tags are complex by default, unless their attribute contain a trailing slash or a trailing star appear just after tag name (see below).</dd> 
<dt><b>4</b> trailing star in tag name do not make this tag simple.</dt> 
<dd>When set, trailing star in tag name has no special effect. When unset, it causes an HTML tag to be simple.</dd> 
<dt><b>8</b> an unmatched end tag closes all previous unmatched begin tags.</dt> 
<dd>When set, all missing end closing tags are automatically inserted. When unset, an unmatched end tag is discarded and interpreted as normal text, so processing goes on until matching and tag is found.</dd> 
<dt><b>16</b> interpret backslashes as printf.</dt> 
<dd>When set, backslashes before non special characters are removed. When unset, they are preserved.</dd> 
<dt><b>32</b> remove trailing slash in tag attributes.</dt> 
<dd>When set, remove trailing slash in tag attributes on output. When unset, they are preserved.</dd> 
<dt><b>64</b> do not remove trailing star in tag name.</dt> 
<dd>When set, trailing star after tag name are preserved on output. When unset, they are removed.</dd> 
<dt><b>128</b> do not remove leading star in tag name.</dt> 
<dd>When set, leading star before tag name are preserved on output. When unset, they are removed.</dd> 
<dt><b>256</b> do not add a space before trailing slash in tag attributes</dt> 
<dd>By default, a space is inserted before trailing slash in tag attributes. When set, this space is not prepended.</dd> 
<dt><b>1024</b> suppress warnings about bad nested tags.</dt> 
<dd>When set, warnings about bad nested tags are not displayed. When unset, they are printed on standard error.</dd> 
<dt><b>2048</b> suppress warnings about missing trailing slash.</dt> 
<dd>When set, warnings about missing trailing slash are not displayed. When unset, they are printed on standard error.</dd>
</dl>
<p>Run</p>

<pre>  mp4h -h
</pre>
<p>to find default value. Current value matches HTML syntax, and it will tend to zero when XHTML syntax becomes more familiar.</p> <h2>AUTHOR</h2>
<p>Denis Barbier &quot;&lt;URL:mailto:barbier@linuxfr.org&gt;&quot;</p>
<p>Mp4h has its own homepage &quot;&lt;URL:http://mp4h.tuxfamily.org/&gt;&quot;.</p> <h2>THANKS</h2>
<p>Sincere thanks to Brian J. Fox for writing <b>Meta-HTML</b> and Rene Seindal for maintaining this wonderful macro parser called GNU <b>m4</b>.</p>
