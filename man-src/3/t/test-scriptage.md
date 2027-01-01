---
title: "Test::ScriptAge(3)"
name: "test-scriptage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-scriptage/"
description: "Test::ScriptAge – routines relating to the age of Perl scripts"
---

<p>Test::ScriptAge -- routines relating to the age of Perl scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  my $executable_epoch = Test::ScriptAge::our_modification_epoch();
  print encode_utf8('This script was last modified at ' . localtime($executable_epoch) . "\n");
  my $perl_epoch = Test::ScriptAge::perl_modification_epoch();
  print encode_utf8('Perl was last modified at ' . localtime($perl_epoch) . "\n");</code></pre><h2>DESCRIPTION</h2>
<p>Routines to calculated modification times of Perl scripts.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>perl_modification_epoch</dt> 
<dd>Calculate the time our Perl was last modified.</dd> 
<dt>our_modification_epoch</dt> 
<dd>Calculate the time our scripts, including all libraries, was last modified.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
