---
title: "App::Cmd::Subdispatch(3)"
name: "app-cmd-subdispatch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-subdispatch/"
description: "App::Cmd::Subdispatch – an App::Cmd::Command that is also an App::Cmd"
---

<p>App::Cmd::Subdispatch – an App::Cmd::Command that is also an App::Cmd</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<p>A hackish new that allows us to have an Command instance before they normally exist.</p> <h3>prepare</h3>
<pre>  my $subcmd = $subdispatch-&gt;prepare($app, @args);
</pre>
<p>An overridden version of &quot;prepare&quot; in App::Cmd::Command that performs a new dispatch cycle.</p> <h3>app</h3>
<pre>  $subdispatch-&gt;app;
</pre>
<p>This method returns the application that this subdispatch is a command of.</p> <h3>choose_parent_app</h3>
<pre>  $subcmd-&gt;prepare(
    $subdispatch-&gt;choose_parent_app($app, $opt, $plugin),
    @$args
  );
</pre>
<p>A method that chooses whether the parent app or the subdispatch is going to be &quot;$cmd-&gt;app&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
