---
title: "Git::Repository::Plugin(3)"
name: "git-repository-plugin"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-plugin/"
description: "Git::Repository::Plugin – Base class for Git::Repository plugins"
---

<p>Git::Repository::Plugin – Base class for Git::Repository plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package Git::Repository::Plugin::Hello;
    use Git::Repository::Plugin;
    our @ISA = qw( Git::Repository::Plugin );
    sub _keywords { return qw( hello hello_gitdir ) }
    sub hello        { return "Hello, git world!\n"; }
    sub hello_gitdir { return "Hello, " . $_[0]-&gt;git_dir . "!\n"; }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Git::Repository::Plugin allows one to define new methods for Git::Repository, that will be imported in the Git::Repository namespace.</p>
<p>The SYNOPSIS provides a full example.</p>
<p>The documentation of Git::Repository describes how to load plugins with all the methods they provide, or only a selection of them.</p> <h2>METHODS</h2>
<p>Git::Repository::Plugin provides a single method:</p> <h3>install</h3>
<pre>    $plugin-&gt;install( @keywords );
</pre>
<p>Install all keywords provided in the Git::Repository namespace.</p>
<p>If called with an empty list, will install all available keywords.</p> <h2>SUBCLASSING</h2> <h3>Adding methods to Git::Repository</h3>
<p>When creating a plugin, the new keywords (i.e. methods) that are added by the plugin to Git::Repository must be returned by a _keywords() method.</p> <h3>Adding attributes to Git::Repository</h3>
<p>Git::Repository is a blessed hash reference.</p>
<p>If extra attributes are needed, the recommended name for the hash key (to avoid name clashes between plugins) is &quot;_plugin_<i>name</i>_<i>attribute</i>&quot;, where <i>name</i> is the plugin lowercase name, and <i>attribute</i> is the attribute name.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Todd Rinaldo, who wanted to add more methods to Git::Repository, which made me look for a solution that would preserve the minimalism of Git::Repository.</p>
<p>After a not-so-good design using @ISA (so Git::Repository would <i>inherit</i> the extra methods), further discussions with Aristotle Pagaltzis and a quick peek at Dancer's plugin management helped me come up with the current design. Thank you Aristotle and the Dancer team.</p>
<p>Further improvements to the plugin system proposed by Aristotle Pagaltzis.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
