---
title: "UNIVERSAL::require(3)"
name: "universal-require"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-require/"
description: "UNIVERSAL::require – require() modules from a variable [deprecated]"
---

<p>UNIVERSAL::require – require() modules from a variable [deprecated]</p> <h2>SYNOPSIS</h2>
<pre><code>  # This only needs to be said once in your program.
  require UNIVERSAL::require;
  # Same as "require Some::Module"
  my $module = 'Some::Module';
  $module-&gt;require or die $@;
  # Same as "use Some::Module"
  BEGIN { $module-&gt;use or die $@ }</code></pre><h2>DESCRIPTION</h2>
<p>Before using this module, you should look at the alternatives, some of which are listed in SEE ALSO below.</p>
<p>This module provides a safe mechanism for loading a module at runtime, when you have the name of the module in a variable.</p>
<p>If you've ever had to do this...</p>

<pre>    eval &quot;require $module&quot;;
</pre>
<p>to get around the bareword caveats on <b>require()</b>, this module is for you. It creates a universal <b>require()</b> class method that will work with every Perl module and its secure. So instead of doing some arcane <b>eval()</b> work, you can do this:</p>

<pre>    $module-&gt;require;
</pre>
<p>It doesn't save you much typing, but it'll make a lot more sense to someone who's not a ninth level Perl acolyte.</p> <h2>Methods</h2>
<p><i>require</i></p>

<pre>  my $return_val = $module-&gt;require           or die $@;
  my $return_val = $module-&gt;require($version) or die $@;
</pre>
<p>This works exactly like Perl's require, except without the bareword restriction, and it doesn't die. Since <b>require()</b> is placed in the UNIVERSAL namespace, it will work on <b>any</b> module. You just have to use UNIVERSAL::require somewhere in your code.</p>
<p>Should the module require fail, or not be a high enough $version, it will simply return false and <b>not die</b>. The error will be in $@ as well as $UNIVERSAL::require::ERROR.</p>

<pre>    $module-&gt;require or die $@;
</pre>
<p><i>use</i></p>

<pre>    my $require_return = $module-&gt;use           or die $@;
    my $require_return = $module-&gt;use(@imports) or die $@;
</pre>
<p>Like &quot;UNIVERSAL::require&quot;, this allows you to &quot;use&quot; a $module without having to eval to work around the bareword requirement. It returns the same as require.</p>
<p>Should either the require or the import fail it will return false. The error will be in $@.</p>
<p>If possible, call this inside a BEGIN block to emulate a normal &quot;use&quot; as closely as possible.</p>

<pre>    BEGIN { $module-&gt;use }
</pre> <h2>SECURITY NOTES</h2>
<p>UNIVERSAL::require makes use of &quot;eval STRING&quot;. In previous versions of UNIVERSAL::require it was discovered that one could craft a class name which would result in code being executed. This hole has been closed. The only variables now exposed to &quot;eval STRING&quot; are the caller's package, filename and line which are not tainted.</p>
<p>UNIVERSAL::require is taint clean.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001, 2005 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p>
<p>Now maintained by Neil Bowers (NEILB).</p> <h2>SEE ALSO</h2>
<p>Module::Load provides functions for loading code, and importing functions. It's actively maintained.</p>
<p>Module::Runtime provides a number of usesful functions for require'ing and use'ing modules, and associated operations.</p>
<p>Mojo::Loader is a class loader and plugin framework. Module::Loader is a stand-alone module that was inspired by &quot;Mojo::Loader&quot;.</p>
<p>There are many other modules that may be of interest on CPAN. An old review of some of them can be read at &lt;https://neilb.org/reviews/module-loading.html&gt;.</p>
<p>&quot;require&quot; in perlfunc.</p>
