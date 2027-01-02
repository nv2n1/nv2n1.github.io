---
title: "metabase-profile(1)"
name: "metabase-profile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-metabase-profile/"
description: "metabase-profile – create a metabase profile"
---

<p>metabase-profile – create a metabase profile</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  $ metabase-profile
  Enter full name: John Doe
  Enter email address: jdoe@example.com
  Enter password/secret: zqxjkh
  Writing profile to 'metabase_id.json'</code></pre><h2>USAGE</h2>
<p>The metabase-profile program makes it easy to create a user profile for submitting facts and reports to a Metabase server.</p>
<p>Valid options include:</p>

<pre>      --email   ADDRESS   user email address eg &quot;jd@example.com&quot;
      --name    FULLNAME  full user name, eg &quot;John Doe&quot;
  -o, --output  FILENAME  output filename
      --secret  PASSWORD  password for authentication
  -h, --help              print man page
</pre>
<p>If no output file name is given, the default name 'metabase_id.json' will be used. If the output filename (or default) exists, the program will abort rather than overwrite the file. The output file will be in JSON and contain the user profile and the user's shared secret.</p>
<p>Typically, when a Metabase server first receives a report from a new user profile, the shared secret is recorded and will be used to authenticate subsequent submissions. The output should not be shared publicly or made group or world readable.</p>
<p>Use the resulting file according to the instructions of your Metabase client program. You may wish to copy it across computers if you would like to be identified consistently when submitting reports from different locations.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
