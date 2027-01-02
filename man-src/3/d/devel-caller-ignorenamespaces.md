---
title: "Devel::Caller::IgnoreNamespaces(3)"
name: "devel-caller-ignorenamespaces"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-caller-ignorenamespaces/"
description: "Devel::Caller::IgnoreNamespaces – make available a magic caller() which can ignore namespaces that you tell it about"
---

<p>Devel::Caller::IgnoreNamespaces – make available a magic caller() which can ignore namespaces that you tell it about</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Bar
    use Devel::Caller::IgnoreNamespaces;
    Devel::Caller::IgnoreNamespaces::register(__PACKAGE__);</code></pre><h2>DESCRIPTION</h2>
<p>If your module should be ignored by <b>caller()</b>, just like Hook::LexWrap is by its magic <b>caller()</b>, then call this module's <b>register()</b> subroutine with its name.</p> <h2>SUBROUTINES</h2> <h3>register('packagename', 'anotherpackage', ...)</h3>
<p>Takes a list of packages that <b>caller()</b> will ignore in future.</p> <h2>BUGS and FEEDBACK</h2>
<p>Please report any bugs using &lt;http://rt.cpan.org&gt;. The best bug reports include a file with a test in it that fails with the current code and will pass once the bug is fixed.</p>
<p>I welcome feedback, especially constructive criticism, by email.</p>
<p>Feature requests are more likely to be accepted if accompanied by a patch and tests.</p> <h2>AUTHORS, COPYRIGHT and LICENCE</h2>
<p>This module is maintained by David Cantrell &lt;david@cantrell.org.uk&gt; and based almost entirely on code by Damian Conway.</p>
<p>Copyright 2001-2008 Damian Conway</p>
<p>Documentation and tests and some code copyright 2009 David Cantrell</p>
<p>You may use, modify and distribute this code under either the Artistic Licence or the GNU GPL version 2. See the ARTISTIC.txt or GPL2.txt files for the full texts of the licences.</p>
