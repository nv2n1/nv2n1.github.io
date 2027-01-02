---
title: "SHARYANTO::File::Flock(3)"
name: "sharyanto-file-flock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-file-flock/"
description: "SHARYANTO::File::Flock – Yet another flock module"
---

<p>SHARYANTO::File::Flock – Yet another flock module</p> <h2>VERSION</h2>
<p>version 0.56</p> <h2>SYNOPSIS</h2>
<pre><code> use SHARYANTO::File::Flock;
 # try to acquire exclusive lock. if fail to acquire lock within 60s, die.
 my $lock = SHARYANTO::File::Flock-&gt;lock($file);
 # explicitly unlock
 $lock-&gt;release;
 # automatically unlock if object is DESTROY-ed.
 undef $lock;</code></pre><h2>DESCRIPTION</h2>
<p>This is yet another flock module. It is a more lightweight alternative to File::Flock with some other differences:</p>
<ul> <li>OO interface only</li> <li>Autoretry (by default for 60s) when trying to acquire lock <p>I prefer this approach to blocking/waiting indefinitely or failing immediately.</p> </li>
</ul> <h2>METHODS</h2> <h3>$lock = SHARYANTO::File::Flock-&gt;lock($path, \%opts)</h3>
<p>Acquire an exclusive lock on $path. $path will be created if not already exists. If $path is already locked by another process, will retry (by default for 60 seconds). Will die if failed to acquire lock.</p>
<p>Will automatically unlock if $lock goes out of scope. Upon unlock, will remove $path if it was created and is still empty (this behavior is the same as File::Flock).</p>
<p>Available options:</p>
<dl> 
<dt>•</dt> 
<dd>retries =&gt; INT (default: 60) <p>Number of retries (equals number of seconds, since retry is done every second).</p> </dd>
</dl> <h3>$lock-&gt;unlock</h3>
<p>Unlock.</p> <h3>$lock-&gt;release</h3>
<p>Synonym for <b>unlock()</b>.</p> <h2>CAVEATS</h2>
<p>Not yet tested on Windows. Some filesystems do not support inode?</p> <h2>SEE ALSO</h2>
<p>File::Flock</p>
<p>File::Flock::Tiny which is also tiny, but does not have the autoremove and autoretry capability which I want. See also: https://github.com/trinitum/perl-File-Flock-Tiny/issues/1</p>
<p><b>flock()</b> Perl function.</p> <h2>AUTHOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Steven Haryanto.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>FUNCTIONS</h2>
<p>None are exported by default, but they are exportable.</p>
