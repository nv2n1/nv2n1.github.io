---
title: "Pod::Readme::Plugin::requires(3)"
name: "pod-readme-plugin-requires"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-plugin-requires/"
description: "Pod::Readme::Plugin::requires – Include requirements in README"
---

<p>Pod::Readme::Plugin::requires – Include requirements in README</p> <h2>SYNOPSIS</h2>
<pre><code>  =for readme plugin requires</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin for Pod::Readme that includes module requirements from the <i>META.yml</i> file.</p>
<p>Because this depends on the <i>META.yml</i> file, the <i>README</i> should be generated after that file has been updated.</p> <h2>ARGUMENTS</h2> <h3>&quot;from-file&quot;</h3>
<pre>  =for readme plugin version from-file='MYMETA.yml'
</pre>
<p>By default, it will extract the version from the <i>META.yml</i> file. If, for some reason, this file is in a non-standard location, then you should specify it here.</p>
<p>The file will be ignored if the &quot;zilla&quot; attribute is set, and instead obtain metadata from the Dist::Zilla object (since the <i>META.yml</i> file may not exist.)</p> <h3>&quot;no-omit-core&quot;</h3>
<p>By default, core modules for the version of Perl specified in the <i>META.yml</i> file are omitted from this list. If you prefer to lise all requirements, then specify this option.</p> <h3>&quot;title&quot;</h3>
<pre>  =for readme plugin version title='REQUIREMENTS'
</pre>
<p>This argument allows you to change the title of the heading.</p> <h2>KNOWN ISSUES</h2>
<dl> 
<dt>•</dt> 
<dd>Trailing zeros in module versions may be dropped. <p>If you specify a minimum version of a module with a trailing zero, e.g. &quot;0.30&quot;, then it may be shown as &quot;0.3&quot;. A workaround is to specify the module version in your <i>Makefile.PL</i> as a string instead of number:</p>  <pre>  requires(
    'CPAN::Changes' =&gt; '0.30',
    ...
  );
    </pre> </dd>
</dl>
