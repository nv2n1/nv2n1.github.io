---
title: "HTML::Template::Compiled::Reference(3)"
name: "html-template-compiled-reference"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-reference/"
description: "HTML::Template::Compiled::Reference – A quick reference for HTML::Template::Compiled syntax"
---

<p>HTML::Template::Compiled::Reference – A quick reference for HTML::Template::Compiled syntax</p> <h2>TAGSTYLES</h2>
<pre>    &lt;TMPL_IF var&gt;&lt;TMPL_VAR foo&gt;&lt;/tmpl_if var&gt;
    &lt;!-- TMPL_IF var --&gt;&lt;!-- TMPL_VAR foo --&gt;&lt;!-- /tmpl_if var --&gt;
    &lt;%if var %&gt;&lt;%= foo %&gt;&lt;%/if var %&gt;
</pre>
<p>Optional tagstyle 'tt':</p>

<pre>    [%if var %][%= foo %][%/if var %]
</pre> <h2>ACCESSING VARIABLES</h2>
<pre>    &lt;%= _.foo %&gt;
    outputs foo in the cuurent position of the stash and is the same as
    &lt;%= foo %&gt;
    &lt;%= .config.url %&gt;
    goes to root of parameter stash; like $params-&gt;{config}-&gt;{url}
    &lt;%= ..foo %&gt;
    goes one level up in stash
    &lt;%= list[3].keyname.method %&gt;
    acts like: $stash-&gt;[3]-&gt;{keyname}-&gt;method
</pre> <h2>TAGS</h2>
<dl> 
<dt>VAR</dt> 
<dd> <pre>    &lt;%var foo%&gt; or &lt;%= foo%&gt;
    </pre> </dd> 
<dt>IF, IF_DEFINED, UNLESS, ELSIF, ELSE</dt> 
<dd>conditions like in Perl</dd> 
<dt>LOOP, WHILE, EACH</dt> 
<dd>for-loop and while-loop like in Perl.  <pre>    &lt;%loop cds%&gt;&lt;%= __counter__%&gt;. Title: &lt;%= _.title%&gt;&lt;%/loop cds%&gt;
    &lt;%loop cds join=&quot;, &quot; %&gt;&lt;%= _.title%&gt;&lt;%/loop cds%&gt;
    &lt;%while resultset.next%&gt;&lt;%= __counter__%&gt;. &lt;%= _.foo %&gt;&lt;%/while %&gt;
    &lt;%each hashref%&gt;&lt;%= __key__ %&gt;=&lt;%= __value__ %&gt;&lt;%/each %&gt; (sorted alphanumeric)
    &lt;%each hashref sort=alpha %&gt;&lt;%= __key__ %&gt;=&lt;%= __value__ %&gt;&lt;%/each %&gt; (sorted alphanumeric)
    &lt;%each hashref sort=num %&gt;&lt;%= __key__ %&gt;=&lt;%= __value__ %&gt;&lt;%/each %&gt; (sorted numeric)
    &lt;%each hashref sort=0 %&gt;&lt;%= __key__ %&gt;=&lt;%= __value__ %&gt;&lt;%/each %&gt; (not sorted)
    </pre> </dd> 
<dt>WITH</dt> 
<dd> <pre>    &lt;%with cds[0].artist.fanclub%&gt;&lt;%= _.address%&gt;&lt;%= _.homepage%&gt;&lt;%/with %&gt;
    </pre> </dd> 
<dt>INCLUDE, INCLUDE_VAR</dt> 
<dd> <pre>    &lt;%include template.htc%&gt;
    &lt;%include_var param_with_template_name%&gt;
    </pre> </dd> 
<dt>COMMENT, VERBATIM, NOPARSE</dt> 
<dd> <pre>    &lt;%comment explanation %&gt;
    This will not appear in the rendered template.
    blah blah...
    &lt;%/comment explanation %&gt;
    </pre> </dd> 
<dt>SWITCH, CASE</dt> 
<dd> <pre>    &lt;%switch .config.language%&gt;
    &lt;%case de%&gt;Hallo
    &lt;%case es%&gt;Hola
    &lt;%case en,default%&gt;Hello
    &lt;%/switch .config.language%&gt;
    </pre> </dd> 
<dt>PERL</dt> 
<dd>See section Perl in HTML::Template::Compiled</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>Each attribute can be written as</p>

<pre>    attribute=foo
    attribute=&quot;some thing&quot;
    attribute='some &quot;thing&quot;'
</pre>
<dl> 
<dt>NAME</dt> 
<dd>You can omit the 'name=' here.  <pre>    &lt;%if var%&gt;var&lt;%elsif name=var2%&gt;var4&lt;%/if%&gt;
    </pre> <p>Can be used in all tags.</p> </dd> 
<dt>ESCAPE</dt> 
<dd> <pre>    &lt;%= message escape=html %&gt;
    &lt;%= params escape=url %&gt;
    &lt;%= params escape=js %&gt;
    &lt;%= some_var escape=dump|html%&gt;
    </pre> <p>Can be used in &quot;VAR&quot;-tags.</p> </dd> 
<dt>DEFAULT</dt> 
<dd> <pre>    &lt;%= this.var.might_be_undef default=&quot;my fault&quot; %&gt;
    </pre> <p>Can be used in &quot;VAR&quot;-tags.</p> </dd> 
<dt>ALIAS</dt> 
<dd> <pre>    &lt;%loop cds alias=&quot;cd&quot; %&gt;&lt;%= $cd.title %&gt;&lt;%/loop cds %&gt;
    </pre> <p>Can be used in &quot;LOOP&quot; and &quot;WHILE&quot;. Works like &quot;SET_VAR&quot; and is short for</p>  <pre>    &lt;%loop cds %&gt;&lt;%set_var cd value=_ %&gt;&lt;%= cd.title %&gt;&lt;%/loop cds %&gt;
    </pre> <p>Useful for nested loops.</p> </dd> 
<dt>SET_VAR</dt> 
<dd> <pre>    &lt;%set_var myvar value=.another.var %&gt;
    &lt;%set_var myvar2 expr=&quot;60 * 60 * 24&quot; %&gt;
    </pre> <p>This creates a variable similar to a package var with <b>local()</b> in perl.</p> </dd> 
<dt>USE_VARS</dt> 
<dd> <pre>    &lt;!-- recognize myvar and myvar2 as variables not parameter stash --&gt;
    &lt;%use_vars myvar,myvar2 %&gt;
    myvar: &lt;%= myvar %&gt;
    </pre> </dd> 
<dt>JOIN</dt> 
<dd> <pre>    &lt;%loop cds join=&quot;, &quot; %&gt;&lt;%= _.title%&gt;&lt;%/loop cds%&gt;
    </pre> <p>can be used in &quot;LOOP&quot;</p> </dd> 
<dt>BREAK</dt> 
<dd> <pre>    &lt;%loop cds break=&quot;3&quot; %&gt;
    &lt;%= _.title%&gt;&lt;%if __break__ %&gt;\n&lt;/%if %&gt;
    &lt;%/loop cds%&gt;
    </pre> <p>Sets &quot;__break__&quot; to 1 every xth loop. Can be used in &quot;LOOP&quot;, &quot;WHILE&quot; and &quot;EACH&quot;</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>(loop)_context_vars</dt> 
<dd> <pre>    &lt;%= __index__         %&gt; the current loop index starting at 0
    &lt;%= __counter__       %&gt; the current loop index starting at 1
    &lt;%= __first__         %&gt; true if first iteration
    &lt;%= __last__          %&gt; true if last iteration
    &lt;%= __odd__           %&gt; true if __counter__ is odd
    &lt;%= __inner__         %&gt; true if not last or first iteration
    &lt;%= __key__           %&gt; the key of an EACH iteration
    &lt;%= __value__         %&gt; the value of an EACH iteration
    &lt;%= __break__         %&gt; see L&lt;&quot;BREAK&quot;&gt; above
    &lt;%= __filename__      %&gt; filename of current template (since 0.91_001)
    &lt;%= __filenameshort__ %&gt; short filename of current template (since 0.91_001)
    </pre> </dd>
</dl>
