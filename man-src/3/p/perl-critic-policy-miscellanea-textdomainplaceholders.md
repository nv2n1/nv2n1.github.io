---
title: "Perl::Critic::Policy::Miscellanea::TextDomainPlaceholders(3)"
name: "perl-critic-policy-miscellanea-textdomainplaceholders"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-textdomainplaceholders/"
description: "Perl::Critic::Policy::Miscellanea::TextDomainPlaceholders – check placeholder names in Locale::TextDomain calls"
---

<p>Perl::Critic::Policy::Miscellanea::TextDomainPlaceholders – check placeholder names in Locale::TextDomain calls</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It checks the placeholder arguments in format strings to the following functions from &quot;Locale::TextDomain&quot;.</p>

<pre>    __x __nx __xn __px __npx
</pre>
<p>Calls with a key missing from the args or args unused by the format are reported.</p>

<pre>    print __x('Searching for {data}',  # bad
              datum =&gt; 123);
    print __nx('Read one file',
               'Read {num} files',     # bad
               $n,
               count =&gt; 123);
</pre>
<p>This is normally a mistake, so this policy is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). An error can easily go unnoticed because (as of Locale::TextDomain version 1.16) a placeholder without a corresponding arg goes through unexpanded and any extra args are ignored.</p>
<p>The way Locale::TextDomain parses the format string allows anything between &quot;{ }&quot; as a key, but for the purposes of this policy only symbols (alphanumeric plus &quot;_&quot;) are taken to be a key. This is almost certainly what you'll want to use, and it's then possible to include literal braces in a format string without tickling this policy all the time. (Symbol characters are per Perl &quot;\w&quot;, so non-ASCII is supported, though the Gettext manual in node &quot;Charset conversion&quot; recommends message-IDs should be ASCII-only.)</p> <h2>Partial Checks</h2>
<p>If the format string is not a literal then it might use any args, so all are considered used.</p>

<pre>    # ok, 'datum' might be used
    __x($my_format, datum =&gt; 123);
</pre>
<p>Literal portions of the format are still checked.</p>

<pre>    # bad, 'foo' not present in args
    __x(&quot;{foo} $bar&quot;, datum =&gt; 123);
</pre>
<p>Conversely if the args have some non-literals then they could be anything, so everything in the format string is considered present.</p>

<pre>    # ok, $something might be 'world'
    __x('hello {world}', $something =&gt; 123);
</pre>
<p>But again if some args are literals they can be checked.</p>

<pre>    # bad, 'blah' is not used
    __x('hello {world}', $something =&gt; 123, blah =&gt; 456);
</pre>
<p>If there's non-literals both in the format and in the args then nothing is checked, since it could all match up fine at runtime.</p> <h3>&quot;__nx&quot; Count Argument</h3>
<p>A missing count argument to &quot;__nx&quot;, &quot;__xn&quot; and &quot;__npx&quot; is sometimes noticed by this policy. For example,</p>

<pre>    print __nx('Read one file',
               'Read {numfiles} files',
               numfiles =&gt; $numfiles);   # bad
</pre>
<p>If the count argument looks like a key then it's reported as a probable mistake. This is not the main aim of this policy but it's done because otherwise no violations would be reported at all. (The next argument would be the key, and normally being an expression it would be assumed to fulfill the format strings at runtime.)</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Locale::TextDomain, Perl::Critic::Policy::Miscellanea::TextDomainUnused</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
