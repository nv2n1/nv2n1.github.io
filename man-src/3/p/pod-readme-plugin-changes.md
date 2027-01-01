---
title: "Pod::Readme::Plugin::changes(3)"
name: "pod-readme-plugin-changes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-plugin-changes/"
description: "Pod::Readme::Plugin::changes – Include latest Changes in README"
---

<p>Pod::Readme::Plugin::changes – Include latest Changes in README</p> <h2>SYNOPSIS</h2>
<pre><code>  =for readme plugin changes</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin for Pod::Readme that includes the latest release of a <i>Changes</i> file that conforms to the CPAN::Changes::Spec.</p> <h2>ARGUMENTS</h2>
<p>Defaults can be overridden with optional arguments.</p>
<p>Note that changing arguments may change later calls to this plugin.</p> <h3>&quot;file&quot;</h3>
<pre>  =for readme plugin changes file='Changes'
</pre>
<p>If the <i>Changes</i> file has a non-standard name or location in the distribution, you can specify an alternative name. But note that it <i>must</i> conform the the CPAN::Changes::Spec.</p> <h3>&quot;heading-level&quot;</h3>
<pre>  =for readme plugin changes heading-level=1
</pre>
<p>This changes the heading level. (The default is 1.)</p> <h3>&quot;title&quot;</h3>
<pre>  =for readme plugin changes title='RECENT CHANGES'
</pre>
<p>This option allows you to change the title of the heading.</p> <h3>&quot;verbatim&quot;</h3>
<pre>  =for readme plugin changes verbatim
</pre>
<p>If you prefer, you can display a verbatim section of the <i>Changes</i> file.</p>
<p>By default, the <i>Changes</i> file will be parsed and reformatted as POD (equivalent to the &quot;no-verbatim&quot; option).</p>
