---
title: "MouseX::Getopt::Dashes(3)"
name: "mousex-getopt-dashes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt-dashes/"
description: "MouseX::Getopt::Dashes – This is a version of \"MouseX::Getopt\" which converts underscores in attribute names to dashes when generating command line flags."
---

<h2>NAME MouseX::Getopt::Dashes - convert underscores in attribute names to dashes</h2> <h2>SYNOPSIS</h2>
<pre><code>  package My::App;
  use Mouse;
  with 'MouseX::Getopt::Dashes';
  # Will be called as --some-thingy, not --some_thingy
  has 'some_thingy' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'foo'
  );
  # Will be called as --another_thingy, not --another-thingy
  has 'another_thingy' =&gt; (
      traits   =&gt; [ 'Getopt' ],
      cmd_flag =&gt; 'another_thingy'
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      default  =&gt; 'foo'
  );
  # use as MouseX::Getopt</code></pre><h2>DESCRIPTION</h2>
<p>This is a version of &quot;MouseX::Getopt&quot; which converts underscores in attribute names to dashes when generating command line flags.</p>
<p>You can selectively disable this on a per-attribute basis by supplying a cmd_flag argument with the command flag you'd like for a given attribute. No underscore to dash replacement will be done on the &quot;cmd_flag&quot;.</p>
