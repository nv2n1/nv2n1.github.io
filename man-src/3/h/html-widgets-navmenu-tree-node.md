---
title: "HTML::Widgets::NavMenu::Tree::Node(3)"
name: "html-widgets-navmenu-tree-node"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widgets-navmenu-tree-node/"
description: "HTML::Widgets::NavMenu::Tree::Node – an iterator for HTML."
---

<p>HTML::Widgets::NavMenu::Tree::Node – an iterator for HTML.</p> <h2>VERSION</h2>
<p>version 1.1000</p> <h2>SYNOPSIS</h2>
<pre><code>For internal use only.</code></pre><h2>METHODS</h2> <h3>CurrentlyActive</h3>
<p>Internal use.</p> <h3>expanded</h3>
<p>Internal use.</p> <h3>CurrentlyActive</h3>
<p>Internal use.</p> <h3>hide</h3>
<p>Internal use.</p> <h3>host</h3>
<p>Internal use.</p> <h3>li_id</h3>
<p>Internal use.</p> <h3>role</h3>
<p>Internal use.</p> <h3>rec_url_type</h3>
<p>Internal use.</p> <h3>separator</h3>
<p>Internal use.</p> <h3>show_always</h3>
<p>Internal use.</p> <h3>skip</h3>
<p>Internal use.</p> <h3>subs</h3>
<p>Internal use.</p> <h3>text</h3>
<p>Internal use.</p> <h3>title</h3>
<p>Internal use.</p> <h3>url</h3>
<p>Internal use.</p> <h3>url_is_abs</h3>
<p>Internal use.</p> <h3>url_type</h3>
<p>Internal use.</p> <h3>$self-&gt;<b>expand()</b></h3>
<p>Expands the node.</p> <h3>$self-&gt;<b>mark_as_current()</b></h3>
<p>Marks the node as the current node.</p> <h3>$self-&gt;update_based_on_sub</h3>
<p>Propagate changes.</p> <h3>$self-&gt;<b>add_sub()</b></h3>
<p>Adds a new subroutine.</p> <h3>$self-&gt;get_nth_sub($idx)</h3>
<p>Get the $idx sub.</p> <h3>$self-&gt;<b>list_regular_keys()</b></h3>
<p>Customisation to list the regular keys.</p> <h3>$self-&gt;<b>list_boolean_keys()</b></h3>
<p>Customisation to list the boolean keys.</p> <h3>$self-&gt;set_values_from_hash_ref($hash)</h3>
<p>Set the values from the hash ref.</p> <h3>my $bool = $self-&gt;<b>capture_expanded()</b></h3>
<p>Tests whether the node is expanded and in a capturing way.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Shlomi Fish, all rights reserved.</p>
<p>This program is released under the following license: MIT X11.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/HTML-Widgets-NavMenu&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=HTML-Widgets-NavMenu&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/H/HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=HTML::Widgets::NavMenu&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-html-widgets-navmenu at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=HTML-Widgets-NavMenu&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-HTML-Widgets-NavMenu&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-HTML-Widgets-NavMenu.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-HTML-Widgets-NavMenu/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005 by Shlomi Fish.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
