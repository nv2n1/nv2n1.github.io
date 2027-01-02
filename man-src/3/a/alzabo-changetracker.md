---
title: "Alzabo::ChangeTracker(3)"
name: "alzabo-changetracker"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-changetracker/"
description: "Alzabo::ChangeTracker – Saves a set of changes as callbacks that can be backed out if needed"
---

<p>Alzabo::ChangeTracker – Saves a set of changes as callbacks that can be backed out if needed</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::ChangeTracker;
  my $x = 0;
  my $y = 1;
  sub foo
  {
     my $tracker = Alzabo::ChangeTracker-&gt;new;
     $tracker-&gt;add( sub { $x = 0; } );
     $x = 1;
     bar();
     eval { something; };
     $tracker-&gt;backout if $@;
  }
  sub bar
  {
     my $tracker = Alzabo::ChangeTracker-&gt;new;
     $tracker-&gt;add( sub { $y = 1; } );
     $y = 2;
  }</code></pre><h2>DESCRIPTION</h2>
<p>The trick ...</p>
<p>We only want to have one object of this type at any one time. In addition, only the stack frame that created it should be able to clear it (except through a backout). Why? Here's an example in pseudo-code to help explain it:</p>

<pre> sub foo
 {
   create a tracker;
   store some change info in the tracker;
   call sub bar;
   store some change info in the tracker;
   # point Y
   clear changes in tracker;
 }
 sub bar
 {
   create a tracker; # internally, we really just increment our stack count
   store some change info in the tracker;
   clear changes in tracker; # point X
 }
</pre>
<p>If at point X we were to really clear out the changes, even the changes just from sub bar, we'd have a problem. Because if at point Y, things go to hell and we want to back out the changes, we want to back out the changes from sub foo _AND_ sub bar. However, if bar is also an entry point we want to be able to track changes in bar and clear them from bar.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
