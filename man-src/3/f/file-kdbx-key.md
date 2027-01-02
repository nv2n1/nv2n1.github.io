---
title: "File::KDBX::Key(3)"
name: "file-kdbx-key"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-key/"
description: "File::KDBX::Key – A credential that can protect a KDBX file"
---

<p>File::KDBX::Key – A credential that can protect a KDBX file</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>A master key is one or more credentials that can protect a KDBX database. When you encrypt a database with a master key, you will need the master key to decrypt it. <b>Keep your master key safe!</b> If someone gains access to your master key, they can open your database. If you forget or lose any part of your master key, all data in the database is lost.</p>
<p>There are several different types of keys, each implemented as a subclass:</p>
<ul> <li>File::KDBX::Key::Password - Password or passphrase, knowledge of a string of characters</li> <li>File::KDBX::Key::File - Possession of a file (&quot;key file&quot;) with a secret</li> <li>File::KDBX::Key::ChallengeResponse - Possession of a device that responds correctly when challenged</li> <li>File::KDBX::Key::YubiKey - Possession of a YubiKey hardware device (a type of challenge-response)</li> <li>File::KDBX::Key::Composite - One or more keys combined as one</li>
</ul>
<p>A good master key is produced from a high amount of &quot;entropy&quot; (unpredictability). The more entropy the better. Combining multiple keys into a <b>Composite</b> key combines the entropy of each individual key. For example, if you have a weak password and you combine it with other keys, the composite key is stronger than the weak password key by itself. (Of course it's much better to not have any weak components of your master key.)</p>
<p><b>COMPATIBILITY NOTE:</b> Most KeePass implementations are limited in the types and numbers of keys they support. <b>Password</b> keys are pretty much universally supported. <b>File</b> keys are pretty well-supported. Many do not support challenge-response keys. If you are concerned about compatibility, you should stick with one of these well-supported configurations:</p>
<ul> <li>One password</li> <li>One key file</li> <li>Composite of one password and one key file</li>
</ul> <h2>METHODS</h2> <h3>new</h3>
<pre>    $key = File::KDBX::Key-&gt;new({ password =&gt; $password });
    $key = File::KDBX::Key-&gt;new($password);
    $key = File::KDBX::Key-&gt;new({ file =&gt; $filepath });
    $key = File::KDBX::Key-&gt;new(\$file);
    $key = File::KDBX::Key-&gt;new(\*FILE);
    $key = File::KDBX::Key-&gt;new({ composite =&gt; [...] });
    $key = File::KDBX::Key-&gt;new([...]);         # composite key
    $key = File::KDBX::Key-&gt;new({ responder =&gt; \&amp;responder });
    $key = File::KDBX::Key-&gt;new(\&amp;responder);   # challenge-response key
</pre>
<p>Construct a new key.</p>
<p>The primitive used to construct the key is not saved but is immediately converted to a raw encryption key (see &quot;raw_key&quot;).</p>
<p>A File::KDBX::Key::Composite is somewhat special in that it does retain a reference to its component keys, and its raw key is calculated from its components on demand.</p> <h3>init</h3>
<pre>    $key = $key-&gt;init($primitive);
</pre>
<p>Initialize a File::KDBX::Key with a new primitive. Returns itself to allow method chaining.</p> <h3>reload</h3>
<pre>    $key = $key-&gt;reload;
</pre>
<p>Reload a key by re-reading the key source and recalculating the raw key. Returns itself to allow method chaining.</p> <h3>raw_key</h3>
<pre>    $raw_key = $key-&gt;raw_key;
    $raw_key = $key-&gt;raw_key($challenge);
</pre>
<p>Get the raw encryption key. This is calculated based on the primitive(s). The $challenge argument is for challenge-response type keys and is ignored by other types.</p>
<p><b>NOTE:</b> The raw key is sensitive information and so is memory-protected while not being accessed. If you access it, you should memzero or &quot;erase&quot; in File::KDBX::Util it when you're done.</p> <h3>hide</h3>
<pre>    $key = $key-&gt;hide;
</pre>
<p>Put the raw key in memory protection. Does nothing if the raw key is already in memory protection. Returns itself to allow method chaining.</p> <h3>show</h3>
<pre>    $key = $key-&gt;show;
</pre>
<p>Bring the raw key out of memory protection. Does nothing if the raw key is already out of memory protection. Returns itself to allow method chaining.</p> <h3>is_hidden</h3>
<pre>    $bool = $key-&gt;is_hidden;
</pre>
<p>Get whether or not the key's raw secret is currently in memory protection.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
