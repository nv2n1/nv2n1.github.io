---
title: "Weasel::FindExpanders(3)"
name: "weasel-findexpanders"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-findexpanders/"
description: "Weasel::FindExpanders – Mapping find patterns to xpath locators"
---

<p>Weasel::FindExpanders – Mapping find patterns to xpath locators</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Weasel::FindExpanders qw( register_find_expander );
  register_find_expander(
    'button',
    'HTML',
    sub {
       my %args = @_;
       $args{text} =~ s/'/''/g; # quote the quotes (XPath 2.0)
       return ".//button[text()='$args{text}']";
    });
  $session-&gt;find($session-&gt;page, "*button|{text=&gt;\"whatever\"}");</code></pre><h2>DESCRIPTION</h2>
<p>The concept of <i>find expanders</i> is used to define XPath templates for use with the &quot;find&quot; and &quot;find_all&quot; methods. Multiple patterns may be registered with the same pattern name (&quot;mnemonic&quot;); eg, there could be a two patterns associated with the &quot;button&quot; mnemonic, one for the &quot;&lt;button&gt;&quot; tag and one for the &quot;&lt;input type=&quot;submit&quot;&gt;&quot; tag. Or there could even be more patterns registered, eg., to match Vue, React or Web Component elements. All patterns registered on a single mnemonic (template name) will be compiled into a single XPath expression which will match any of the patterns.</p>
<p>Weasel comes with a standard set of patterns in the Weasel::FindExpanders::HTML package.</p>  <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>register_find_expander($pattern_name, $group_name, &amp;expander_function)</dt> 
<dd>Registers &amp;expander_function as an expander for $pattern_name in $group_name. <p>&quot;Weasel::Session&quot; selects the expanders to be applied using its &quot;groups&quot; attribute.</p> </dd> 
<dt>expand_finder_pattern($pattern, $args, $groups)</dt> 
<dd>Returns a string of concatenated (using xpath '|' operator) expansions. <p>When $groups is undef, all groups will be searched for &quot;pattern_name&quot;.</p> <p>If the pattern doesn't match '*&lt;pattern_name&gt;|{&lt;arguments&gt;}', the pattern is returned as the only list/arrayref element.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<p>Erik Huelsmann Yves Lavoie</p> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>
