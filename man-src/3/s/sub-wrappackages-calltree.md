---
title: "Sub::WrapPackages::CallTree(3)"
name: "sub-wrappackages-calltree"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-wrappackages-calltree/"
description: "Sub::WrapPackages::CallTree – show a tree of function calls"
---

<p>Sub::WrapPackages::CallTree – show a tree of function calls</p> <h2>DESCRIPTION</h2>
<p>Tool that uses Sub::WrapPackages to show on STDERR a tree of function calls as your code runs, including arguments and a list of return values</p> <h2>SYNOPSIS</h2>
<p>In your code - in a test file, perhaps:</p><pre><code>    use Sub::WrapPackages::CallTree qw(My::App::* And::Another::Namespace)</code></pre><p>Or in your environment:</p><pre><code>    PERL5OPT=-MSub::WrapPackages::CallTree=My::App::*,And::Another::Namespace</code></pre><p>The results will look something like this:</p><pre><code>    Called Sub::WrapPackages::Tests::Victim::foo with: [Sub::WrapPackages::Tests::Victim]
      Called Sub::WrapPackages::Tests::Victim::bar with: [1]
        Called Sub::WrapPackages::Tests::Victim::baz with: [OMG, ROBOTS, 5]
        Return from Sub::WrapPackages::Tests::Victim::baz with: [OMG, ROBOTS, 5]
      Return from Sub::WrapPackages::Tests::Victim::bar with: [OMG, ROBOTS, 5]
    Return from Sub::WrapPackages::Tests::Victim::foo with: [2, OMG, ROBOTS, 5]</code></pre><p>NB that all arguments and return values are stringified for display, as there is no way of nicely displaying a tree of function calls as well as complex data structures, and the tree of function calls is more important.</p><h2>PARAMETERS</h2>
<p>The arguments are the same as those you would pass as the &quot;packages&quot; option to Sub::WrapPackages. The other options have sensible defaults and can not (currently) be set. If you would like to be able to over-ride the defaults please submit a pull request with tests.</p> <h2>BUGS and IMPROVEMENTS</h2>
<p>Please report bugs and submit improvements via Github.</p> <h2>THANKS TO</h2>
<p>Thanks to Will Shepherd, who berated me for cut n pasting the code that implements this all over the place while debugging, and prompting me to wrap it up into a much smaller piece of code that I can splatter all over the place while debugging.</p> <h2>COPYRIGHT and LICENCE</h2>
<p>Copyright 2022 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>CONSPIRACY</h2>
<p>This code is also free-as-in-mason.</p>
