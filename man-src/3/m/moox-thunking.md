---
title: "MooX::Thunking(3)"
name: "moox-thunking"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-thunking/"
description: "MooX::Thunking – Allow Moo attributes to be \"thunked\""
---

<p>MooX::Thunking – Allow Moo attributes to be &quot;thunked&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  package Thunking;
  use Moo;
  use MooX::Thunking;
  use Types::TypeTiny -all;
  use Types::Standard -all;
  has children =&gt; (
    is =&gt; 'thunked',
    isa =&gt; ArrayRef[InstanceOf['Thunking']],
    required =&gt; 1,
  );
  package main;
  my $obj;
  $obj = Thunking-&gt;new(children =&gt; sub { [$obj] });</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo extension. It allows another value for the &quot;is&quot; parameter to &quot;has&quot; in Moo: &quot;thunked&quot;. If used, this will allow you to transparently provide either a real value for the attribute, or a &quot;CodeLike&quot; in Types::TypeTiny that when called will return such a real value.</p>
<p>Note that in earlier versions of this module (up to 0.06), any &quot;isa&quot; had to pass a &quot;CodeLike&quot;. This is now taken care of by this module. It will continue to do the right thing if no &quot;isa&quot; is supplied.</p> <h2>AUTHOR</h2>
<p>Ed J</p> <h2>LICENCE</h2>
<p>The same terms as Perl itself.</p>
