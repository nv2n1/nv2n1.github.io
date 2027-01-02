---
title: "SVN::Web::X(3)"
name: "svn-web-x"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-x/"
description: "SVN::Web::X – exceptions for SVN::Web"
---

<p>SVN::Web::X – exceptions for SVN::Web</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVN::Web::X;
  ...
  SVN::Web::X-&gt;throw(error =&gt; '(error message %1)',
                     vars =&gt; [$var_to_interpolate]);</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Web::X implements exceptions for SVN::Web. Derived from Exception::Class, It provides a simple mechanism for throwing exceptions, catching them, and ensuring that friendly, localised error messages are generated and sent to the user's browser.</p> <h2>USAGE IN SVN::Web ACTIONS</h2>
<p>If an SVN::Web action that you are writing needs to stop processing and raise an error, throw an SVN::Web::X exception.</p>
<p>throw() takes a hash with two mandatory keys.</p>
<dl> 
<dt>&quot;error&quot;</dt> 
<dd>A string describing the error. This string should be short, and key to a longer internationalised message. <p>This string may contain placeholders; %1, %2, %3, and so on. These will be replaced by the values of the variables passed in the &quot;vars&quot; key.</p> <p>By convention this string should be enclosed in parentheses, &quot;(&quot; and &quot;)&quot;. This helps make them stand out in the interface, if localised versions of the error message have not yet been written.</p> </dd> 
<dt>&quot;vars&quot;</dt> 
<dd>An array reference. The first entry in the array will replace the %1 placeholder in &quot;error&quot;, the second entry will replace the %2 placeholder, and so on. <p>If there are no placeholders then pass a reference to an empty array.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>A simple exception, with no placeholders.</h3>
<p>In the action:</p>

<pre>  sub run {
      ...
      if(! frob_repo()) {
          SVN::Web::X-&gt;throw(error =&gt; '(frob failed)',
                             vars  =&gt; []);
      }
      ...
  }
</pre>
<p>In the <i>en.po</i> file for the localised text.</p>

<pre>  msgid &quot;(frob failed)&quot;
  msgstr &quot;There was a problem trying to frob the repository.  This &quot;
  &quot;probably indicates a permissions problem.&quot;
</pre> <h3>An exception with placeholders</h3>
<p>In the action:</p>

<pre>  sub run {
      ...
      # $path is a repo path, $rev is a repo revision
      my $root = $fs-&gt;revision_root($rev);
      my $kind = $root-&gt;check_path($path);
      if($kind == $SVN::Node::none) {
          SVN::Web::X-&gt;throw(error =&gt; '(path %1 does not exist in rev %2)',
                             vars  =&gt; [$path, $rev]);
      }
  }
</pre>
<p>In the <i>en.po</i> file for the localised text.</p>

<pre>  msgid &quot;(path %1 does not exist in rev %2)&quot;
  msgstr &quot;The path &lt;tt&gt;%1&lt;/tt&gt; could not be found in the repository &quot;
  &quot;at revision %2.  This may be a typo in the path or the revision &quot;
  &quot;number.  SVN::Web should never normally generate a link like this. &quot;
  &quot;If you followed a link from SVN::Web (rather than from an e-mail,
  &quot;or similar) please report this as a bug.&quot;
</pre>
<p>As you can see, the localised text can be much friendlier and more informative to the user than the error message.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>Copyright 2012 by Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
