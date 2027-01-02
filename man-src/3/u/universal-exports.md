---
title: "UNIVERSAL::exports(3)"
name: "universal-exports"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-exports/"
description: "UNIVERSAL::exports – Lightweight, universal exporting of variables"
---

<p>UNIVERSAL::exports – Lightweight, universal exporting of variables</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use UNIVERSAL::exports;
  # Just like Exporter.
  @EXPORT       = qw($This &amp;That);
  @EXPORT_OK    = qw(@Left %Right);
  # Meanwhile, in another piece of code!
  package Bar;
  use Foo;  # exports $This and &amp;That.</code></pre><h2>DESCRIPTION</h2>
<p>This is an alternative to Exporter intended to provide a universal, lightweight subset of its functionality. It uses Exporter::Lite, so look there for details.</p>
<p>Additionally, exports() is provided to find out what symbols a module exports.</p>
<p>UNIVERSAL::exports places its methods in the UNIVERSAL namespace, so there is no need to subclass from it.</p> <h2>Methods</h2>
<p>UNIVERSAL::exports has two public methods, <b>import()</b> derived from Exporter::Lite, and <b>exports()</b>.</p>
<dl> 
<dt><b>import</b></dt> 
<dd> <pre>  Some::Module-&gt;import;
  Some::Module-&gt;import(@symbols);
    </pre> <p>This is Exporter::Lite's <b>import()</b> method. Look in Exporter::Lite for details.</p> </dd> 
<dt><b>exports</b></dt> 
<dd> <pre>  @exported_symbols = Some::Module-&gt;exports;
  Some::Module-&gt;exports($symbol);
    </pre> <p>Reports what symbols are exported by Some::Module. With no arguments, it simply returns a list of all exportable symbols. Otherwise, it reports if it will export a given $symbol.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>'&quot;%s&quot; is not exported by the %s module'</dt> 
<dd>Attempted to import a symbol which is not in @EXPORT or @EXPORT_OK.</dd> 
<dt>'Can\'t export symbol: %s'</dt> 
<dd>Attempted to import a symbol of an unknown type (ie. the leading $@% salad wasn't recognized).</dd>
</dl> <h2>AUTHORS</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>BUGS and ISSUES</h2>
<p>Please report bugs and issues via &lt;http://rt.cpan.org&gt;</p> <h2>LICENSE and COPYRIGHT</h2>
<p>Copyright 2001, 2006 Michael G Schwern</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>SEE ALSO</h2>
<p>Other ways to Export: Exporter, Exporter::Lite, Sub::Exporter, Exporter::Simple</p>
<p>The Perl 6 RFC that started it all: &lt;http://dev.perl.org/rfc/257.pod&gt;</p>
<p>More UNIVERSAL magic: UNIVERSAL::require</p>
