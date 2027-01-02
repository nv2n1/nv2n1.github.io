---
title: "SVN::CONTRIBUTING(3)"
name: "svn-contributing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-contributing/"
description: "CONTRIBUTING"
---

<p>CONTRIBUTING</p> <h2>SYNOPSIS</h2>
<pre><code>Information on contributing to SVN::Web</code></pre><h2>DESCRIPTION</h2>
<p>If you interested in contributing to SVN::Web there are several areas that could definitely benefit from third party improvement.</p> <h3>Localising</h3>
<p>All the English text in the templates <b>should</b> be localised. This makes creating a new localisation as simple as adding the appropriate message catalog file to <i>lib/SVN/Web/I18N/</i>. If you have taken the time to localise SVN::Web to your own language please send the message catalog to the maintainers for inclusion in future releases.</p> <h3>Templates</h3>
<p>It is very easy to change SVN::Web's look by creating a new set of templates and adjusting the &quot;templatedir&quot; configuration directive. If you've created a new template set (perhaps to have SVN::Web's output mimic that of another web based repository browser) then please contribute it back to the maintainers for inclusion in future releases.</p> <h3>New actions</h3>
<p>SVN::Web's design makes it simple to add new actions. See SVN::Web::action for details.</p>
<p>If you've created a new action then please contribute it back to the maintainers for inclusion in future releases.</p>
<p>Some ideas for new actions include:</p>
<dl> 
<dt>help</dt> 
<dd>Would display help to the user.</dd> 
<dt>atom</dt> 
<dd>Similar to the &quot;rss&quot; action, but generating ATOM format output instead.</dd>
</dl>
<p>Or look on CPAN for SVN related modules that could be usefully integrated. Perhaps SVN::Log::Index or SVN::Churn could form the basis of useful actions.</p> <h3>Bug reports and fixes</h3>
<p>Of course, if you discover any bugs in SVN::Web please report them back to the maintainers. It's even more useful if you're able to include a test case that reliably reproduces the bug.</p>
<p>Naturally, fixes for these bugs are even more useful. Please see the &quot;BUGS&quot; in SVN::Web section in SVN::Web for information about reporting bugs.</p>
