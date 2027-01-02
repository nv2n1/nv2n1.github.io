---
title: "Tickit::Console::Tab(3)"
name: "tickit-console-tab"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-console-tab/"
description: "\"Tickit::Console::Tab\" – represent a single tab on a \"Tickit::Console\""
---

<p>&quot;Tickit::Console::Tab&quot; – represent a single tab on a &quot;Tickit::Console&quot;</p> <h2>DESCRIPTION</h2>
<p>Objects in this class represent a single switchable tab within a Tickit::Console. They are not constructed directly, but instead are returned by the &quot;add_tab&quot; method of the underlying &quot;Tickit::Console&quot; object.</p> <h2>PARAMETERS</h2>
<p>The following extra parameters may be passed to the constructor, or via the &quot;add_tab&quot; method on the &quot;Tickit::Console&quot; object:</p>
<dl> 
<dt>timestamp_format =&gt; STRING or String::Tagged</dt> 
<dd>If defined, every line is prefixed with a timestamp built by applying the &quot;POSIX::strftime&quot; function to this string. If a String::Tagged instance is applied it will preserve all the formatting from it.</dd> 
<dt>datestamp_format =&gt; STRING or String::Tagged</dt> 
<dd>If defined, every time a line is added to the buffer, if it starts a new day since the previous message (because the format yields a different string), this message is added as well to the scroller.</dd> 
<dt>localtime =&gt; CODE</dt> 
<dd>If defined, provides an alternative function to &quot;CORE::localtime&quot; for converting an epoch value into a timestamp. For example, this may be set to  <pre>   sub { gmtime $_[0] }
    </pre> <p>to generate timestamps in UTC instead of using the local timezone.</p> </dd>
</dl> <h2>METHODS</h2> <h3>name</h3> <h3>set_name</h3>
<pre>   $name = $tab-&gt;name;
   $tab-&gt;set_name( $name );
</pre>
<p>Returns or sets the tab name text</p> <h3>append_line</h3>
<pre>   $tab-&gt;append_line( $string, %opts );
</pre>
<p>Appends a line of text to the tab. $string may either be a plain perl string, or an instance of String::Tagged containing formatting tags, as specified by Tickit::Widget::Scroller. Options will be passed to the Tickit::Widget::Scroller::Item::Line used to contain the string.</p>
<p>Also recognises the following options:</p>
<dl> 
<dt>time =&gt; NUM</dt> 
<dd>Overrides the epoch &quot;time()&quot; value used to generate a timestamp for this line</dd> 
<dt>timestamp_format =&gt; STRING or String::Tagged</dt> 
<dd>Overrides the stored format for generating a timestamp string.</dd> 
<dt>datestamp_format =&gt; STRING or String::Tagged</dt> 
<dd>Overrides the stored format for generating a datestamp string.</dd>
</dl> <h3>prepend_line</h3>
<pre>   $tab-&gt;prepend_line( $string, %opts );
</pre>
<p>As &quot;append_line&quot;, but prepends it at the beginning of the scroller.</p> <h3>bind_key</h3>
<pre>   $tab-&gt;bind_key( $key, $code );
</pre>
<p>Installs a callback to invoke if the given key is pressed while this tab has focus, overwriting any previous callback for the same key. The code block is invoked as</p>

<pre>   $result = $code-&gt;( $tab, $key );
</pre>
<p>If $code is missing or &quot;undef&quot;, any existing callback is removed.</p>
<p>This callback will be invoked before one defined on the console object itself, if present. If it returns a false value, then the one on the console will be invoked instead.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
