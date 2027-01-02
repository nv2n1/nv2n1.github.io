---
title: "Dist::Zilla::Plugin::Git::Tag(3)"
name: "dist-zilla-plugin-git-tag"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-tag/"
description: "Dist::Zilla::Plugin::Git::Tag – Tag the new version"
---

<p>Dist::Zilla::Plugin::Git::Tag – Tag the new version</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::Tag]
    tag_format  = v%V       ; this is the default
    tag_message = v%V       ; this is the default</code></pre><h2>DESCRIPTION</h2>
<p>Once the release is done, this plugin will record this fact in git by creating a tag. By default, it makes an annotated tag. You can set the &quot;tag_message&quot; attribute to change the message. If you set &quot;tag_message&quot; to the empty string, it makes a lightweight tag.</p>
<p>It also checks before the release to ensure the tag to be created doesn't already exist. (You would have to manually delete the existing tag before you could release the same version again, but that is almost never a good idea.)</p> <h3>Plugin options</h3>
<p>The plugin accepts the following options:</p>
<ul> <li>tag_format - format of the tag to apply. Defaults to &quot;v%V&quot;.</li> <li>tag_message - format of the tag annotation. Defaults to &quot;v%V&quot;. Use &quot;tag_message =&quot; to create a lightweight tag. The formatting codes used in &quot;tag_format&quot; and &quot;tag_message&quot; are documented under Dist::Zilla::Role::Git::StringFormatter.</li> <li>time_zone - the time zone to use with %d. Can be any time zone name accepted by DateTime. Defaults to &quot;local&quot;.</li> <li>branch - which branch to tag. Defaults to the current branch.</li> <li>signed - whether to make a GPG-signed tag, using the default e-mail address's key. Consider setting &quot;user.signingkey&quot; if &quot;gpg&quot; can't find the correct key:  <pre>    $ git config user.signingkey 450F89EC
    </pre> </li>
</ul> <h2>METHODS</h2> <h3>tag</h3>
<pre>    my $tag = $plugin-&gt;tag;
</pre>
<p>Return the tag that will be / has been applied by the plugin. That is, returns &quot;tag_format&quot; as completed with the real values.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
