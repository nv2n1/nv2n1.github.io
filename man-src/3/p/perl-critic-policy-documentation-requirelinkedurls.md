---
title: "Perl::Critic::Policy::Documentation::RequireLinkedURLs(3)"
name: "perl-critic-policy-documentation-requirelinkedurls"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requirelinkedurls/"
description: "Perl::Critic::Policy::Documentation::RequireLinkedURLs – use L<> markup on URLs in POD"
---

<p>Perl::Critic::Policy::Documentation::RequireLinkedURLs – use L&lt;&gt; markup on URLs in POD</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to put &quot;L&lt;&gt;&quot; markup on URLs in POD text in Perl 5.8 and higher.</p>

<pre>    use 5.008;
    =head1 HOME PAGE
    http://foo.org/mystuff/index.html      # bad
</pre>

<pre>    L&lt;http://foo.org/mystuff/index.html&gt;   # good
</pre>
<p>&quot;L&lt;&gt;&quot; markup gives clickable links in &quot;pod2html&quot; and similar formatters, and even in the plain text formatters may give &quot;&lt;http://...&gt;&quot; style angles around the URL which is a semi-conventional way to delimit from surrounding text and in particular from an immediately following comma or period.</p>
<p>This is only cosmetic and on that basis this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Only plain text parts of the POD are considered. Verbatim paragraphs cannot have &quot;L&lt;&gt;&quot; markup (and it's usually a mistake to put it there, as per &quot;ProhibitVerbatimMarkup&quot;).</p>

<pre>    This is verbatim text,
        http://somewhere.com      # ok in verbatim
</pre> <h3>Perl 5.8</h3>
<p>&quot;L&lt;http://...&gt;&quot; linking of URLs is new in the Perl 5.8 POD specification. It comes out badly from the formatters in earlier Perl where the &quot;/&quot; is taken to be a section delimiter. For that reason this policy only applies if there's an explicit &quot;use 5.008&quot; or higher in the code.</p>

<pre>    use 5.005;
</pre>

<pre>    =item C&lt;http://foo.org&gt;       # ok when don't have Perl 5.8 L&lt;&gt;
</pre> <h3>Bad URLs</h3>
<p>Some obvious intentional dummy URLs like &quot;L&lt;http://example.com&gt;&quot; are ignored. They're examples and won't go anywhere as a clickable link. You might like to put &quot;C&lt;&gt;&quot; on them for a typeface, but that is not required by this policy. Currently ignored URL variations are like</p>

<pre>    http://example.com
    http://foo.com
    https://foo.org
    ftp://bar.org.au
    http://quux.com.au
    http://xyzzy.co.uk
    http://foo.co.nz
    http://host:port
    http://...
</pre>
<p>A URL is anything starting &quot;http://&quot;, &quot;https://&quot;, &quot;ftp://&quot;, &quot;news://&quot; or &quot;nntp://&quot;.</p> <h3>Begin Blocks</h3>
<p>Text in any &quot;=begin :foo&quot; block is checked since &quot;:&quot; means POD markup and it's likely URLs can be helpfully linked there, even if it's only for some particular formatter.</p>
<p>Other &quot;=begin&quot; blocks are ignored since &quot;L&lt;&gt;&quot; there will not normally be possible or desirable.</p> <h3>Disabling</h3>
<p>If you don't care about this, if for instance it's hard enough to get your programmers to write documentation at all without worrying about markup, then disable &quot;RequireLinkedURLs&quot; from your <i>~/.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::RequireLinkedURLs]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Documentation::RequirePodLinksIncludeText</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
