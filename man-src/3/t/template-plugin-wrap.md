---
title: "Template::Plugin::Wrap(3)"
name: "template-plugin-wrap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-wrap/"
description: "Template::Plugin::Wrap – Plugin interface to Text::Wrap"
---

<p>Template::Plugin::Wrap – Plugin interface to Text::Wrap</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE wrap %]
    # call wrap subroutine
    [% wrap(mytext, width, initial_tab,  subsequent_tab) %]
    # or use wrap FILTER
    [% mytext FILTER wrap(width, initital_tab, subsequent_tab) %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides an interface to the Text::Wrap module which provides simple paragraph formatting.</p>
<p>It defines a &quot;wrap&quot; subroutine which can be called, passing the input text and further optional parameters to specify the page width (default: 72), and tab characters for the first and subsequent lines (no defaults).</p>

<pre>    [% USE wrap %]
    [% text = BLOCK %]
    First, attach the transmutex multiplier to the cross-wired
    quantum homogeniser.
    [% END %]
    [% wrap(text, 40, '* ', '  ') %]
</pre>
<p>Output:</p>

<pre>    * First, attach the transmutex
      multiplier to the cross-wired quantum
      homogeniser.
</pre>
<p>It also registers a &quot;wrap&quot; filter which accepts the same three optional arguments but takes the input text directly via the filter input.</p>
<p>Example 1:</p>

<pre>    [% FILTER bullet = wrap(40, '* ', '  ') -%]
    First, attach the transmutex multiplier to the cross-wired quantum
    homogeniser.
    [%- END %]
</pre>
<p>Output:</p>

<pre>    * First, attach the transmutex
      multiplier to the cross-wired quantum
      homogeniser.
</pre>
<p>Example 2:</p>

<pre>    [% FILTER bullet -%]
    Then remodulate the shield to match the harmonic frequency, taking
    care to correct the phase difference.
    [% END %]
</pre>
<p>Output:</p>

<pre>    * Then remodulate the shield to match
      the harmonic frequency, taking
      care to correct the phase difference.
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p>
<p>The Text::Wrap module was written by David Muir Sharnoff with help from Tim Pierce and many others.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Text::Wrap</p>
