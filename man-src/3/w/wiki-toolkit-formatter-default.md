---
title: "Wiki::Toolkit::Formatter::Default(3)"
name: "wiki-toolkit-formatter-default"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-formatter-default/"
description: "Wiki::Toolkit::Formatter::Default – A formatter for Wiki::Toolkit."
---

<p>Wiki::Toolkit::Formatter::Default – A formatter for Wiki::Toolkit.</p> <h2>DESCRIPTION</h2>
<p>A formatter backend for Wiki::Toolkit.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store     = Wiki::Toolkit::Store::SQLite-&gt;new( ... );
  # See below for parameter details.
  my $formatter = Wiki::Toolkit::Formatter::Default-&gt;new( %config );
  my $wiki      = Wiki::Toolkit-&gt;new( store     =&gt; $store,
                                      formatter =&gt; $formatter );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $formatter = Wiki::Toolkit::Formatter::Default-&gt;new(
                 extended_links  =&gt; 0,
                 implicit_links  =&gt; 1,
                 allowed_tags    =&gt; [qw(b i)],  # defaults to none
                 macros          =&gt; {},
                 node_prefix     =&gt; 'wiki.cgi?node=' );
    </pre> <p>Parameters will default to the values shown above (apart from &quot;allowed_tags&quot;, which defaults to allowing no tags).</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>macros - be aware that macros are processed <i>after</i> filtering out disallowed HTML tags. Currently macros are just strings, maybe later we can add in subs if we think it might be useful.</dd>
</dl> <p>Macro example:</p>

<pre>  macros =&gt; { qr/(^|\b)\@SEARCHBOX(\b|$)/ =&gt;
              qq(&lt;form action=&quot;wiki.cgi&quot; method=&quot;get&quot;&gt;
                   &lt;input type=&quot;hidden&quot; name=&quot;action&quot; value=&quot;search&quot;&gt;
                   &lt;input type=&quot;text&quot; size=&quot;20&quot; name=&quot;terms&quot;&gt;
                   &lt;input type=&quot;submit&quot;&gt;&lt;/form&gt;) }
</pre> <dl> 
<dt><b>format</b></dt> 
<dd> <pre>  my $html = $formatter-&gt;format( $content );
    </pre> <p>Escapes any tags which weren't specified as allowed on creation, then interpolates any macros, then calls Text::WikiFormat::format (with the config set up when <b>new</b> was called) to translate the raw Wiki language supplied into HTML.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit::Formatter::WikiLinkFormatterParent Wiki::Toolkit</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2003 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
