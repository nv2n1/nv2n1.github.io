---
title: "Module::Manifest::Skip(3)"
name: "module-manifest-skip"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-manifest-skip/"
description: "Module::Manifest::Skip – MANIFEST.SKIP Manangement for Modules"
---

<p>Module::Manifest::Skip – MANIFEST.SKIP Manangement for Modules</p> <h2>SYNOPSIS</h2>
<p>From the command line:</p><pre><code>    &gt; perl -MModule::Manifest::Skip=create</code></pre><p>From Perl:</p><pre><code>    use Module::Manifest::Skip;
    use IO::All;
    my $mms = Module::Manifest::Skip-&gt;new;
    # optional add and removes:
    $mms-&gt;add('^foo-bar$');
    $mms-&gt;remove('^foo$');
    $mms-&gt;remove(qr/\Q\bfoo\b/);
    io('MANIFEST.SKIP')-&gt;print($mms-&gt;text);</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE:</b> This module is mostly intended for module packaging frameworks to share a common, up-to-date &quot;MANIFEST.SKIP&quot; base. For example, Module::Install::ManifestSkip, uses this module to get the actual SKIP content. However this module may be useful for any module author.</p>
<p>CPAN module authors use a &quot;MANIFEST.SKIP&quot; file to exclude certain well known files from getting put into a generated &quot;MANIFEST&quot; file, which would cause them to go into the final distribution package.</p>
<p>The packaging tools try to automatically skip things for you, but if you add one of your own entries, you have to add all the common ones yourself. This module attempts to make all of this boring process as simple and reliable as possible.</p>
<p>Module::Manifest::Skip can create or update a MANIFEST.SKIP file for you. You can add your own entries, and it will leave them alone. You can even tell it to <b>not</b> skip certain entries that it normally skips, although this is rarely needed.</p> <h2>USAGE</h2>
<p>Usually this module is called by other packaging modules. If you want this to be used by Module::Install, then you would put this:</p>

<pre>    manifest_skip 'clean';
</pre>
<p>in your &quot;Makefile.PL&quot;, and everything would be taken care of for you.</p>
<p>If you want to simply create a &quot;MANIFEST.SKIP&quot; file from the command line, this handy syntax exists:</p>

<pre>    &gt; perl -MModule::Manifest::Skip=create
</pre> <h2>BEHAVIOR</h2>
<p>This module ships with a share file called &quot;share/MANIFEST.SKIP&quot;. This is the basis for all new MANIFEST.SKIP files. This module will look for an already existing &quot;MANIFEST.SKIP&quot; file and take all the text before the first blank line, and prepend it to the start of a new SKIP file. This allows you to put your own personal section at the top, that will not be overwritten later.</p>
<p>It will then look for lines beginning with a dash followed by a space. Like this:</p>

<pre>      - \bfoo\b
      - ^bar/
      - ^baz$
</pre>
<p>It will comment out each of these lines and any other lines that match the text (after the '- '). This allows you to override the default SKIPs.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011-2014. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
