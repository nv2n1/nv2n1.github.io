---
title: "Moo::Role(3)"
name: "moo-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moo-role/"
description: "Moo::Role – Minimal Object Orientation support for Roles"
---

<p>Moo::Role – Minimal Object Orientation support for Roles</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Role;
  use Moo::Role;
  use strictures 2;
  sub foo { ... }
  sub bar { ... }
  has baz =&gt; (
    is =&gt; 'ro',
  );
  1;</code></pre><p>And elsewhere:</p><pre><code>  package Some::Class;
  use Moo;
  use strictures 2;
  # bar gets imported, but not foo
  with 'My::Role';
  sub foo { ... }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Moo::Role&quot; builds upon Role::Tiny, so look there for most of the documentation on how this works (in particular, using &quot;Moo::Role&quot; also enables strict and warnings). The main addition here is extra bits to make the roles more &quot;Moosey;&quot; which is to say, it adds &quot;has&quot;.</p> <h2>IMPORTED SUBROUTINES</h2>
<p>See &quot;IMPORTED SUBROUTINES&quot; in Role::Tiny for all the other subroutines that are imported by this module.</p> <h3>has</h3>
<pre>  has attr =&gt; (
    is =&gt; 'ro',
  );
</pre>
<p>Declares an attribute for the class to be composed into. See &quot;has&quot; in Moo for all options.</p> <h2>CLEANING UP IMPORTS</h2>
<p>Moo::Role cleans up its own imported methods and any imports declared before the &quot;use Moo::Role&quot; statement automatically. Anything imported after &quot;use Moo::Role&quot; will be composed into consuming packages. A package that consumes this role:</p>

<pre>  package My::Role::ID;
  use Digest::MD5 qw(md5_hex);
  use Moo::Role;
  use Digest::SHA qw(sha1_hex);
  requires 'name';
  sub as_md5  { my ($self) = @_; return md5_hex($self-&gt;name);  }
  sub as_sha1 { my ($self) = @_; return sha1_hex($self-&gt;name); }
  1;
</pre>
<p>..will now have a &quot;$self-&gt;sha1_hex()&quot; method available to it that probably does not do what you expect. On the other hand, a call to &quot;$self-&gt;md5_hex()&quot; will die with the helpful error message: &quot;Can't locate object method &quot;md5_hex&quot;&quot;.</p>
<p>See &quot;CLEANING UP IMPORTS&quot; in Moo for more details.</p> <h2>SUPPORT</h2>
<p>See Moo for support and contact information.</p> <h2>AUTHORS</h2>
<p>See Moo for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See Moo for the copyright and license.</p>
