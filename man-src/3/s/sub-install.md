---
title: "Sub::Install(3)"
name: "sub-install"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-install/"
description: "Sub::Install – install subroutines into packages easily"
---

<p>Sub::Install – install subroutines into packages easily</p> <h2>VERSION</h2>
<p>version 0.929</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sub::Install;
  Sub::Install::install_sub({
    code =&gt; sub { ... },
    into =&gt; $package,
    as   =&gt; $subname
  });</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it easy to install subroutines into packages without the unsightly mess of &quot;no strict&quot; or typeglobs lying about where just anyone can see them.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even an extremely long time ago. It should work on any version of perl released in the last ten years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>install_sub</h3>
<pre>  Sub::Install::install_sub({
   code =&gt; \&amp;subroutine,
   into =&gt; &quot;Finance::Shady&quot;,
   as   =&gt; 'launder',
  });
</pre>
<p>This routine installs a given code reference into a package as a normal subroutine. The above is equivalent to:</p>

<pre>  no strict 'refs';
  *{&quot;Finance::Shady&quot; . '::' . &quot;launder&quot;} = \&amp;subroutine;
</pre>
<p>If &quot;into&quot; is not given, the sub is installed into the calling package.</p>
<p>If &quot;code&quot; is not a code reference, it is looked for as an existing sub in the package named in the &quot;from&quot; parameter. If &quot;from&quot; is not given, it will look in the calling package.</p>
<p>If &quot;as&quot; is not given, and if &quot;code&quot; is a name, &quot;as&quot; will default to &quot;code&quot;. If &quot;as&quot; is not given, but if &quot;code&quot; is a code ref, Sub::Install will try to find the name of the given code ref and use that as &quot;as&quot;.</p>
<p>That means that this code:</p>

<pre>  Sub::Install::install_sub({
    code =&gt; 'twitch',
    from =&gt; 'Person::InPain',
    into =&gt; 'Person::Teenager',
    as   =&gt; 'dance',
  });
</pre>
<p>is the same as:</p>

<pre>  package Person::Teenager;
  Sub::Install::install_sub({
    code =&gt; Person::InPain-&gt;can('twitch'),
    as   =&gt; 'dance',
  });
</pre> <h3>reinstall_sub</h3>
<p>This routine behaves exactly like &quot;install_sub&quot;, but does not emit a warning if warnings are on and the destination is already defined.</p> <h3>install_installers</h3>
<p>This routine is provided to allow Sub::Install compatibility with Sub::Installer. It installs &quot;install_sub&quot; and &quot;reinstall_sub&quot; methods into the package named by its argument.</p>

<pre> Sub::Install::install_installers('Code::Builder'); # just for us, please
 Code::Builder-&gt;install_sub({ name =&gt; $code_ref });
 Sub::Install::install_installers('UNIVERSAL'); # feeling lucky, punk?
 Anything::At::All-&gt;install_sub({ name =&gt; $code_ref });
</pre>
<p>The installed installers are similar, but not identical, to those provided by Sub::Installer. They accept a single hash as an argument. The key/value pairs are used as the &quot;as&quot; and &quot;code&quot; parameters to the &quot;install_sub&quot; routine detailed above. The package name on which the method is called is used as the &quot;into&quot; parameter.</p>
<p>Unlike Sub::Installer's &quot;install_sub&quot; will not eval strings into code, but will look for named code in the calling package.</p> <h2>EXPORTS</h2>
<p>Sub::Install exports &quot;install_sub&quot; and &quot;reinstall_sub&quot; only if they are requested.</p> <h3>exporter</h3>
<p>Sub::Install has a never-exported subroutine called &quot;exporter&quot;, which is used to implement its &quot;import&quot; routine. It takes a hashref of named arguments, only one of which is currently recognize: &quot;exports&quot;. This must be an arrayref of subroutines to offer for export.</p>
<p>This routine is mainly for Sub::Install's own consumption. Instead, consider Sub::Exporter.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Sub::Installer</dt> 
<dd>This module is (obviously) a reaction to Damian Conway's Sub::Installer, which does the same thing, but does it by getting its greasy fingers all over UNIVERSAL. I was really happy about the idea of making the installation of coderefs less ugly, but I couldn't bring myself to replace the ugliness of typeglobs and loosened strictures with the ugliness of UNIVERSAL methods.</dd> 
<dt>Sub::Exporter</dt> 
<dd>This is a complete Exporter.pm replacement, built atop Sub::Install.</dd>
</dl> <h2>EXTRA CREDITS</h2>
<p>Several of the tests are adapted from tests that shipped with Damian Conway's Sub-Installer distribution.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Chad Granum &lt;chad.granum@dreamhost.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ricardo SIGNES &lt;rjbs@codesimply.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
