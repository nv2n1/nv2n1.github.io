---
title: "HTML::Template::Plugin::Dot(3)"
name: "html-template-plugin-dot"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-plugin-dot/"
description: "HTML::Template::Plugin::Dot – Add Magic Dot notation to HTML::Template"
---

<p>HTML::Template::Plugin::Dot – Add Magic Dot notation to HTML::Template</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Template::Pluggable;
  use HTML::Template::Plugin::Dot;
  my $t = HTML::Template::Pluggable-&gt;new(...);</code></pre><p>Now you can use chained accessor calls and nested hashrefs as params, and access them with a dot notation. You can even pass arguments to the methods.</p><p>For example, in your code:</p><pre><code>  $t-&gt;param( my_complex_struct =&gt; $struct );</code></pre><p>And then in your template you can reference specific values in the structure:</p><pre><code>  my_complex_struct.key.obj.accessor('hash')
  my_complex_struct.other_key</code></pre><h2>DESCRIPTION</h2>
<p>By adding support for this dot notation to HTML::Template, the programmers' job of sending data to the template is easier, and designers have easier access to more data to display in the template, without learning any more tag syntax.</p> <h3>EXAMPLES</h3> <h3>Class::DBI integration</h3>
<p>Class::DBI accessors can be used in the template. If the accessor is never called in the template, that data doesn't have to be loaded.</p>
<p>In the code:</p>

<pre>  $t-&gt;param ( my_row =&gt; $class_dbi_obj );
</pre>
<p>In the template:</p>

<pre>  my_row.last_name
</pre>
<p>This extends to related objects or inflated columns (commonly used for date fields). Here's an example with a date column that's inflated into a DateTime object:</p>

<pre>  my_row.my_date.mdy('/')
  my_row.my_date.strftime('%D')
</pre>
<p>Of course, if date formatting strings look scary to the designer, you can keep them in the application, or even a database layer to insure consistency in all presentations. (Note: for the latter example to work correctly, you should set the option &quot;case_sensitive&quot; to a true value.)</p>
<p>Here's an example with related objects. Suppose you have a Customer object, that has_a BillingAddress object attached to it. Then you could say something like this:</p>

<pre>  &lt;tmpl_if customer.billing_address&gt;
    &lt;tmpl_var customer.billing_address.street&gt;
    &lt;tmpl_var customer.billing_address.city&gt;
    ...
  &lt;/tmpl_if&gt;
</pre> <h3>More complex uses</h3>
<p>The dot notation allows you to pass arguments to method calls (as in the &quot;my_date.dmy('/')&quot; example above). In fact, you can pass other objects in the template as well, and this enables more complex usage. Imagine we had a (fictional) Formatter object which could perform some basic string formatting functions. This could be used in e.g. currencies, or dates.</p>
<p>In your code:</p>

<pre>  $t-&gt;param( Formatter =&gt; Formatter-&gt;new,
             order     =&gt; $order_obj     );
</pre>
<p>In your template:</p>

<pre>  Amount: &lt;tmpl_var Formatter.format_currency('US',order.total_amount)&gt;
</pre>
<p>(hint: see Number::Format)</p>
<p>This even extends to references to plain tmpl_vars in your template:</p>

<pre>  $t-&gt;param( Formatter =&gt; Formatter-&gt;new,
             plain     =&gt; 'Jane'         );
  &lt;tmpl_var Formatter.reverse(plain)&gt; is
  &lt;tmpl_var plain&gt; backwards
</pre>
<p>Note: for &quot;nested&quot; parameters to work correctly, you should supply both params at the same time:</p>

<pre>  # for this template snippet,
  &lt;tmpl_var o1.m1(o2.m2)&gt;
  # this works
  $t-&gt;param( o1 =&gt; $o1, o2 =&gt; $o2);
  
  # but this doesn't
  $t-&gt;param( o1 =&gt; $o1 );
  $t-&gt;param( o2 =&gt; $o2 );
  # and neither would swapping the two lines.
  # if your template has another, separate reference to the inner param,
  &lt;tmpl_var o2.m2&gt;
  &lt;tmpl_var o1.m1(o2.m2)&gt;
  
  # then it works, provided you specify o2 before o1
  $t-&gt;param( o2 =&gt; $o2 );
  $t-&gt;param( o1 =&gt; $o1 );
</pre> <h3>TMPL_LOOPs</h3>
<p>As of version 0.94, the dot notation is also supported on TMPL_LOOP tags (but see the &quot;LIMITATIONS&quot; section).</p>
<p>Given an object method (or a hash key) that returns an array or a reference to an array, we will unwrap that array for use in the loop. Individual array elements are mapped to a hash &quot;{ 'this' =&gt; $elt }&quot;, so that you can refer to them in TMPL_VARs as &quot;this.something&quot;.</p>
<p>An example might help. Let's use the canonical Class::DBI example for our data. Suppose you have an $artist object, which has_many CDs. You can now pass just the $artist object, and handle the loops in the template:</p>

<pre>  $t-&gt;param( artist =&gt; $artist );
</pre>
<p>The template:</p>

<pre>  &lt;tmpl_var artist.name&gt; has released these albums:
  &lt;tmpl_loop artist.cds&gt;
    &lt;tmpl_var this.title&gt; - &lt;tmpl_var this.year&gt;
  &lt;/tmpl_loop&gt;
</pre>
<p>As you can see, each element from the artist.<b>cds()</b> array is called &quot;this&quot; by default. You can supply your own name by appending ': name' like this:</p>

<pre>  &lt;tmpl_loop artist.cds:cd&gt;
    &lt;tmpl_var cd.title&gt;
    ...
</pre>
<p>That's not the end of it! You can even nest these loops, displaying the Tracks for each CD like so:</p>

<pre>  &lt;tmpl_loop artist.cds:cd&gt;
    &lt;tmpl_var cd.title&gt;
    &lt;tmpl_loop cd.tracks:track&gt;
      - &lt;tmpl_var track.title&gt; ( &lt;tmpl_var track.tracktime&gt; )
    &lt;/tmpl_loop&gt;
  &lt;/tmpl_loop&gt;
</pre> <h3>LIMITATIONS</h3>
<ul> <li>Casing of parameter names <p>Casing of parameter names follows the option &quot;case_sensitive&quot; of HTML::Template. If you do not use that option, all parameter names are converted to lower case. I suggest turning this option on to avoid confusion.</p> </li> <li>Quotes and spaces <p>Because of the way HTML::Template parses parameter names (which follows the rules of HTML attributes), you have to be careful when your expressions contain spaces or quote characters. You can say &quot;&lt;tmpl_var something.without.spaces&gt;&quot;, but not &quot;&lt;tmpl_var something with spaces&gt;&quot;. You can use single or double quotes around your entire expression, and then use the other one inside: &quot;&lt;tmpl_var name=&quot;some.method('with arguments')&quot;&gt;&quot; This is the recommended way to write your expressions.</p> <p>(Note: within expressions, the characters in &quot;[`'&quot;]&quot; are recognised as quote characters. So if you need to pass literal quotes to a method, you could do it like this: &quot;&lt;tmpl_var name='some.method(`need a &quot; here`)'&gt;&quot;. )</p> </li>
</ul> <h3>PERFORMANCE</h3>
<p>No attempt to even measure performance has been made. For now the focus is on usability and stability. If you carry out benchmarks, or have suggestions for performance improvements, be sure to let us know!</p> <h2>CONTRIBUTING</h2>
<p>Patches, questions and feedback are welcome. This project is managed using the darcs source control system ( http://www.darcs.net/ ). A public darcs archive is here: http://cgiapp.erlbaum.net/darcs_hive/ht-pluggable/</p> <h2>AUTHORS</h2>
<p>Mark Stosberg, &lt;mark@summersault.com&gt;; Rhesa Rozendaal, &lt;rhesa@cpan.org&gt;</p> <h2>Copyright &amp; License</h2>
<pre> Parts copyright 2006 Mark Stosberg
 Parts copyright 2006 Rhesa Rozendaal
</pre>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
