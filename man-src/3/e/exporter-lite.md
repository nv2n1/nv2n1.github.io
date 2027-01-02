---
title: "Exporter::Lite(3)"
name: "exporter-lite"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-lite/"
description: "Exporter::Lite – lightweight exporting of functions and variables"
---

<p>Exporter::Lite – lightweight exporting of functions and variables</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Exporter::Lite;
  our @EXPORT    = qw($This That);      # default exports
  our @EXPORT_OK = qw(@Left %Right);    # optional exports</code></pre><p>Then in code using the module:</p><pre><code>  use Foo;
  # $This and &amp;That are imported here</code></pre><p>You have to explicitly ask for optional exports:</p><pre><code> use Foo qw/ @Left %Right /;</code></pre><h2>DESCRIPTION</h2>
<p>Exporter::Lite is an alternative to Exporter, intended to provide a lightweight subset of the most commonly-used functionality. It supports &quot;import()&quot;, @EXPORT and @EXPORT_OK and not a whole lot else.</p>
<p>Exporter::Lite simply exports its <b>import()</b> function into your namespace. This might be called a &quot;mix-in&quot; or a &quot;role&quot;.</p>
<p>When &quot;Exporter::Lite&quot; was written, if you wanted to use &quot;Exporter&quot; you had to write something like this:</p>

<pre> use Exporter;
 our @ISA = qw/ Exporter /;
</pre>
<p>&quot;Exporter::Lite&quot; saved you from writing that second line. But since before 2010 you've been able to write:</p>

<pre> use Exporter qw/ import /;
</pre>
<p>Which imports the &quot;import&quot; function into your namespace from &quot;Exporter&quot;. As a result, I would recommend that you use &quot;Exporter&quot; now, as it's a core module (shipped with Perl).</p>
<p>To make sure you get a version of &quot;Exporter&quot; that supports the above usage, specify a minimum version when you &quot;use&quot; it:</p>

<pre> use Exporter 5.57 qw/ import /;
</pre> <h3>Back to &quot;Exporter::Lite&quot;</h3>
<p>Setting up a module to export its variables and functions is simple:</p>

<pre>    package My::Module;
    use Exporter::Lite;
    our @EXPORT = qw($Foo bar);
</pre>
<p>Functions and variables listed in the @EXPORT package variable are automatically exported if you use the module and don't explicitly list any imports. Now, when you &quot;use My::Module&quot;, $Foo and &quot;bar()&quot; will show up.</p>
<p>Optional exports are listed in the @EXPORT_OK package variable:</p>

<pre>    package My::Module;
    use Exporter::Lite;
    our @EXPORT_OK = qw($Foo bar);
</pre>
<p>When My::Module is used, $Foo and &quot;bar()&quot; will <i>not</i> show up, unless you explicitly ask for them:</p>

<pre>    use My::Module qw($Foo bar);
</pre>
<p>Note that when you specify one or more functions or variables to import, then you must also explicitly list any of the default symbols you want to use. So if you have an exporting module:</p>

<pre>    package Games;
    our @EXPORT    = qw/ pacman defender  /;
    our @EXPORT_OK = qw/ galaga centipede /;
</pre>
<p>Then if you want to use both &quot;pacman&quot; and &quot;galaga&quot;, then you'd write:</p>

<pre>    use Games qw/ pacman galaga /;
</pre> <h2>Methods</h2>
<p>Export::Lite has one public method, <b>import()</b>, which is called automatically when your modules is <b>use()</b>'d.</p>
<p>In normal usage you don't have to worry about this at all.</p>
<dl> 
<dt><b>import</b></dt> 
<dd> <pre>  Some::Module-&gt;import;
  Some::Module-&gt;import(@symbols);
    </pre> <p>Works just like &quot;Exporter::import()&quot; excepting it only honors @Some::Module::EXPORT and @Some::Module::EXPORT_OK.</p> <p>The given @symbols are exported to the current package provided they are in @Some::Module::EXPORT or @Some::Module::EXPORT_OK. Otherwise an exception is thrown (ie. the program dies).</p> <p>If @symbols is not given, everything in @Some::Module::EXPORT is exported.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>'&quot;%s&quot; is not exported by the %s module'</dt> 
<dd>Attempted to import a symbol which is not in @EXPORT or @EXPORT_OK.</dd> 
<dt>'Can\'t export symbol: %s'</dt> 
<dd>Attempted to import a symbol of an unknown type (ie. the leading $@% salad wasn't recognized).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Exporter is the grandaddy of all Exporter modules, and bundled with Perl itself, unlike the rest of the modules listed here.</p>
<p>Attribute::Exporter defines attributes which you use to mark which subs and variables you want to export, and how.</p>
<p>Exporter::Simple also uses attributes to control the export of functions and variables from your module.</p>
<p>Const::Exporter makes it easy to create a module that exports constants.</p>
<p>Constant::Exporter is another module that makes it easy to create modules that define and export constants.</p>
<p>Sub::Exporter is a &quot;sophisticated exporter for custom-built routines&quot;; it lets you provide generators that can be used to customise what gets imported when someone uses your module.</p>
<p>Exporter::Tiny provides the same features as Sub::Exporter, but relying only on core dependencies.</p>
<p>Exporter::Shiny is a shortcut for Exporter::Tiny that provides a more concise notation for providing optional exports.</p>
<p>Exporter::Declare provides syntactic sugar to make the export status of your functions part of their declaration. Kind of.</p>
<p>AppConfig::Exporter lets you export part of an AppConfig-based configuration.</p>
<p>Exporter::Lexical lets you export lexical subs from your module.</p>
<p>Constant::Export::Lazy lets you write a module that exports function-style constants, which are instantiated lazily.</p>
<p>Exporter::Auto will export everything from your module that it thinks is a public function (name doesn't start with an underscore).</p>
<p>Class::Exporter lets you export class methods as regular subroutines.</p>
<p>Xporter is like Exporter, but with persistent defaults and auto-ISA.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Exporter-Lite&gt;</p> <h2>AUTHORS</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
