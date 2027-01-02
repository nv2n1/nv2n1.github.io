---
title: "Config::INI(3)"
name: "config-ini"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-ini/"
description: "Config::INI – simple .ini-file format"
---

<p>Config::INI – simple .ini-file format</p> <h2>VERSION</h2>
<p>version 0.029</p> <h2>SYNOPSIS</h2>
<p>Config-INI comes with code for reading .ini files:</p><pre><code>  my $config_hash = Config::INI::Reader-&gt;read_file('config.ini');</code></pre><p>...and for writing ".ini" files:</p><pre><code>  Config::INI::Writer-&gt;write_file({ somekey =&gt; 'somevalue' }, 'config.ini');</code></pre><p>See Config::INI::Writer and Config::INI::Reader for more examples.</p><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>GRAMMAR</h2>
<p>This section describes the format parsed and produced by Config::INI::Reader and ::Writer. It is not an exhaustive and rigorously tested formal grammar, it's just a description of this particular implementation of the not-quite-standardized &quot;INI&quot; format.</p>

<pre>  ini-file   = { &lt;section&gt; | &lt;empty-line&gt; }
  empty-line = [ &lt;space&gt; ] &lt;line-ending&gt;
  section        = &lt;section-header&gt; { &lt;value-assignment&gt; | &lt;empty-line&gt; }
  section-header = [ &lt;space&gt; ] &quot;[&quot; &lt;section-name&gt; &quot;]&quot; [ &lt;space&gt; ] &lt;line-ending&gt;
  section-name   = string
  value-assignment = [ &lt;space&gt; ] &lt;property-name&gt; [ &lt;space&gt; ]
                     &quot;=&quot;
                     [ &lt;space&gt; ] &lt;value&gt; [ &lt;space&gt; ]
                     &lt;line-ending&gt;
  property-name    = string-without-equals
  value            = string
  comment     = &lt;space&gt; &quot;;&quot; [ &lt;string&gt; ]
  line-ending = [ &lt;comment&gt; ] &lt;EOL&gt;
  space = ( &lt;TAB&gt; | &quot; &quot; ) *
  string-without-equals = string - &quot;=&quot;
  string = ? 1+ characters; not &quot;;&quot; or EOL; begins and ends with non-space ?
</pre>
<p>Of special note is the fact that <i>no</i> escaping mechanism is defined, meaning that there is no way to include an EOL or semicolon (for example) in a value, property name, or section name. If you need this, either subclass, wait for a subclass to be written for you, or find one of the many other INI-style parsers on the CPAN.</p>
<p>The order of sections and value assignments within a section are not significant, except that given multiple assignments to one property name within a section, only the final one is used. A section name may be used more than once; this will have the identical meaning as having all property assignments in all sections of that name in sequence.</p> <h2>DON'T FORGET</h2>
<p>The definitions above refer to the format used by the Reader and Writer classes bundled in the Config-INI distribution. These classes are designed for easy subclassing, so it should be easy to replace their behavior with whatever behavior your want.</p>
<p>Patches, feature requests, and bug reports are welcome -- but I'm more interested in making sure you can write a subclass that does what you need, and less in making Config-INI do what you want directly.</p> <h2>THANKS</h2>
<p>Thanks to Florian Ragwitz for improving the subclassability of Config-INI's modules, and for helping me do some of my first merging with <b>git</b>(7).</p> <h2>ORIGIN</h2>
<p>Originaly derived from Config::Tiny, by Adam Kennedy.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>castaway &lt;castaway@desert-island.me.uk&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Ricardo SIGNES &lt;com.github@rjbs.manxome.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Smylers &lt;Smylers@stripey.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
