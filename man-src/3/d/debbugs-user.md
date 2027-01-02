---
title: "Debbugs::User(3)"
name: "debbugs-user"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-user/"
description: "Debbugs::User – User settings"
---

<p>Debbugs::User -- User settings</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::User qw(is_valid_user read_usertags write_usertags);
Debbugs::User::is_valid_user($userid);
$u = Debbugs::User::open($userid); $u = Debbugs::User::open(user =&gt; $userid, locked =&gt; 0);
$u = Debbugs::User::open(user =&gt; $userid, locked =&gt; 1); $u-&gt;write();</code></pre><p>$u-&gt;{"tags"} $u-&gt;{"categories"} $u-&gt;{"is_locked"} $u-&gt;{"name"}</p><pre><code>read_usertags(\%ut, $userid); write_usertags(\%ut, $userid);</code></pre><h2>USERTAG FILE FORMAT</h2>
<p>Usertags are in a file which has (roughly) RFC822 format, with stanzas separated by newlines. For example:</p>

<pre> Tag: search
 Bugs: 73671, 392392
 
 Value: priority
 Bug-73671: 5
 Bug-73487: 2
 
 Value: bugzilla
 Bug-72341: http://bugzilla/2039471
 Bug-1022: http://bugzilla/230941
 
 Category: normal
 Cat1: status
 Cat2: debbugs.tasks
 
 Category: debbugs.tasks
 Hidden: yes
 Cat1: debbugs.tasks
 Cat1Options:
  tag=quick
  tag=medium
  tag=arch
  tag=not-for-me
</pre> <h2>EXPORT TAGS</h2>
<dl> 
<dt>:all -- all functions that can be exported</dt> 

</dl> <h2>FUNCTIONS</h2> <h3>usertag_file_from_email</h3>
<pre>     my $filename = usertag_file_from_email($email)
</pre>
<p>Turns an email into the filename where the usertag can be located.</p> <h3>new</h3>
<pre>     my $user = Debbugs::User-&gt;new('foo@bar.com',$lock);
</pre>
<p>Reads the user file associated with 'foo@bar.com' and returns a Debbugs::User object.</p> <h2>OBSOLETE FUNCTIONS</h2> <h3>read_usertags</h3>
<pre>     read_usertags($usertags,$email)
</pre> <h3>write_usertags</h3>
<pre>     write_usertags($usertags,$email);
</pre>
<p>Gets a lock on the usertags, applies the usertags passed, and writes them out.</p> <h2>PRIVATE FUNCTIONS</h2> <h3>_read_stanza</h3>
<pre>     my @stanza = _read_stanza($fh);
</pre>
<p>Reads a single stanza from a filehandle and returns it</p> <h3>_wrap_to_length</h3>
<pre>     _wrap_to_length
</pre>
<p>Wraps a line to a specific length by splitting at commas</p>
