---
title: "HTML::Clean(3)"
name: "html-clean"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-clean/"
description: "HTML::Clean – Cleans up HTML code for web browsers, not humans"
---

<p>HTML::Clean – Cleans up HTML code for web browsers, not humans</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Clean;
  $h = HTML::Clean-&gt;new($filename); # or..
  $h = HTML::Clean-&gt;new($htmlcode);
  $h-&gt;compat();
  $h-&gt;strip();
  $data = $h-&gt;data();
  print $$data;</code></pre><h2>DESCRIPTION</h2>
<p>The HTML::Clean module encapsulates a number of common techniques for minimizing the size of HTML files. You can typically save between 10% and 50% of the size of a HTML file using these methods. It provides the following features:</p>
<dl> 
<dt>Remove unneeded whitespace (beginning of line, etc)</dt> 
 
<dt>Remove unneeded META elements.</dt> 
 
<dt>Remove HTML comments (except for styles, javascript and SSI)</dt> 
 
<dt>Replace tags with equivalent shorter tags (&lt;strong&gt; --&gt; &lt;b&gt;)</dt> 
 
<dt>etc.</dt> 

</dl>
<p>The entire process is configurable, so you can pick and choose what you want to clean.</p> <h2>THE HTML::Clean CLASS</h2> <h3>$h = HTML::Clean-&gt;new($dataorfile, [$level]);</h3>
<p>This creates a new HTML::Clean object. A Prerequisite for all other functions in this module.</p>
<p>The $dataorfile parameter supplies the input HTML, either a filename, or a reference to a scalar value holding the HTML, for example:</p>

<pre>  $h = HTML::Clean-&gt;new(&quot;/htdocs/index.html&quot;);
  $html = &quot;&lt;strong&gt;Hello!&lt;/strong&gt;&quot;;
  $h = HTML::Clean-&gt;new(\$html);
</pre>
<p>An optional 'level' parameter controls the level of optimization performed. Levels range from 1 to 9. Level 1 includes only simple fast optimizations. Level 9 includes all optimizations.</p> <h3>$h-&gt;initialize($dataorfile)</h3>
<p>This function allows you to reinitialize the HTML data used by the current object. This is useful if you are processing many files.</p>
<p>$dataorfile has the same usage as the new method.</p>
<p>Return 0 for an error, 1 for success.</p> <h3>$h-&gt;level([$level])</h3>
<p>Get/set the optimization level. $level is a number from 1 to 9.</p> <h3>$myref = $h-&gt;<b>data()</b></h3>
<p>Returns the current HTML data as a scalar reference.</p> <h3>strip(\%options);</h3>
<p>Removes excess space from HTML</p>
<p>You can control the optimizations used by specifying them in the %options hash reference.</p>
<p>The following options are recognized:</p>
<dl> 
<dt>boolean values (0 or 1 values)</dt> 
<dd> <pre>  whitespace    Remove excess whitespace
  shortertags   &lt;strong&gt; -&gt; &lt;b&gt;, etc..
  blink         No blink tags.
  contenttype   Remove default contenttype.
  comments      Remove excess comments.
  entities      &amp;quot; -&gt; &quot;, etc.
  dequote       remove quotes from tag parameters where possible.
  defcolor      recode colors in shorter form. (#ffffff -&gt; white, etc.)
  javascript    remove excess spaces and newlines in javascript code.
  htmldefaults  remove default values for some html tags
  lowercasetags translate all HTML tags to lowercase
    </pre> </dd> 
<dt>parameterized values</dt> 
<dd> <pre>  meta        Takes a space separated list of meta tags to remove,
              default &quot;GENERATOR FORMATTER&quot;
  emptytags   Takes a space separated list of tags to remove when there is no
              content between the start and end tag, like this: &lt;b&gt;&lt;/b&gt;.
              The default is 'b i font center'
    </pre> </dd>
</dl>
<p>Please note that if your HTML includes preformatted regions (this means, if it includes &lt;pre&gt;...&lt;/pre&gt;, we do not suggest removing whitespace, as it will alter the rendered defaults.</p>
<p>HTML::Clean will print out a warning if it finds a preformatted region and is requested to strip whitespace. In order to prevent this, specify that you don't want to strip whitespace - i.e.</p>

<pre>  $h-&gt;strip( {whitespace =&gt; 0} );
</pre> <h3><b>compat()</b></h3>
<p>This function improves the cross-platform compatibility of your HTML. Currently checks for the following problems:</p>
<dl> 
<dt>Insuring all IMG tags have ALT elements.</dt> 
 
<dt>Use of Arial, Futura, or Verdana as a font face.</dt> 
 
<dt>Positioning the &lt;TITLE&gt; tag immediately after the &lt;head&gt; tag.</dt> 

</dl> <h3><b>defrontpage()</b>;</h3>
<p>This function converts pages created with Microsoft Frontpage to something a Unix server will understand a bit better. This function currently does the following:</p>
<dl> 
<dt>Converts Frontpage 'hit counters' into a unix specific format.</dt> 
 
<dt>Removes some frontpage specific html comments</dt> 

</dl> <h2>SEE ALSO</h2> <h3>Modules</h3>
<p>FrontPage::Web, FrontPage::File</p> <h3>Web Sites</h3>
<dl> 
<dt>Distribution Site - http://people.itu.int/~lindner/</dt> 

</dl> <h2>AUTHORS and CO-AUTHORS</h2>
<p>Paul Lindner for the International Telecommunication Union (ITU)</p>
<p>Pavel Kuptsov &lt;admin@modernperl.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>The HTML::Strip module is Copyright (c) 1998,99 by the ITU, Geneva Switzerland. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
