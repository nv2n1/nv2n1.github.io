---
title: "Metabase::User::Profile(3)"
name: "metabase-user-profile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-user-profile/"
description: "Metabase::User::Profile – Metabase report class for user-related facts"
---

<p>Metabase::User::Profile – Metabase report class for user-related facts</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  use Metabase::User::Profile;
  my $profile = Metabase::User::Profile-&gt;create(
    full_name     =&gt; 'John Doe',
    email_address =&gt; 'jdoe@example.com',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Metabase report class encapsulating Facts about a metabase user</p> <h2>USAGE</h2> <h3>The short way</h3>
<pre>  my $profile = Metabase::User::Profile-&gt;create(
    full_name     =&gt; 'John Doe',
    email_address =&gt; 'jdoe@example.com',
  );
</pre> <h3>The long way</h3>
<pre>  my $profile = Metabase::User::Profile-&gt;open(
    resource =&gt; 'metabase:user:b66c7662-1d34-11de-a668-0df08d1878c0'
    creator  =&gt; 'metabase:user:b66c7662-1d34-11de-a668-0df08d1878c0'
  );
  $profile-&gt;add( 'Metabase::User::EmailAddress' =&gt; 'jdoe@example.com' );
  $profile-&gt;add( 'Metabase::User::FullName'     =&gt; 'John Doe' );
    
  $profile-&gt;close;
</pre> <h2>METHODS</h2> <h3>create</h3>
<pre>  my $new_profile = Metabase::User::Profile-&gt;create(%arg);
</pre>
<p>This method creates a new user profile object from the given parameters.</p>
<p>Valid parameters include:</p>

<pre>  full_name      - the user's full name
  email_address  - the user's email address
</pre> <h3>load</h3>
<pre>  my $profile = Metabase::User::Profile-&gt;load($filename);
</pre>
<p>This method loads a profile from disk and returns it.</p> <h3>save</h3>
<pre>  $profile-&gt;save($filename);
</pre>
<p>This method writes out the profile to a file. If the file cannot be written, an exception is raised. If the save is successful, a true value is returned.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
