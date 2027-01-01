---
title: "Template::Stash::XS(3)"
name: "template-stash-xs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-stash-xs/"
description: "Template::Stash::XS – High-speed variable stash written in C"
---

<p>Template::Stash::XS – High-speed variable stash written in C</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template;
    use Template::Stash::XS;
    my $stash = Template::Stash::XS-&gt;new(\%vars);
    my $tt2   = Template-&gt;new({ STASH =&gt; $stash });</code></pre><h2>DESCRIPTION</h2>
<p>The Template:Stash::XS module is an implementation of the Template::Stash written in C. The &quot;XS&quot; in the name refers to Perl's XS extension system for interfacing Perl to C code. It works just like the regular Perl implementation of Template::Stash but runs about twice as fast.</p>
<p>The easiest way to use the XS stash is to configure the Template Toolkit to use it by default. You can do this at installation time (when you run &quot;perl Makefile.PL&quot;) by answering 'y' to the questions:</p>

<pre>    Do you want to build the XS Stash module?      y
    Do you want to use the XS Stash by default?    y
</pre>
<p>See the <i>INSTALL</i> file distributed with the Template Toolkit for further details on installation.</p>
<p>If you don't elect to use the XS stash by default then you should use the &quot;STASH&quot; configuration item when you create a new Template object. This should reference an XS stash object that you have created manually.</p>

<pre>    use Template;
    use Template::Stash::XS;
    my $stash = Template::Stash::XS-&gt;new(\%vars);
    my $tt2   = Template-&gt;new({ STASH =&gt; $stash });
</pre>
<p>Alternately, you can set the $Template::Config::STASH package variable like so:</p>

<pre>    use Template;
    use Template::Config;
    $Template::Config::STASH = 'Template::Stash::XS';
    my $tt2 = Template-&gt;new();
</pre>
<p>The XS stash will then be automatically used.</p>
<p>If you want to use the XS stash by default and don't want to re-install the Template Toolkit, then you can manually modify the &quot;Template/Config.pm&quot; module near line 42 to read:</p>

<pre>    $STASH = 'Template::Stash::XS';
</pre> <h2>BUGS</h2>
<p>Please report bugs to the Template Toolkit mailing list templates@template-toolkit.org</p> <h2>AUTHORS</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p>
<p>Doug Steinwand &lt;dsteinwand@citysearch.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Stash</p>
