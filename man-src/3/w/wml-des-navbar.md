---
title: "wml::des::navbar(3)"
name: "wml-des-navbar"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-des-navbar/"
description: "wml::des::navbar – Navigation Bar"
---

<p>wml::des::navbar – Navigation Bar</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::des::navbar
 #   explicitly write javascript code now
 &lt;navbar:jsfuncs&gt;
 #   define a navigation bar
 &lt;navbar:define name=&lt;name&gt; [&lt;options&gt;]&gt;
     &lt;navbar:header&gt;...&lt;/navbar:header&gt;
     &lt;navbar:footer&gt;...&lt;/navbar:footer&gt;
     &lt;navbar:prolog [&lt;options&gt;]&gt;...&lt;/navbar:prolog&gt;
     &lt;navbar:epilog [&lt;options&gt;]&gt;...&lt;/navbar:epilog&gt;
     &lt;navbar:button id=&lt;id1&gt; txt=... [&lt;options&gt;]&gt;
          :
     &lt;navbar:button id=&lt;idN&gt; txt=... [&lt;options&gt;]&gt;
     &lt;navbar:filter&gt;...&lt;/navbar:filter&gt;
 &lt;/navbar:define&gt;
 #   debug the internal structure
 &lt;navbar:debug name=&lt;name&gt;&gt;
 #   render the navigation bar
 &lt;navbar:render name=&lt;name&gt; [options]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file defines a complex navigation bar container tag named &quot;&lt;navbar:define&gt;&quot;. It can be used to define navigation bars of any optical style by specifying its parts in general and individually and letting the &quot;&lt;navbar:render&gt;&quot; tag create the complete particular HTML code. Creating a navigation bar is a two step process. First you define it according to this grammar:</p>

<pre>   navbar   ::= HEADER{0,1}
                PROLOG{0,3} BUTTON{1,N} EPILOG{0,3}
                FOOTER{0,1}
                FILTER{0,1}
   HEADER   ::= navbar:header
   PROLOG   ::= navbar:prolog (type=N)
              | navbar:prolog (type=S)
              | navbar:prolog (type=SS)
   BUTTON   ::= navbar:button
   EPILOG   ::= navbar:epilog (type=N)
              | navbar:epilog (type=S)
              | navbar:epilog (type=SS)
   FOOTER   ::= navbar:footer
   FILTER   ::= navbar:filter
</pre>
<p>or in other words: navigation bar consists of an optional header and footer, up to three different (according to &quot;type&quot;) prologs and epilogs for the navigation buttons and at least one actual navigation button. Additionally a filter can be applied. The &quot;navbar:XXXX&quot; names in the above grammar directly correspond to the existing tags you have to use.</p>
<p>After you have defined such a navigation bar (which is usually done inside an include file) you can create the corresponding HTML markup code by placing &quot;&lt;navbar:render&gt;&quot; at the point where this markup code should occur. This tag can be used more then once when you want (for instance inside a page header <i>and</i> its footer or once with graphics and once with the &quot;txtonly&quot; attribute for the textual version, etc.).</p>
<p>Always notice that &quot;&lt;navbar:render&gt;&quot; has no internal built-in knowledge of your navigation bar except its structure according to the above grammar. So, you only receive nice results when you define a nice grammar instance with the available &quot;navbar:XXXX&quot; tags. The &quot;&lt;navbar:render&gt;&quot; tag is not there to create nice things you usually couldn't do yourself. It is there to avoid the nasty compilation of one million prologs and epilogs for each button where each of these consists of similar HTML code. So, &quot;&lt;navbar:render&gt;&quot; is your workhorse, the intelligence is yours.</p>
<p>But how do we actually get navigation bars? Haven't we forgot something which is essential to navigation bars? Yes, we have. Navigation bars feature is that we can define them at one point for the underlaying hyperlink structure and use them at any point inside this structure while the hyperlinks are automatically aligned for the current location. But this feature the core of WML already provides through its adjustable path variables. So, this include file is useless without this feature. Or in other words: You really have to define some root-variable of your structure in a <i>.wmlrc</i> file and then use this variable when defining the hyperlinks inside the &quot;&lt;navbar:button&gt;&quot;'s &quot;url&quot; attribute. Never forget this point!</p>
<p>For complete examples see under &quot;EXAMPLES&quot; below.</p> <h2>OPTIONS</h2> <h3><b>Options of </b><b>&quot;&lt;navbar:define&gt;&quot;</b><b>:</b></h3>
<p>This defines the navigation bar.</p>
<dl> 
<dt>name=<i>STR</i></dt> 
<dd>This sets the name of the navigation bar which is used both for internal data respresentation and for referencing in &quot;&lt;navbar:debug&gt;&quot; and &quot;&lt;navbar:render&gt;&quot;. Always use this attribute (or you risk other navigation bars to be overwritten) and always use a unique name here when using more then one navigation bar.</dd> 
<dt>imgstar=<i>SPEC</i></dt> 
<dd>This contains a colon-separated list of three strings. They are used for substitution of asterisks in the &quot;&lt;navbar:button&gt;&quot;'s &quot;img&quot; attribute when this attribute only contains one image filename and this filename contains an asterisk. In other words: this single image filename is expanded to a colon-separated list of three image filenames while for each filename the asterisk is substituted with the corresponding string from the &quot;imgstar&quot; attribute. <p>Example:</p>  <pre>  &lt;navbar:define imgstar=std:sel:ovr ...&gt;
    ...
    &lt;navbar:button img=button-1-*.gif ...&gt;
    &lt;navbar:button img=button-2-*.gif ...&gt;
    ...
  &lt;/navbar:define&gt;
    </pre> <p>This is equivalent to the following:</p>  <pre>  &lt;navbar:define ...&gt;
    ...
    &lt;navbar:button img=button-1-std.gif:button-1-sel.gif:button-1-ovr.gif ...&gt;
    &lt;navbar:button img=button-2-std.gif:button-2-sel.gif:button-2-ovr.gif ...&gt;
    ...
  &lt;/navbar:define&gt;
    </pre> </dd> 
<dt>imgbase=<i>PATH</i></dt> 
<dd>Defines a common image base directory, i.e. all non-absolute pathnames in &quot;&lt;navbar:button&gt;&quot;'s &quot;img&quot; attributes are prefixed with <i>PATH</i>. Per default there is no such prefix.</dd> 
<dt>urlbase=<i>PATH</i></dt> 
<dd>Defines a common navigation base directory, i.e. all non-absolute pathnames in &quot;&lt;navbar:button&gt;&quot;'s &quot;url&quot; attributes are prefixed with <i>PATH</i>. Per default there is no such prefix. Is is useful that <i>PATH</i> itself contains an WML adjustable path variable.</dd> 
<dt>target=<i>STR</i></dt> 
<dd>The target frame or window to which all hyperlinks are per default redirected to. This can be overwritten by the &quot;target&quot; attribute of &quot;&lt;navbar:button&gt;&quot;.</dd>
</dl> <h3><b>Options of </b><b>&quot;&lt;navbar:header&gt;&quot;</b><b>:</b></h3>
<p>This defines the global header for the navigation bar. Currently there are no attributes used.</p> <h3><b>Options of </b><b>&quot;&lt;navbar:footer&gt;&quot;</b><b>:</b></h3>
<p>This defines the global footer for the navigation bar. Currently there are no attributes used.</p> <h3><b>Options of </b><b>&quot;&lt;navbar:prolog&gt;&quot;</b><b>:</b></h3>
<p>This defines the prolog of &quot;&lt;navbar:button&gt;&quot;s, i.e. the local header for each navigation button.</p>
<dl> 
<dt>pos=<i>SPEC</i></dt> 
<dd>This sets the button position where to apply this prolog, i.e. the number of the button starting with the number 1. Use this to apply a special prolog to a particular button only. The default is &quot;any&quot; for <i>SPEC</i> which means: apply this prolog to any button as long as there is no specially defined one for it. There are three important special values for <i>SPEC</i>: &quot;first&quot; (=1), &quot;last&quot; (=number of used &quot;&lt;navbar:button&gt;&quot;'s) and &quot;next&quot; which applies to the next button only.</dd> 
<dt>type=<i>SPEC</i></dt> 
<dd>This sets the type of application of this button. There are three possible values for <i>SPEC</i>: ``&quot;N&quot;'' (normal: used for buttons in normal state), ``&quot;S&quot;'' (selected: used for selected buttons) and ``&quot;SS&quot;'' (sub-selected: used for selected buttons but level is deeper). <p>This type is triggered by the &quot;select=<i>ID</i>&quot; and &quot;subselected&quot; attributes of &quot;&lt;navbar:render&gt;&quot;.</p> </dd>
</dl> <h3><b>Options of </b><b>&quot;&lt;navbar:epilog&gt;&quot;</b><b>:</b></h3>
<p>This defines the epilog of &quot;&lt;navbar:button&gt;&quot;s, i.e. the local footer for each navigation button. The available attributes or the same as for &quot;&lt;navbar:prolog&gt;&quot;.</p> <h3><b>Options of </b><b>&quot;&lt;navbar:button&gt;&quot;</b><b>:</b></h3>
<p>This defines a particular navigation button, i.e. a text or image surrounded by a hyperlink plus a few special features like status bar hints and a rollover effect for images.</p>
<dl> 
<dt>id=<i>STR</i></dt> 
<dd>The identification string for this button. This has to be a unique identifier which later is used with &quot;&lt;navbar:render&gt;&quot;'s &quot;select&quot; attribute to mark this button as selected.</dd> 
<dt>alias=<i>STR</i></dt> 
<dd>The former &quot;id&quot; attribute has to be unique. This tag allows you to group buttons as if they had the same &quot;id&quot; attribute.</dd> 
<dt>txt=<i>STR</i></dt> 
<dd>The textual representation of the button which is displayed. When no &quot;alt&quot; attribute is specified, it defaults to the value of this &quot;txt&quot; attribute.</dd> 
<dt>alt=<i>STR</i></dt> 
<dd>The &quot;alt&quot; attribute for the created &quot;&lt;img&gt;&quot; tags. When images are not displayed this is used instead by most browsers. If images are displayed this is ignored by most browsers. It defaults to the value of the &quot;txt&quot; attribute.</dd> 
<dt>img=<i>SPEC</i></dt> 
<dd>The image(s) to display for this button. This can be a single image file or a colon-separated list of three images. The first one is the normal button, the second one is the selected button variant and the third one is the variant which is displayed when the mouse is over the button (but only if the button is not a selected one).</dd> 
<dt>hint=<i>STR</i></dt> 
<dd>The text displayed in the browsers status bar when the mouse is over the button.</dd> 
<dt>url=<i>PATH</i></dt> 
<dd>The hyperlink URL which is activated when the button is pressed. There are three special URLs: &quot;#UP#&quot;, &quot;#PREV#&quot; and &quot;#NEXT#&quot;, which refer to the node one level up, the previous or the next node.</dd> 
<dt>target=<i>STR</i></dt> 
<dd>A target frame or window where the hyperlink is redirected to.</dd> 
<dt>menu=<i>STR</i></dt> 
<dd>The name of a navigation bar to insert at this point.</dd> 
<dt>:a:<i>ATTR</i>=<i>STR</i> :img:<i>ATTR</i>=<i>STR</i></dt> 
<dd>The ``<i>ATTR</i>=<i>STR</i>'' pairs are passed along to the desired HTML tags. It is also possible to add a prefix to tag name to select only normal (&quot;.N&quot;), selected (&quot;.S&quot;) or subselected (&quot;.SS&quot;) buttons.</dd>
</dl> <h3><b>Options of </b><b>&quot;&lt;navbar:debug&gt;&quot;</b><b>:</b></h3>
<p>Use this tag while developing your navigation bar definition. It dumps the internal structure of this definition.</p>
<dl> 
<dt>name=<i>STR</i></dt> 
<dd>The name of the navigation bar to dump. See the corresponding &quot;name&quot; attribute of &quot;&lt;navbar:define&gt;&quot;.</dd>
</dl> <h3><b>Options of </b><b>&quot;&lt;navbar:render&gt;&quot;</b><b>:</b></h3>
<dl> 
<dt>name=<i>STR</i></dt> 
<dd>The name of the navigation bar definition to use when rendering.</dd> 
<dt>select=<i>ID</i></dt> 
<dd>Select a particular button as selected.</dd> 
<dt>subselected</dt> 
<dd>Marks the selected button as a subselected one, i.e. the current page for which the button is selected is deeper than the original page for which this button stands.</dd> 
<dt>txtcol_select=<i>#rrggbb</i></dt> 
<dd>This is a hack because of the HTML rendering of typical browsers on anchors. You have to use this attribute when you want to create textual navigations bars with specific colors, this can not be performed with prologs and epilogs when defining navbars.</dd> 
<dt>txtcol_normal=<i>#rrggbb</i></dt> 
<dd>This is the corresponding tag to &quot;txtcol_select&quot; because we want to have a homogen configuration style.</dd> 
<dt>menumode=<i>inner|outer</i></dt> 
<dd>With <b>menumode=inner</b> (default), a selected sub-menu is inserted before epilog of current entry, otherwise it is put after.</dd> 
<dt>txtonly</dt> 
<dd>Forces the rendering to ignore all defined images.</dd> 
<dt>nohints</dt> 
<dd>Do not create Javascript hints for navigation buttons.</dd> 
<dt>:a:<i>ATTR</i>=<i>STR</i> :img:<i>ATTR</i>=<i>STR</i></dt> 
<dd>The ``<i>ATTR</i>=<i>STR</i>'' pairs are passed along to all the desired HTML tags found in this navbar. It is also possible to add a prefix to tag name to select only normal (&quot;.N&quot;), selected (&quot;.S&quot;) or subselected (&quot;.SS&quot;) buttons. For instance with  <pre>   &lt;navbar:render name=main :img:class=nav
      :a.N:class=nav-n :a.S:class=nav-s :a.SS:class=nav-ss /&gt;
    </pre> <p>attribute ``class=&quot;nav&quot;'' is added to all images, ``class=&quot;nav-s&quot;'' is added to anchor when button is selected (this is a dummy example, since when button is selected, there is no such anchor), ``class=&quot;nav-ss&quot;'' is added when button is subselected, and normal links have ``class=&quot;nav-n&quot;''.</p> </dd>
</dl> <h3><b>Options of </b><b>&quot;&lt;navbar:filter&gt;&quot;</b><b>:</b></h3>
<p>This defines the body of a Perl filtering function which can be used to post-process the generated HTML markup code before it is written out. Currently there are no attributes used.</p>
<p>When no &quot;&lt;navbar:filter&gt;&quot; tag is specified, no such filtering occurs. When</p>

<pre>  &lt;navbar:filter&gt; BODY &lt;/navbar:filter&gt;
</pre>
<p>is specified, internally an anonymous Perl function is created and the HTML markup code is filtered through this function as follows:</p>

<pre>  $func = sub { BODY };
  $markup_code = &amp;{$func}($markup_code, $CFG, $select);
</pre>
<p>where $CFG is the internal configuration structure as seen with &quot;&lt;navbar:debug&gt;&quot; and $markup_code is a literal string holding the HTML markup code. In other words, when you want to apply a filter, you have to do it with the following skeleton:</p>

<pre>  &lt;navbar:filter&gt;
      my ($mcode, $CFG, $select) = @_;
      ...
      return $mcode;
  &lt;/navbar:filter&gt;
</pre> <h3><b>Options of </b><b>&quot;&lt;navbar:jsfuncs&gt;&quot;</b><b>:</b></h3>
<p>This prints Javascript functions used for rollover effects on images. This macro discards itself after first invocation so that definitions are printed only once. It is automatically called by &quot;&lt;navbar:render&gt;&quot;, so it could looks useless. But if you consider</p>

<pre>  &lt;en&gt;&lt;navbar:render name=main&gt;&lt;/en&gt;
  &lt;fr&gt;&lt;navbar:render name=main&gt;&lt;/fr&gt;
</pre>
<p>javascript code only appears in English version. The correct solution is to put this tag outside of any slice:</p>

<pre>  &lt;navbar:jsfuncs&gt;
  &lt;en&gt;&lt;navbar:render name=main&gt;&lt;/en&gt;
  &lt;fr&gt;&lt;navbar:render name=main&gt;&lt;/fr&gt;
</pre> <h2>EXAMPLES</h2> <h3>Classic Navigation bar</h3>
<p>File: nb.inc</p>

<pre>  &lt;navbar:define name=test
          imgbase=&quot;img/&quot; urlbase=&quot;$(ROOT)&quot;
          txtcol_normal=&quot;#000000&quot; txtcol_select=&quot;#ffffff&quot;&gt;
    &lt;navbar:header&gt;
      &lt;table cellspacing=1 cellpadding=2 border=0&gt;
      &lt;tr&gt;
    &lt;/navbar:header&gt;
    &lt;navbar:prolog&gt;        &lt;td bgcolor=&quot;#cccccc&quot;&gt; &lt;/navbar:prolog&gt;
    &lt;navbar:prolog type=S&gt; &lt;td bgcolor=&quot;#cc3333&quot;&gt; &lt;/navbar:prolog&gt;
    &lt;navbar:button id=foo txt=&quot;Foo&quot; url=&quot;foo.html&quot; hint=&quot;The Foo Page&quot;&gt;
    &lt;navbar:button id=bar txt=&quot;Bar&quot; url=&quot;bar.html&quot; hint=&quot;The Bar Page&quot;&gt;
    &lt;navbar:button id=baz txt=&quot;Baz&quot; url=&quot;baz.html&quot; hint=&quot;The Baz Page&quot;&gt;
    &lt;navbar:epilog&gt; &lt;/td&gt; &lt;/navbar:epilog&gt;
    &lt;navbar:footer&gt;
      &lt;/tr&gt;
      &lt;/table&gt;
    &lt;/navbar:footer&gt;
  &lt;/navbar:define&gt;
  &lt;navbar:render name=$(name) select=$(select)&gt;
</pre>
<p>File: .wmlrc</p>

<pre>  -DROOT~.
  -I.
</pre>
<p>File: foo.wml</p>

<pre>  #use wml::std::page
  #use wml::des::navbar
  &lt;page indent=2&gt;
  #include &quot;nb.inc&quot; name=test select=foo
  &lt;h1&gt;The Foo Page&lt;/h1&gt;
  &lt;p&gt;
  Foo...
</pre>
<p>File: bar.wml</p>

<pre>  #use wml::std::page
  #use wml::des::navbar
  &lt;page indent=2&gt;
  #include &quot;nb.inc&quot; name=test select=bar
  &lt;h1&gt;The Bar Page&lt;/h1&gt;
  &lt;p&gt;
  Bar...
</pre> <h3>Nested Navigation bar</h3>
<p>File: nb.inc</p>

<pre>  &lt;navbar:define
          name=test imgbase=&quot;img/&quot;
          txtcol_normal=&quot;#000000&quot; txtcol_select=&quot;#ffffff&quot;&gt;
    &lt;navbar:header&gt;
      &lt;ul&gt;
    &lt;/navbar:header&gt;
    &lt;navbar:prolog&gt;&lt;li&gt;&lt;/navbar:prolog&gt;
    &lt;navbar:button id=foo txt=&quot;Foo&quot; url=&quot;foo.html&quot;&gt;
    &lt;navbar:button id=bar txt=&quot;Bar&quot; url=&quot;bar.html&quot; menu=&quot;nb-bar&quot;&gt;
    &lt;navbar:footer&gt;
      &lt;/ul&gt;
    &lt;/navbar:footer&gt;
  &lt;/navbar:define&gt;
  &lt;navbar:define name=&quot;nb-bar&quot;&gt;
    &lt;navbar:header&gt;
      &lt;ul&gt;
    &lt;/navbar:header&gt;
    &lt;navbar:prolog&gt;&lt;li&gt;&lt;/navbar:prolog&gt;
    &lt;navbar:button txt=&quot;First bar item&quot;&gt;
    &lt;navbar:button txt=&quot;Second bar item&quot;&gt;
    &lt;navbar:footer&gt;
      &lt;/ul&gt;
    &lt;/navbar:footer&gt;
  &lt;/navbar:define&gt;
  &lt;navbar:render name=test select=$(select)&gt;
</pre>
<p>File: foo.wml</p>

<pre>  #use wml::std::page
  #use wml::des::navbar
  &lt;page indent=2&gt;
  #include 'nb.inc' select=foo
  &lt;h1&gt;The Foo Page&lt;/h1&gt;
  &lt;p&gt;
  Foo...
</pre>
<p>File: bar.wml</p>

<pre>  #use wml::std::page
  #use wml::des::navbar
  &lt;page indent=2&gt;
  #include 'nb.inc' select=bar
  &lt;h1&gt;The Bar Page&lt;/h1&gt;
  &lt;p&gt;
  Bar...
</pre> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml</b>(1)</p>
