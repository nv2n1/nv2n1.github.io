---
title: "Template::Plugin::XML::Style(3)"
name: "template-plugin-xml-style"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-style/"
description: "Template::Plugin::XML::Style – Simple XML stylesheet transfomations"
---

<p>Template::Plugin::XML::Style – Simple XML stylesheet transfomations</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE xmlstyle 
           table = { 
               attributes = { 
                   border      = 0
                   cellpadding = 4
                   cellspacing = 1
               }
           }
    %]
    [% FILTER xmlstyle %]
    &lt;table&gt;
    &lt;tr&gt;
      &lt;td&gt;Foo&lt;/td&gt; &lt;td&gt;Bar&lt;/td&gt; &lt;td&gt;Baz&lt;/td&gt;
    &lt;/tr&gt;
    &lt;/table&gt;
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin defines a filter for performing simple stylesheet based transformations of XML text.</p>
<p>Named parameters are used to define those XML elements which require transformation. These may be specified with the USE directive when the plugin is loaded and/or with the FILTER directive when the plugin is used.</p>
<p>This example shows how the default attributes &quot;border=&quot;0&quot;&quot; and &quot;cellpadding=&quot;4&quot;&quot; can be added to &lt;table&gt; elements.</p>

<pre>    [% USE xmlstyle 
           table = { 
               attributes = { 
                   border      = 0
                   cellpadding = 4
               }
           }
    %]
    [% FILTER xmlstyle %]
    &lt;table&gt;
       ...
    &lt;/table&gt;
    [% END %]
</pre>
<p>This produces the output:</p>

<pre>    &lt;table border=&quot;0&quot; cellpadding=&quot;4&quot;&gt;
       ...
    &lt;/table&gt;
</pre>
<p>Parameters specified within the USE directive are applied automatically each time the &quot;xmlstyle&quot; FILTER is used. Additional parameters passed to the FILTER directive apply for only that block.</p>

<pre>    [% USE xmlstyle 
           table = { 
               attributes = { 
                   border      = 0
                   cellpadding = 4
               }
           }
    %]
    [% FILTER xmlstyle
           tr = {
               attributes = {
                   valign=&quot;top&quot;
               }
           }
    %]
    &lt;table&gt;
       &lt;tr&gt;
         ...
       &lt;/tr&gt;
    &lt;/table&gt;
    [% END %]
</pre>
<p>Of course, you may prefer to define your stylesheet structures once and simply reference them by name. Passing a hash reference of named parameters is just the same as specifying the named parameters as far as the Template Toolkit is concerned.</p>

<pre>    [% style_one = {
          table = { ... }
          tr    = { ... }
       }
       style_two = {
          table = { ... }
          td    = { ... }
       }
       style_three = {
          th = { ... }
          tv = { ... }
       }
    %]
    [% USE xmlstyle style_one %]
    [% FILTER xmlstyle style_two %]
       # style_one and style_two applied here 
    [% END %]
      
    [% FILTER xmlstyle style_three %]
       # style_one and style_three applied here 
    [% END %]
</pre>
<p>Any attributes defined within the source tags will override those specified in the style sheet.</p>

<pre>    [% USE xmlstyle 
           div = { attributes = { align = 'left' } } 
    %]
    [% FILTER xmlstyle %]
    &lt;div&gt;foo&lt;/div&gt;
    &lt;div align=&quot;right&quot;&gt;bar&lt;/div&gt;
    [% END %]
</pre>
<p>The output produced is:</p>

<pre>    &lt;div align=&quot;left&quot;&gt;foo&lt;/div&gt;
    &lt;div align=&quot;right&quot;&gt;bar&lt;/div&gt;
</pre>
<p>The filter can also be used to change the element from one type to another.</p>

<pre>    [% FILTER xmlstyle 
              th = { 
                  element = 'td'
                  attributes = { bgcolor='red' }
              }
    %]
    &lt;tr&gt;
      &lt;th&gt;Heading&lt;/th&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td&gt;Value&lt;/td&gt;
    &lt;/tr&gt;
    [% END %]
</pre>
<p>The output here is as follows. Notice how the end tag &quot;&lt;/th&gt;&quot; is changed to &quot;&lt;/td&gt;&quot; as well as the start tag.</p>

<pre>    &lt;tr&gt;
      &lt;td bgcolor=&quot;red&quot;&gt;Heading&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td&gt;Value&lt;/td&gt;
    &lt;/tr&gt;
</pre>
<p>You can also define text to be added immediately before or after the start or end tags. For example:</p>

<pre>    [% FILTER xmlstyle 
              table = {
                  pre_start = '&lt;div align=&quot;center&quot;&gt;'
                  post_end  = '&lt;/div&gt;'
              }
              th = { 
                  element    = 'td'
                  attributes = { bgcolor='red' }
                  post_start = '&lt;b&gt;'
                  pre_end    = '&lt;/b&gt;'
              }
    %]
    &lt;table&gt;
    &lt;tr&gt;
      &lt;th&gt;Heading&lt;/th&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td&gt;Value&lt;/td&gt;
    &lt;/tr&gt;
    &lt;/table&gt;
    [% END %]
</pre>
<p>The output produced is:</p>

<pre>    &lt;div align=&quot;center&quot;&gt;
    &lt;table&gt;
    &lt;tr&gt;
      &lt;td bgcolor=&quot;red&quot;&gt;&lt;b&gt;Heading&lt;/b&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td&gt;Value&lt;/td&gt;
    &lt;/tr&gt;
    &lt;/table&gt;
    &lt;/div&gt;
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2006 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
