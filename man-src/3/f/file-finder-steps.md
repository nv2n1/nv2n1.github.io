---
title: "File::Finder::Steps(3)"
name: "file-finder-steps"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-finder-steps/"
description: "File::Finder::Steps – steps for File::Finder"
---

<p>File::Finder::Steps – steps for File::Finder</p> <h2>SYNOPSIS</h2>
<pre><code>  ## See File::Finder for normal use of steps
  ## subclassing example:
  BEGIN {
    package My::File::Finder;
    use base File::Finder;
    sub _steps_class { "My::File::Finder::Steps" }
  }
  BEGIN {
    package My::File::Finder::Steps;
    use base File::Finder::Steps;
    sub bigger_than { # true if bigger than N bytes
      my $self = shift;
      my $bytes = shift;
      return sub {
        -s &gt; $bytes;
      }
    }
  }
  my $over_1k = My::File::Finder-&gt;bigger_than(1024);
  print "Temp files over 1k:\n";
  $over_1k-&gt;ls-&gt;in("/tmp");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;File::Finder::Steps&quot; provide the predicates being tested for &quot;File::Finder&quot;.</p> <h3>STEPS METHODS</h3>
<p>These methods are called on a class or instance to add a &quot;step&quot;. Each step adds itself to a list of steps, returning the new object. This allows you to chain steps together to form a formula.</p>
<p>As in <i>find</i>, the default operator is &quot;and&quot;, and short-circuiting is performed.</p>
<p>Note: the &quot;user&quot;, &quot;nouser&quot;, &quot;group&quot;, &quot;nogroup&quot;, and &quot;ls&quot; methods are not available on Win32 systems.</p>
<dl> 
<dt>or</dt> 
<dd>Like <i>find</i>'s &quot;or&quot;.</dd> 
<dt>left</dt> 
<dd>Like a left parenthesis. Used in nesting pairs with &quot;right&quot;.</dd> 
<dt>right</dt> 
<dd>Like a right parenthesis. Used in nesting pairs with &quot;left&quot;. For example:  <pre>  my $big_or_old = File::Finder
    -&gt;type('f')
      -&gt;left
        -&gt;size(&quot;+100&quot;)-&gt;or-&gt;mtime(&quot;+90&quot;)
      -&gt;right;
  find($big_or_old-&gt;ls, &quot;/tmp&quot;);
    </pre> <p>You need parens because the &quot;or&quot; operator is lower precedence than the implied &quot;and&quot;, for the same reason you need them here:</p>  <pre>  find /tmp -type f '(' -size +100 -o -mtime +90 ')' -print
    </pre> <p>Without the parens, the -type would bind to -size, and not to the choice of -size or -mtime.</p> <p>Mismatched parens will not be found until the formula is used, causing a fatal error.</p> </dd> 
<dt>begin</dt> 
<dd>Alias for &quot;left&quot;.</dd> 
<dt>end</dt> 
<dd>Alias for &quot;right&quot;.</dd> 
<dt>not</dt> 
<dd>Like <i>find</i>'s &quot;!&quot;. Prefix operator, can be placed in front of individual terms or open parens. Can be nested, but what's the point?  <pre>  # list all non-files in /tmp
  File::Finder-&gt;not-&gt;type('f')-&gt;ls-&gt;in(&quot;/tmp&quot;);
    </pre> </dd> 
<dt>true</dt> 
<dd>Always returns true. Useful when a subexpression might fail, but you don't want the overall code to fail:  <pre>  ... -&gt;left-&gt; ...[might return false]... -&gt;or-&gt;true-&gt;right-&gt; ...
    </pre> <p>Of course, this is the <i>find</i> command's idiom of:</p>  <pre>   find .... '(' .... -o -true ')' ...
    </pre> </dd> 
<dt>false</dt> 
<dd>Always returns false.</dd> 
<dt>comma</dt> 
<dd>Like GNU <i>find</i>'s &quot;,&quot;. The result of the expression (or subexpression if in parens) up to this point is discarded, and execution continues afresh. Useful when a part of the expression is needed for its side effects, but shouldn't affect the rest of the &quot;and&quot;-ed chain.  <pre>  # list all files and dirs, but don't descend into CVS dir contents:
  File::Finder-&gt;type('d')-&gt;name('CVS')-&gt;prune-&gt;comma-&gt;ls-&gt;in('.');
    </pre> </dd> 
<dt>follow</dt> 
<dd>Enables symlink following, and returns true.</dd> 
<dt>name(NAME)</dt> 
<dd>True if basename matches NAME, which can be given as a glob pattern or a regular expression object:  <pre>  my $pm_files = File::Finder-&gt;name('*.pm')-&gt;in('.');
  my $pm_files_too = File::Finder-&gt;name(qr/pm$/)-&gt;in('.');
    </pre> </dd> 
<dt>perm(PERMISSION)</dt> 
<dd>Like <i>find</i>'s &quot;-perm&quot;. Leading &quot;-&quot; means &quot;all of these bits&quot;. Leading &quot;+&quot; means &quot;any of these bits&quot;. Value is de-octalized if a leading 0 is present, which is likely only if it's being passed as a string.  <pre>  my $files = File::Finder-&gt;type('f');
  # find files that are exactly mode 644
  my $files_644 = $files-&gt;perm(0644);
  # find files that are at least world executable:
  my $files_world_exec = $files-&gt;perm(&quot;-1&quot;);
  # find files that have some executable bit set:
  my $files_exec = $files-&gt;perm(&quot;+0111&quot;);
    </pre> </dd> 
<dt>type(TYPE)</dt> 
<dd>Like <i>find</i>'s &quot;-type&quot;. All native Perl types are supported. Note that &quot;s&quot; is a socket, mapping to Perl's &quot;-S&quot;, to be consistent with <i>find</i>. Returns true or false, as appropriate.</dd> 
<dt>print</dt> 
<dd>Prints the fullname to &quot;STDOUT&quot;, followed by a newline. Returns true.</dd> 
<dt>print0</dt> 
<dd>Prints the fullname to &quot;STDOUT&quot;, followed by a NUL. Returns true.</dd> 
<dt>fstype</dt> 
<dd>Not implemented yet.</dd> 
<dt>user(USERNAME|UID)</dt> 
<dd>True if the owner is USERNAME or UID.</dd> 
<dt>group(GROUPNAME|GID)</dt> 
<dd>True if the group is GROUPNAME or GID.</dd> 
<dt>nouser</dt> 
<dd>True if the entry doesn't belong to any known user.</dd> 
<dt>nogroup</dt> 
<dd>True if the entry doesn't belong to any known group.</dd> 
<dt>links( +/- N )</dt> 
<dd>Like <i>find</i>'s &quot;-links N&quot;. Leading plus means &quot;more than&quot;, minus means &quot;less than&quot;.</dd> 
<dt>inum( +/- N )</dt> 
<dd>True if the inode number meets the qualification.</dd> 
<dt>size( +/- N [c/k])</dt> 
<dd>True if the file size meets the qualification. By default, N is in half-K blocks. Append a trailing &quot;k&quot; to the number to indicate 1K blocks, or &quot;c&quot; to indicate characters (bytes).</dd> 
<dt>atime( +/- N )</dt> 
<dd>True if access time (in days) meets the qualification.</dd> 
<dt>mtime( +/- N )</dt> 
<dd>True if modification time (in days) meets the qualification.</dd> 
<dt>ctime( +/- N )</dt> 
<dd>True if inode change time (in days) meets the qualification.</dd> 
<dt>exec(@COMMAND)</dt> 
<dd>Forks the child process via system(). Any appearance of &quot;{}&quot; in any argument is replaced by the current filename. Returns true if the child exit status is 0. The list is passed directly to &quot;system&quot;, so if it's a single arg, it can contain &quot;/bin/sh&quot; syntax. Otherwise, it's a pre-parsed command that must be found on the PATH. <p>Note that I couldn't figure out how to horse around with the current directory very well, so I'm using $_ here instead of the more traditional &quot;File::Find::name&quot;. It still works, because we're still chdir'ed down into the directory, but it looks weird on a trace. Trigger &quot;no_chdir&quot; in &quot;find&quot; if you want a traditional <i>find</i> full path.</p>  <pre>  my $f = File::Finder-&gt;exec('ls', '-ldg', '{}');
  find({ no_chdir =&gt; 1, wanted =&gt; $f }, @starting_dirs);
    </pre> <p>Yeah, it'd be trivial for me to add a no_chdir method. Soon.</p> </dd> 
<dt>ok(@COMMAND)</dt> 
<dd>Like &quot;exec&quot;, but displays the command line first, and waits for a response. If the response begins with &quot;y&quot; or &quot;Y&quot;, runs the command. If the command fails, or the response wasn't yes, returns false, otherwise true.</dd> 
<dt>prune</dt> 
<dd>Sets $File::Find::prune, and returns true.</dd> 
<dt>xdev</dt> 
<dd>Not yet implemented.</dd> 
<dt>newer</dt> 
<dd>Not yet implemented.</dd> 
<dt>eval(CODEREF)</dt> 
<dd>Ah yes, the master escape, with extra benefits. Give it a coderef, and it evaluates that code at the proper time. The return value is noted for true/false and used accordingly.  <pre>  my $blaster = File::Finder-&gt;atime(&quot;+30&quot;)-&gt;eval(sub { unlink });
    </pre> <p>But wait, there's more. If the parameter is an object that responds to &quot;as_wanted&quot;, that method is automatically called, hoping for a coderef return. This neat feature allows subroutines to be created and nested:</p>  <pre>  my $old = File::Finder-&gt;atime(&quot;+30&quot;);
  my $big = File::Finder-&gt;size(&quot;+100&quot;);
  my $old_or_big = File::Finder-&gt;eval($old)-&gt;or-&gt;eval($big);
  my $killer = File::Finder-&gt;eval(sub { unlink });
  my $kill_old_or_big = File::Finder-&gt;eval($old_or_big)-&gt;ls-&gt;eval($killer);
  $kill_old_or_big-&gt;in('/tmp');
    </pre> <p>Almost too cool for words.</p> </dd> 
<dt>depth</dt> 
<dd>Like <i>find</i>'s &quot;-depth&quot;. Sets a flag for &quot;as_options&quot;, and returns true.</dd> 
<dt>ls</dt> 
<dd>Like <i>find</i>'s &quot;-ls&quot;. Performs a &quot;ls -dils&quot; on the entry to &quot;STDOUT&quot; (without forking), and returns true.</dd> 
<dt>tar</dt> 
<dd>Not yet implemented.</dd> 
<dt>[n]cpio</dt> 
<dd>Not yet implemented.</dd> 
<dt>ffr($ffr_object)</dt> 
<dd>Incorporate a &quot;File::Find::Rule&quot; object as a step. Note that this must be a rule object, and not a result, so don't call or pass &quot;in&quot;. For example, using &quot;File::Find::Rule::ImageSize&quot; to define a predicate for image files that are bigger than a megapixel in my friends folder, I get:  <pre>  require File::Finder;
  require File::Find::Rule;
  require File::Find::Rule::ImageSize;
  my $ffr = File::Find::Rule-&gt;file-&gt;image_x('&gt;1000')-&gt;image_y('&gt;1000');
  my @big_friends = File::Finder-&gt;ffr($ffr)
    -&gt;in(&quot;/Users/merlyn/Pictures/Sorted/Friends&quot;);
    </pre> </dd> 
<dt>contains(pattern)</dt> 
<dd>True if the file contains &quot;pattern&quot; (either a literal string treated as a regex, or a true regex object).  <pre>  my $plugh_files = File::Finder-&gt;type('f')-&gt;contains(qr/plugh/);
    </pre> <p>Searching is performed on a line-by-line basis, respecting the current value of $/.</p> </dd>
</dl> <h3>EXTENDING</h3>
<p>A step consists of a compile-time and a run-time component.</p>
<p>During the creation of a &quot;File::Finder&quot; object, step methods are called as if they were methods against the slowly-growing &quot;File::Finder&quot; instance, including any additional parameters as in a normal method call. The step is expected to return a coderef (possibly a closure) to be executed at run-time.</p>
<p>When a &quot;File::Finder&quot; object is being evaluated as the &quot;File::Find&quot; &quot;wanted&quot; routine, the collected coderefs are evaluated in sequence, again as method calls against the &quot;File::Finder&quot; object. No additional parameters are passed. However, the normal &quot;wanted&quot; values are available, such as $_, $File::Find::name, and so on. The &quot;_&quot; pseudo-handle has been set properly, so you can safely use &quot;-X&quot; filetests and &quot;stat&quot; against the pseudo-handle. The routine is expected to return a true/false value, which becomes the value of the step.</p>
<p>Although a &quot;File::Finder&quot; object is passed both to the compile-time invocation and the resulting run-time invocation, only the &quot;options&quot; self-hash element is properly duplicated through the cloning process. Do not be tempted to add additional self-hash elements without overriding &quot;File::Finder&quot;'s &quot;_clone&quot;. Instead, pass values from the compile-time phase to the run-time phase using closure variables, as shown in the synopsis.</p>
<p>For simplicity, you can also just mix-in your methods to the existing &quot;File::Finder::Steps&quot; class, rather than subclassing both classes as shown above. However, this may result in conflicting implementations of a given step name, so beware.</p> <h2>SEE ALSO</h2>
<p>File::Finder</p> <h2>BUGS</h2>
<p>None known yet.</p> <h2>AUTHOR</h2>
<p>Randal L. Schwartz, &lt;merlyn@stonehenge.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003,2004 by Randal L. Schwartz, Stonehenge Consulting Services, Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
