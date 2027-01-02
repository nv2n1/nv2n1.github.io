---
title: "Web::Simple::Role(3)"
name: "web-simple-role"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-simple-role/"
description: "Web::Simple::Role – Define roles for Web::Simple applications"
---

<p>Web::Simple::Role – Define roles for Web::Simple applications</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp;
  use Web::Simple;
  with MyApp::Role;
  sub dispatch_request { ... }</code></pre><p>and in the role:</p><pre><code>  package MyApp::Role;
  use Web::Simple::Role;
  around dispatch_request =&gt; sub {
    my ($orig, $self) = @_;
    return (
      $self-&gt;$orig,
      sub (GET + /baz) { ... }
    );
  };</code></pre><p>Now "MyApp" can also dispatch "/baz"</p><h2>AUTHORS</h2>
<p>See Web::Simple for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See Web::Simple for the copyright and license.</p>
