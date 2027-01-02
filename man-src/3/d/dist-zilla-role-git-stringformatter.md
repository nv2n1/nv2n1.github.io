---
title: "Dist::Zilla::Role::Git::StringFormatter(3)"
name: "dist-zilla-role-git-stringformatter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-git-stringformatter/"
description: "Dist::Zilla::Role::Git::StringFormatter – Provide a String::Formatter for commit messages"
---

<p>Dist::Zilla::Role::Git::StringFormatter – Provide a String::Formatter for commit messages</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>DESCRIPTION</h2>
<p>This role is used within the Git plugins to format strings that may include the changes from the current release.</p>
<p>These formatting codes are available:</p>
<dl> 
<dt>%c</dt> 
<dd>The list of changes in the just-released version (read from &quot;changelog&quot;). It will include lines between the current version and timestamp and the next non-indented line, except that blank lines at the beginning or end are removed. It always ends in a newline unless it is the empty string.</dd> 
<dt>&quot;%{dd-MMM-yyyy}d&quot;</dt> 
<dd>The current date. You can use any CLDR format supported by DateTime. A bare %d means &quot;%{dd-MMM-yyyy}d&quot;.</dd> 
<dt>%n</dt> 
<dd>a newline</dd> 
<dt>%N</dt> 
<dd>the distribution name</dd> 
<dt>&quot;%{-TRIAL}t&quot;</dt> 
<dd>Expands to -TRIAL (or any other supplied string) if this is a trial release, or the empty string if not. A bare %t means &quot;%{-TRIAL}t&quot;.</dd> 
<dt>%v</dt> 
<dd>the distribution version</dd> 
<dt>%V</dt> 
<dd>The distribution version, but with a leading &quot;v&quot; removed if it exists.</dd>
</dl> <h2>ATTRIBUTES</h2> <h3>changelog</h3>
<p>The filename of your <i>Changes</i> file. (Must be provided by the class that consumes this role.)</p> <h3>time_zone</h3>
<p>The time zone used with the %d code. The default is &quot;local&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
