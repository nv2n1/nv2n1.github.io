---
title: "Perl::Critic::Policy::Documentation::RequireFilenameMarkup(3)"
name: "perl-critic-policy-documentation-requirefilenamemarkup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requirefilenamemarkup/"
description: "Perl::Critic::Policy::Documentation::RequireFilenameMarkup – markup /foo filenames"
---

<p>Perl::Critic::Policy::Documentation::RequireFilenameMarkup – markup /foo filenames</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to use &quot;F&lt;&gt;&quot; or other markup on filenames.</p>

<pre>    /usr/bin       # bad
    F&lt;/usr/bin&gt;    # ok
    C&lt;/bin/sh&gt;     # ok
</pre>
<p>&quot;F&lt;&gt;&quot; lets the formatters show filenames in a usual way, such as italics in man pages. This can help human readability but is a minor matter and on that basis this policy is lowest severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Filenames in text are identified by likely forms. Currently words starting as follows are considered filenames. <i>/usr</i> and <i>/etc</i> are the most common.</p>

<pre>    /bin
    /dev      
    /etc
    /opt         # some proprietary Unix
    /proc
    /tmp
    /usr
    /var
    C:\          # MS-DOS
</pre>
<p>Any markup on a filename satisfies this policy. &quot;F&lt;&gt;&quot; is usual, but &quot;C&lt;&gt;&quot; might suit for instance &quot;C&lt;/bin/sh&gt;&quot; to show it's a command with path rather than a file as such.</p>
<p>&quot;=begin :foo&quot; blocks with &lt;:&gt; POD type are checked since they can have markup. &quot;Verbatim&quot; paragraphs are ignored since of course they cannot have markup.</p> <h3>Disabling</h3>
<p>If you don't care about filename markup you can disable &quot;RequireFilenameMarkup&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::RequireFilenameMarkup]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
