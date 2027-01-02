---
title: "Dancer::Config::Object(3)"
name: "dancer-config-object"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-config-object/"
description: "Dancer::Config::Object – Access the config via methods instead of hashrefs"
---

<p>Dancer::Config::Object – Access the config via methods instead of hashrefs</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>If &quot;strict_config&quot; is set to a true value in the configuration, the config() subroutine will return an object instead of a hashref. Instead of this:</p>

<pre> my $serializer = config-&gt;{serializer};
 my $username   = config-&gt;{auth}{username};
</pre>
<p>You get this:</p>

<pre> my $serializer = config-&gt;serializer;
 my $username   = config-&gt;auth-&gt;username;
</pre>
<p>This helps to prevent typos. If you mistype a configuration name:</p>

<pre> my $pass = config-&gt;auth-&gt;pass;
</pre>
<p>An exception will be thrown, tell you it can't find the method name, but listing available methods:</p>

<pre> Can't locate config attribute &quot;pass&quot;.
 Available attributes: password, username
</pre>
<p>If the hash key cannot be converted into a proper method name, you can still access it via a hash reference:</p>

<pre> my $some_value = config-&gt;{'99_bottles'};
</pre>
<p>And call methods on it, if possible:</p>

<pre> my $sadness = config-&gt;{'99_more_bottles'}-&gt;last_bottle;
</pre>
<p>Hash keys pointing to hash references will in turn have those &quot;objectified&quot;. Arrays will still be returned as array references. However, hashrefs inside of the array refs may still have their keys allowed as methods:</p>

<pre> my $some_value = config-&gt;some_list-&gt;[1]-&gt;host;
</pre> <h2>METHOD NAME DEFINITION</h2>
<p>We use the following regular expression to determine if a hash key qualifies as a method:</p>

<pre> /^[[:alpha:]_][[:word:]]*$/;
</pre>
<p>Note that this means &quot;naïve&quot; (note the dots over the i) can be a method name, but unless you &quot;use utf8;&quot; to declare that your source code is UTF-8, you may have disappointing results calling &quot;config-&gt;naïve&quot;. Further, depending on your version of Perl and the software to read your config file ... well, you get the idea. We recommend sticking with ASCII identifiers if you wish your code to be portable.</p>
<p>Patches/suggestions welcome.</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@cpan.org&gt; and others, see the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Dancer and Dancer::Config.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
