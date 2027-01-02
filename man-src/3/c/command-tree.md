---
title: "Command::Tree(3)"
name: "command-tree"
section: "3"
letter: "c"
url: "/docs/linux/man/3-command-tree/"
description: "Command::Tree – base class for commands which delegate to a list of sub-commands"
---

<p>Command::Tree -base class for commands which delegate to a list of sub-commands</p> <h2>DESCRIPTION</h2>
<p># in Foo.pm class Foo { is =&gt; 'Command::Tree' };</p>
<p># in Foo/Cmd1.pm class Foo::Cmd1 { is =&gt; 'Command' };</p>
<p># in Foo/Cmd2.pm class Foo::Cmd2 { is =&gt; 'Command' };</p>
<p># in the shell $ foo cmd1 cmd2 $ foo cmd1 $ foo cmd2</p>
