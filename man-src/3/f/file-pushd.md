---
title: "File::pushd(3)"
name: "file-pushd"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-pushd/"
description: "File::pushd – change directory temporarily for a limited scope"
---

<p>File::pushd – change directory temporarily for a limited scope</p> <h2>VERSION</h2>
<p>version 1.016</p> <h2>SYNOPSIS</h2>
<pre><code> use File::pushd;
 chdir $ENV{HOME};
 # change directory again for a limited scope
 {
     my $dir = pushd( '/tmp' );
     # working directory changed to /tmp
 }
 # working directory has reverted to $ENV{HOME}
 # tempd() is equivalent to pushd( File::Temp::tempdir )
 {
     my $dir = tempd();
 }
 # object stringifies naturally as an absolute path
 {
    my $dir = pushd( '/tmp' );
    my $filename = File::Spec-&gt;catfile( $dir, "somefile.txt" );
    # gives /tmp/somefile.txt
 }</code></pre><h2>DESCRIPTION</h2>
<p>File::pushd does a temporary &quot;chdir&quot; that is easily and automatically reverted, similar to &quot;pushd&quot; in some Unix command shells. It works by creating an object that caches the original working directory. When the object is destroyed, the destructor calls &quot;chdir&quot; to revert to the original working directory. By storing the object in a lexical variable with a limited scope, this happens automatically at the end of the scope.</p>
<p>This is very handy when working with temporary directories for tasks like testing; a function is provided to streamline getting a temporary directory from File::Temp.</p>
<p>For convenience, the object stringifies as the canonical form of the absolute pathname of the directory entered.</p>
<p><b>Warning</b>: if you create multiple &quot;pushd&quot; objects in the same lexical scope, their destruction order is not guaranteed and you might not wind up in the directory you expect.</p> <h2>USAGE</h2>
<pre> use File::pushd;
</pre>
<p>Using File::pushd automatically imports the &quot;pushd&quot; and &quot;tempd&quot; functions.</p> <h3>pushd</h3>
<pre> {
     my $dir = pushd( $target_directory );
 }
</pre>
<p>Caches the current working directory, calls &quot;chdir&quot; to change to the target directory, and returns a File::pushd object. When the object is destroyed, the working directory reverts to the original directory.</p>
<p>The provided target directory can be a relative or absolute path. If called with no arguments, it uses the current directory as its target and returns to the current directory when the object is destroyed.</p>
<p>If the target directory does not exist or if the directory change fails for some reason, &quot;pushd&quot; will die with an error message.</p>
<p>Can be given a hashref as an optional second argument. The only supported option is &quot;untaint_pattern&quot;, which is used to untaint file paths involved. It defaults to {qr{^(&quot;&quot; in -+@\w.+)$}}, which is reasonably restrictive (e.g. it does not even allow spaces in the path). Change this to suit your circumstances and security needs if running under taint mode. *Note*: you must include the parentheses in the pattern to capture the untainted portion of the path.</p> <h3>tempd</h3>
<pre> {
     my $dir = tempd();
 }
</pre>
<p>This function is like &quot;pushd&quot; but automatically creates and calls &quot;chdir&quot; to a temporary directory created by File::Temp. Unlike normal File::Temp cleanup which happens at the end of the program, this temporary directory is removed when the object is destroyed. (But also see &quot;preserve&quot;.) A warning will be issued if the directory cannot be removed.</p>
<p>As with &quot;pushd&quot;, &quot;tempd&quot; will die if &quot;chdir&quot; fails.</p>
<p>It may be given a single options hash that will be passed internally to &quot;pushd&quot;.</p> <h3>preserve</h3>
<pre> {
     my $dir = tempd();
     $dir-&gt;preserve;      # mark to preserve at end of scope
     $dir-&gt;preserve(0);   # mark to delete at end of scope
 }
</pre>
<p>Controls whether a temporary directory will be cleaned up when the object is destroyed. With no arguments, &quot;preserve&quot; sets the directory to be preserved. With an argument, the directory will be preserved if the argument is true, or marked for cleanup if the argument is false. Only &quot;tempd&quot; objects may be marked for cleanup. (Target directories to &quot;pushd&quot; are always preserved.) &quot;preserve&quot; returns true if the directory will be preserved, and false otherwise.</p> <h2>DIAGNOSTICS</h2>
<p>&quot;pushd&quot; and &quot;tempd&quot; warn with message &quot;Useless use of File::pushd::<i>%s</i> in void context&quot; if called in void context and the warnings category &quot;void&quot; is enabled.</p>

<pre>  {
    use warnings 'void';
    pushd();
  }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>File::chdir</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/File-pushd/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/File-pushd&gt;</p>

<pre>  git clone https://github.com/dagolden/File-pushd.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Diab Jerius &lt;djerius@cfa.harvard.edu&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by David A Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
