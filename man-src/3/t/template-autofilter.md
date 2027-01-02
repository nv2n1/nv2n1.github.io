---
title: "Template::AutoFilter(3)"
name: "template-autofilter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-autofilter/"
description: "Template::AutoFilter – Template::Toolkit with automatic filtering"
---

<p>Template::AutoFilter – Template::Toolkit with automatic filtering</p> <h2>VERSION</h2>
<p>version 0.143050</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::AutoFilter;
    my $templ = "[% str %]  [% str | none %]  [% str | url %]";
    my $out;
    Template::AutoFilter-&gt;new-&gt;process( \$templ, { str =&gt; '&lt;a&gt;' }, \$out );
    print $out; # "&amp;lt;a&amp;gt;  &lt;a&gt;  %3Ca%3E"
    my $out;
    Template::AutoFilter-&gt;new( AUTO_FILTER =&gt; 'upper' )-&gt;process( \$templ, { str =&gt; '&lt;a&gt;' }, \$out );
    print $out; # "&lt;A&gt;  &lt;a&gt;  %3Ca%3E"</code></pre><h2>DESCRIPTION</h2>
<p>Template::AutoFilter is a subclass of Template::Toolkit which loads a specific Parser that is subclassed from Template::Parser. It adds a filter instruction to each interpolation token found in templates loaded by the TT engine. Tokens that already have a filter instruction are left unchanged.</p>
<p>By default this automatic filter is set to be 'html', but can be modified during object creation by passing the AUTO_FILTER option with the name of the wanted filter.</p>
<p>Additionally a pass-through filter called 'none' is added to the object to allow exclusion of tokens from being filtered.</p>
<p>Lastly, if you have problems with the directives which get auto filters applied, you can see the Template::AutoFilter::Parser docs for how you can customize that.</p>
<p>WARNING: This module is highly experimental. I have not done a lot of testing and things might blow up in unexpected ways. The API and behavior might change with any release (until 1.0). If you'd like to see any changes implemented, let me know via RT, email, IRC or by opening a pull request on github.</p>
<p>Use at your own risk.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Pre-processes the parameters passed on to Template's <b>new()</b>. Adds the pass-through filter and creates the AutoFilter Parser.</p>
<p>All parameters passed to this <b>new()</b> will also be passed to the parser's <b>new()</b>.</p> <h2>CONTRIBUTORS</h2>
<p>Ryan Olson (cpan:GIMPSON) &lt;ryan@ziprecruiter.com&gt;</p>
<p>Aran Deltac (cpan:BLUEFEET) &lt;aran@ziprecruiter.com&gt;</p>
<p>Thomas Sibley (cpan:TSIBLEY) &lt;tsibley@cpan.org&gt;</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Template-AutoFilter&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/wchristian/Template-AutoFilter&gt;</p>

<pre>  git clone https://github.com/wchristian/Template-AutoFilter.git
</pre> <h2>AUTHOR</h2>
<p>Christian Walde &lt;walde.christian@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Christian Walde has dedicated the work to the Commons by waiving all of his or her rights to the work worldwide under copyright law and all related or neighboring legal rights he or she had in the work, to the extent allowable by law.</p>
<p>Works under CC0 do not require attribution. When citing the work, you should not imply endorsement by the author.</p>
