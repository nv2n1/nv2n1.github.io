---
title: "Env::Path(3)"
name: "env-path"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-path/"
description: "Env::Path – Advanced operations on path variables"
---

<p>Env::Path – Advanced operations on path variables</p> <h2>SYNOPSIS</h2>
<pre><code>  use Env::Path;
  # basic usage
  my $manpath = Env::Path-&gt;MANPATH;
  $manpath-&gt;Append('/opt/samba/man');
  for ($manpath-&gt;List) { print $_, "\n" };
  # similar to above using the "implicit object" shorthand
  Env::Path-&gt;MANPATH;
  MANPATH-&gt;Append('/opt/samba/man');
  for (MANPATH-&gt;List) { print $_, "\n" };
  # one-shot use
  Env::Path-&gt;PATH-&gt;Append('/usr/sbin');
  # Windows-ish example
  use Env::Path qw(PATH);
  PATH-&gt;Append('C:\\Program Files\\Debugging Tools for Windows');
  print "$_\n" for (PATH-&gt;List);
  # change instances of /usr/local/bin to an architecture-specific dir
  Env::Path-&gt;PATH-&gt;Replace('/usr/local/bin', "/usr/local/$ENV{PLATFORM}/bin");
  # more complex use (different names for same semantics)
  my $libpath;
  if ($^O =~ /aix/) {
      $libpath = Env::Path-&gt;LIBPATH;
  } else {
      $libpath = Env::Path-&gt;LD_LIBRARY_PATH;
  }
  $libpath-&gt;Assign(qw(/usr/lib /usr/openwin/lib));
  $libpath-&gt;Prepend('/usr/ucblib') unless $libpath-&gt;Contains('/usr/ucblib');
  $libpath-&gt;InsertAfter('/usr/ucblib', '/xx/yy/zz');
  $libpath-&gt;Uniqify;
  $libpath-&gt;DeleteNonexistent;
  $libpath-&gt;Remove('/usr/local/lib');
  print $libpath-&gt;Name, ":";
  for ($libpath-&gt;List) { print " $_" };
  print "\n";
  # simplest usage: bless all existing EV's as Env::Path objects
  use Env::Path ':all';
  my @cats = PATH-&gt;Whence('cat*');
  print "@cats\n";</code></pre><h2>DESCRIPTION</h2>
<p>Env::Path presents an object-oriented interface to <i>path variables</i>, defined as that subclass of <i>environment variables</i> which name an ordered list of filesystem elements separated by a platform-standard <i>separator</i> (typically ':' on UNIX and ';' on Windows).</p>
<p>Of course, core Perl constructs such</p>

<pre>  $ENV{PATH} .= &quot;:/usr/local/bin&quot;;
</pre>
<p>will suffice for most uses. Env::Path is for the others; cases where you need to insert or remove interior path entries, strip redundancies, operate on a pathvar without having to know whether the current platform uses &quot;:&quot; or &quot;;&quot;, operate on a pathvar which may have a different name on different platforms, etc.</p>
<p>The OO interface is slightly unusual in that the environment variable is itself the object and the constructor is Env::Path-&gt;<b>AUTOLOAD()</b>; thus</p>

<pre>    Env::Path-&gt;MANPATH;
</pre>
<p>will bless $ENV{MANPATH} into its package while leaving it otherwise unmodified (with the exception of possible autovivification). Unlike most objects, this is a scalar and thus can have only one attribute; its value.</p>
<p>In other words, Env::Path simply defines a set of methods a path variable may call on itself without changing the variable's value or other semantics.</p>
<p>Also, while the object reference may be assigned and used in the normal style</p>

<pre>    my $path = Env::Path-&gt;CLASSPATH;
    $path-&gt;Append('/opt/foo/classes.jar');
</pre>
<p>a shorthand is also available:</p>

<pre>    Env::Path-&gt;CLASSPATH;
    CLASSPATH-&gt;Append('/opt/foo/classes.jar');
</pre>
<p>I.e. the name of the path variable may be used as a proxy for its object reference. This may be done at 'use' time too:</p>

<pre>    use Env::Path qw(PATH CLASSPATH);   # or qw(:all) to bless all EV's
    CLASSPATH-&gt;Append('/opt/foo/classes.jar');
</pre>
<p>The design is intended to make use of this module as lightweight as possible. Rather than creating a new object to manage an environment variable, the environment variable is provided a set of methods for self-modification but is otherwise left undisturbed and can be used in all normal ways.</p> <h3>CLASS METHODS</h3>
<ul> <li>&lt;CONSTRUCTOR&gt; <p>The constructor may have any name; it's assumed to name a <i>path</i> <i>variable</i> as defined above. Returns the object reference.</p> </li> <li>PathSeparator <p>Returns or sets the platform-specific path separator character, by default <i>:</i> on open platforms and <i>;</i> on monopolistic ones.</p> </li>
</ul> <h3>INSTANCE METHODS</h3>
<p>Unless otherwise indicated these methods return the object reference, allowing method calls to be strung together. All methods which take lists join them together using the value of &quot;Env::Path-&gt;PathSeparator&quot;.</p>
<ul> <li>Name <p>Returns the name of the pathvar.</p> </li> <li>Contains <p>Returns true iff the specified entry is present in the pathvar.</p> </li> <li>Assign <p>Takes a list and sets the pathvar to that value, separated by the current PathSeparator.</p> </li> <li>List <p>Returns the current path in list format.</p> </li> <li>Prepend <p>For each entry in the supplied list, removes it from the pathvar if present and prepends it, thus ensuring that it's present exactly once and at the front.</p> </li> <li>Append <p>Analogous to Prepend.</p> </li> <li>InsertBefore <p>Takes a &lt;dirname&gt; and a list, inserts the list just before the first instance of the &lt;dirname&gt;. If <i>dirname</i> is not found, works just like <i>Prepend</i>. As with <i>Prepend</i>, duplicates of the supplied entries are removed.</p> </li> <li>InsertAfter <p>Analogous to <i>InsertBefore</i></p> </li> <li>Remove <p>Removes the specified entries from the path.</p> </li> <li>Replace <p>Takes a /pattern/ and a list. Traverses the path and replaces all entries which match the pattern with the concatenated list entries.</p> </li> <li>ListNonexistent <p>Returns a list of all entries which do not exist as filesystem entities.</p> </li> <li>DeleteNonexistent <p>Removes from the path all entries which do not exist as filesystem entities.</p> </li> <li>Uniqify <p>Removes redundant entries (the 2nd through nth instances of each entry).</p> </li> <li>Whence <p>Takes a pattern and returns an ordered list of all filenames found along the path which match it and are executable.</p> </li> <li>Shell <p>Returns a string suitable for passing to a shell which would set and export the pathvar to its current value within the shell context.</p> </li>
</ul> <h2>NOTES</h2>
<ul> <li>No provision is made for path variables which are not also environment variables, a situation which is technically possible but quite rare.</li> <li>Except where necessary no assumption is made that path entries should be directories, because pathvars like CLASSPATH may contain &quot;virtual dirs&quot; such as zip/jar files. For instance the <i>DeleteNonexistent</i> method does not remove entries which are files. In Perl terms the test applied is &quot;-e&quot;, not &quot;-d&quot;.</li> <li>The shorthand notation for pathvar <i>FOO</i> is implemented by hacking <i></i><i>@FOO::ISA</i><i></i>, so there's a slight risk of namespace collision if your code also creates packages with all-upper-case names. No packages are created unless the shorthand notation is employed.</li> <li>There's some cute code in the Env module by Gregor N. Purdy for splitting pathvars into arrays using ties. I'd love to be able to take advantage of that, and it pains me to do the same thing (and not as well) here rather than using Env. Unfortunately it's a newish feature (5.6.0? 5.005? 5.6.1?) in Env and I don't want Env::Path to be &quot;tied&quot; to the very latest Perls.</li>
</ul> <h2>WORKS ON</h2>
<p>UNIX and Windows.</p> <h2>AUTHOR</h2>
<p>David Boyce &lt;dsbperl AT boyski.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2001 David Boyce. All rights reserved. This Perl program is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlobj/">perlobj</a></b>(1), <b>Env::Array</b>(3), <b><a href="/docs/linux/man/3-env/">Env</a></b>(3)</p>
