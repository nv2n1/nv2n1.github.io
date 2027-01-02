---
title: "Petal::Deprecated(3)"
name: "petal-deprecated"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal-deprecated/"
description: "Petal::Deprecated – Documents Petal's deprecated syntax."
---

<p>Petal::Deprecated – Documents Petal's deprecated syntax.</p> <h2>IMPORTANT NOTE</h2>
<p>This is an article, not a module.</p>
<p>From version 2.00 onwards Petal *requires* that you use well-formed XML. This is because Petal now uses MKDoc::XML::TreeBuilder rather than HTML::TreeBuilder and XML::Parser.</p>
<p>In particular, this version of Petal *CAN* break backwards compatibility if you were using Petal's HTML mode will non well formed XHTML.</p>
<p>If you still want to use broken XHTML, you can Petal 2.00 in conjunction with Petal::Parser::HTB which has been created for this purpose.</p> <h2>INLINE VARIABLES SYNTAX</h2>
<pre>    &lt;!--? This is a template comment.
          It will not appear in the output --&gt;
    &lt;html xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;&gt;
      &lt;body&gt;
        This is the variable 'my_var' : ${my_var}.
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>And if &quot;my_var&quot; contained <i>Hello World</i>, Petal would have outputted:</p>

<pre>    &lt;html&gt;
      &lt;body&gt;
        This is the variable 'my_var' : Hello World.
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>Now let's say that &quot;my_var&quot; is a hash reference as follows:</p>

<pre>    $VAR1 = { hello_world =&gt; 'Hello, World' }
</pre>
<p>To output the same result, you would write:</p>

<pre>    This is the variable 'my_var' : ${my_var/hello_world}.
</pre> <h2>SETTING PETAL OPTIONS AS GLOBALS</h2>
<p>If you want to use an option throughout your entire program and don't want to have to pass it to the constructor each time, you can set them globally. They will then act as defaults unless you override them in the constructor.</p>

<pre>  $Petal::BASE_DIR           (use base_dir option)
  $Petal::INPUT              (use input option)
  $Petal::OUTPUT             (use output option)
  $Petal::TAINT              (use taint option)
  $Petal::ERROR_ON_UNDEF_VAR (use error_on_undef_var option)
  $Petal::DISK_CACHE         (use disk_cache option)
  $Petal::MEMORY_CACHE       (use memory_cache option)
  $Petal::MAX_INCLUDES       (use max_includes option)
  $Petal::LANGUAGE           (use default_language option)
  $Petal::DEBUG_DUMP         (use debug_dump option)
    # $Petal::ENCODE_CHARSET     (use encode_charset option) -- _DEPRECATED_
  $Petal::DECODE_CHARSET     (use decode_charset option)
</pre> <h2>TAL DIRECTIVES ALIASES</h2>
<p>On top of all that, for people who are lazy at typing the following aliases are provided (although I would recommend sticking to the defaults):</p>

<pre>  * tal:define     - tal:def, tal:set
  * tal:condition  - tal:if
  * tal:repeat     - tal:for, tal:loop, tal:foreach
  * tal:attributes - tal:att, tal:attr, tal:atts
  * tal:content    - tal:inner
  * tal:replace    - tal:outer
</pre>
<p>TRAP:</p>
<p>Don't forget that the default prefix is &quot;petal:&quot; NOT &quot;tal:&quot;, until you set the petal namespace in your HTML or XML document as follows:</p>

<pre>    &lt;html xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;&gt;
</pre> <h2>XINCLUDES</h2>
<p>Let's say that your base directory is &quot;/templates&quot;, and you're editing &quot;/templates/hello/index.html&quot;.</p>
<p>From there you want to include &quot;/templates/includes/header.html&quot;</p> <h3>general syntax</h3>
<p>You can use a subset of the XInclude syntax as follows:</p>

<pre>  &lt;body xmlns:xi=&quot;http://www.w3.org/2001/XInclude&quot;&gt;
    &lt;xi:include href=&quot;/includes/header.html&quot; /&gt;
  &lt;/body&gt;
</pre>
<p>For backwards compatibility reasons, you can omit the first slash, i.e.</p>

<pre>  &lt;xi:include href=&quot;includes/header.html&quot; /&gt;
</pre> <h3>relative paths</h3>
<p>If you'd rather use a path which is relative to the template itself rather than the base directory, you can do it but the path MUST start with a dot, i.e.</p>

<pre>  &lt;xi:include href=&quot;../includes/header.html&quot; /&gt;
  &lt;xi:include href=&quot;./subdirectory/foo.xml&quot; /&gt;
</pre>
<p>etc.</p> <h3>limitations</h3>
<p>The &quot;href&quot; parameter does not support URIs, no other tag than &quot;xi:include&quot; is supported, and no other directive than the &quot;href&quot; parameter is supported at the moment.</p>
<p>Also note that contrarily to the XInclude specification Petal DOES allow recursive includes up to $Petal::MAX_INCLUDES. This behavior is very useful when templating structures which fit well recursive processing such as trees, nested lists, etc.</p>
<p>You can ONLY use the following Petal directives with Xinclude tags:</p>

<pre>  * on-error
  * define
  * condition
  * repeat
</pre>
<p>&quot;replace&quot;, &quot;content&quot;, &quot;omit-tag&quot; and &quot;attributes&quot; are NOT supported in conjunction with XIncludes.</p> <h2>UGLY SYNTAX</h2>
<p>For certain things which are not doable using TAL you can use what I call the UGLY SYNTAX. The UGLY SYNTAX is UGLY, but it can be handy in some cases.</p>
<p>For example consider that you have a list of strings:</p>

<pre>    $my_var = [ 'Foo', 'Bar', 'Baz' ];
    $template-&gt;process (my_var =&gt; $my_var, buz =&gt; $buz);
</pre>
<p>And you want to display:</p>

<pre>  &lt;title&gt;Hello : Foo : Bar : Baz&lt;/title&gt;
</pre>
<p>Which is not doable with TAL without making the XHTML invalid. With the UGLY SYNTAX you can do:</p>

<pre>    &lt;title&gt;Hello&lt;?for name=&quot;string my_var&quot;?&gt; : &lt;?var name=&quot;string&quot;?&gt;&lt;?end?&gt;&lt;/title&gt;
</pre>
<p>Of course you can freely mix the UGLY SYNTAX with other Petal syntaxes. So:</p>

<pre>    &lt;title&gt;&lt;?for name=&quot;string my_var&quot;?&gt; $string &lt;?end?&gt;&lt;/title&gt;
</pre>
<p>Mind you, if you've managed to read the doc this far I must confess that writing:</p>

<pre>    &lt;h1&gt;$string&lt;/h1&gt;
</pre>
<p>instead of:</p>

<pre>    &lt;h1 tal:replace=&quot;string&quot;&gt;Dummy&lt;/h1&gt;
</pre>
<p>is UGLY too. I would recommend to stick with TAL wherever you can. But let's not disgress too much.</p> <h3>variables</h3>
<p>Abstract</p>

<pre>  &lt;?var name=&quot;EXPRESSION&quot;?&gt;
</pre>
<p>Example</p>

<pre>  &lt;title&gt;&lt;?var name=&quot;document/title&quot;?&gt;&lt;/title&gt;
</pre>
<p>Why?</p>
<p>Because if you don't have things which are replaced by real values in your template, it's probably a static page, not a template... :)</p> <h3>if / else constructs</h3>
<p>Usual stuff:</p>

<pre>  &lt;?if name=&quot;user/is_birthay&quot;?&gt;
    Happy Birthday, $user/real_name!
  &lt;?else?&gt;
    What?! It's not your birthday?
    A very merry unbirthday to you! 
  &lt;?end?&gt;
</pre>
<p>You can use &quot;condition&quot; instead of &quot;if&quot;, and indeed you can use modifiers:</p>

<pre>  &lt;?condition name=&quot;false:user/is_birthay&quot;?&gt;
    What?! It's not your birthday?
    A very merry unbirthday to you! 
  &lt;?else?&gt;
    Happy Birthday, $user/real_name!
  &lt;?end?&gt;
</pre>
<p>Not much else to say!</p> <h3>loops</h3>
<p>Use either &quot;for&quot;, &quot;foreach&quot;, &quot;loop&quot; or &quot;repeat&quot;. They're all the same thing, which one you use is a matter of taste. Again no surprise:</p>

<pre>  &lt;h1&gt;Listing of user logins&lt;/h1&gt;
  &lt;ul&gt;
    &lt;?repeat name=&quot;user system/list_users&quot;?&gt;
      &lt;li&gt;&lt;?var name=&quot;user/login&quot;?&gt; :
          &lt;?var name=&quot;user/real_name&quot;?&gt;&lt;/li&gt;
    &lt;?end?&gt;
  &lt;/ul&gt;
</pre>
<p>Variables are scoped inside loops so you don't risk to erase an existing &quot;user&quot; variable which would be outside the loop. The template engine also provides the following variables for you inside the loop:</p>

<pre>  &lt;?repeat name=&quot;foo bar&quot;?&gt;
    &lt;?var name=&quot;repeat/index&quot;?&gt;  - iteration number, starting at 0
    &lt;?var name=&quot;repeat/number&quot;?&gt; - iteration number, starting at 1
    &lt;?var name=&quot;repeat/start&quot;?&gt;  - is it the first iteration?
    &lt;?var name=&quot;repeat/end&quot;?&gt;    - is it the last iteration?
    &lt;?var name=&quot;repeat/inner&quot;?&gt;  - is it not the first and not the last iteration?
    &lt;?var name=&quot;repeat/even&quot;?&gt;   - is the count even?
    &lt;?var name=&quot;repeat/odd&quot;?&gt;    - is the count odd?
  &lt;?end?&gt;
</pre>
<p>Again these variables are scoped, you can safely nest loops, ifs etc... as much as you like and everything should be fine.</p> <h3>Includes</h3>
<pre>  &lt;?include file=&quot;include.xml&quot;?&gt;
</pre>
<p>It will include the file 'include.xml', using the current @Petal::BASE_DIR directory list.</p>
<p>If you want use XML::Parser to include files, you should make sure that the included files are valid XML themselves... FYI XML::Parser chokes on this:</p>

<pre>    &lt;p&gt;foo&lt;/p&gt;
    &lt;p&gt;bar&lt;/p&gt;
</pre>
<p>But this works:</p>

<pre>    &lt;div&gt;
      &lt;p&gt;foo&lt;/p&gt;
      &lt;p&gt;bar&lt;/p&gt;
    &lt;/div&gt;
</pre>
<p>(Having only one top element is part of the XML spec).</p>
