---
title: "HTML::Display(3)"
name: "html-display"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display/"
description: "HTML::Display – display HTML locally in a browser"
---

<p>HTML::Display – display HTML locally in a browser</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use HTML::Display;
  # guess the best value from $ENV{PERL_HTML_DISPLAY_CLASS}
  # or $ENV{PERL_HTML_DISPLAY_COMMAND}
  # or the operating system, in that order
  my $browser = HTML::Display-&gt;new();
  warn "# Displaying HTML using " . ref $browser;
  my $location = "http://www.google.com/";
  $browser-&gt;display(html =&gt; $html, location =&gt; $location);
  # Or, for a one-off job :
  display("&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;");</code></pre><h2>DESCRIPTION</h2>
<p>This module abstracts the task of displaying HTML to the user. The displaying is done by launching a browser and navigating it to either a temporary file with the HTML stored in it, or, if possible, by pushing the HTML directly into the browser window.</p>
<p>The module tries to automagically select the &quot;correct&quot; browser, but if it dosen't find a good browser, you can modify the behaviour by setting some environment variables :</p>

<pre>  PERL_HTML_DISPLAY_CLASS
</pre>
<p>If HTML::Display already provides a class for the browser you want to use, setting &quot;PERL_HTML_DISPLAY_CLASS&quot; to the name of the class will make HTML::Display use that class instead of what it detects.</p>

<pre>  PERL_HTML_DISPLAY_COMMAND
</pre>
<p>If there is no specialized class yet, but your browser can be controlled via the command line, then setting &quot;PERL_HTML_DISPLAY_COMMAND&quot; to the string to navigate to the URL will make HTML::Display use a &quot;system()&quot; call to the string. A %s in the value will be replaced with the name of the temporary file containing the HTML to display.</p> <h3>%HTML::Display::os_default</h3>
<p>The hash %HTML::Display::os_default contains pairs of class names for the different operating systems and routines that test whether this script is currently running under it. If you you want to dynamically add a new class or replace a class (or the rule), modify %os_default :</p>

<pre>  # Install class for MagicOS
  $HTML::Display::os_default{&quot;HTML::Display::MagicOS&quot;}
    = sub { $^O =~ qr/magic/i };
</pre> <h3>__PACKAGE__-&gt;new %ARGS</h3> <h3>$browser-&gt;display( %ARGS )</h3>
<p>Will display the HTML. The following arguments are valid :</p>

<pre>  base     =&gt; Base to which all relative links will be resolved
  html     =&gt; Scalar containing the HTML to be displayed
  file     =&gt; Scalar containing the name of the file to be displayed
                                                This file will possibly be copied into a temporary file!
  location    (synonymous to base)
</pre>
<p>If only one argument is passed, then it is taken as if</p>

<pre>  html =&gt; $_[0]
</pre>
<p>was passed.</p> <h2>EXPORTS</h2>
<p>The subroutine &quot;display&quot; is exported by default</p> <h2>COMMAND LINE USAGE</h2>
<p>Display some HTML to the user :</p>

<pre>  perl -MHTML::Display -e &quot;display '&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world&lt;/body&gt;&lt;/html&gt;'&quot;
</pre>
<p>Display a web page to the user :</p>

<pre>  perl -MLWP::Simple -MHTML::Display -e &quot;display get 'http://www.google.com'&quot;
</pre>
<p>Display the same page with the images also working :</p>

<pre>  perl -MLWP::Simple -MHTML::Display -e &quot;display html =&gt; get('http://www.google.com'),
                                                 location =&gt; 'http://www.google.com'&quot;
</pre> <h2>AUTHOR</h2>
<p>Copyright (c) 2004-2007 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
