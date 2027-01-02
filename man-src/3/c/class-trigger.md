---
title: "Class::Trigger(3)"
name: "class-trigger"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-trigger/"
description: "Class::Trigger – Mixin to add / call inheritable triggers"
---

<p>Class::Trigger – Mixin to add / call inheritable triggers</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Class::Trigger;
  sub foo {
      my $self = shift;
      $self-&gt;call_trigger('before_foo');
      # some code ...
      $self-&gt;call_trigger('middle_of_foo');
      # some code ...
      $self-&gt;call_trigger('after_foo');
  }
  package main;
  Foo-&gt;add_trigger(before_foo =&gt; \&amp;sub1);
  Foo-&gt;add_trigger(after_foo =&gt; \&amp;sub2);
  my $foo = Foo-&gt;new;
  $foo-&gt;foo;            # then sub1, sub2 called
  # triggers are inheritable
  package Bar;
  use base qw(Foo);
  Bar-&gt;add_trigger(before_foo =&gt; \&amp;sub);
  # triggers can be object based
  $foo-&gt;add_trigger(after_foo =&gt; \&amp;sub3);
  $foo-&gt;foo;            # sub3 would appply only to this object</code></pre><h2>DESCRIPTION</h2>
<p>Class::Trigger is a mixin class to add / call triggers (or hooks) that get called at some points you specify.</p> <h2>METHODS</h2>
<p>By using this module, your class is capable of following methods.</p>
<dl> 
<dt>add_trigger</dt> 
<dd> <pre>  Foo-&gt;add_trigger($triggerpoint =&gt; $sub);
  $foo-&gt;add_trigger($triggerpoint =&gt; $sub);
  Foo-&gt;add_trigger( name =&gt; $triggerpoint,
                    callback =&gt; sub {return undef},
                    abortable =&gt; 1); 
  # no further triggers will be called. Undef will be returned.
    </pre> <p>Adds triggers for trigger point. You can have any number of triggers for each point. Each coderef will be passed a reference to the calling object, as well as arguments passed in via call_trigger. Return values will be captured in <i>list context</i>.</p> <p>If add_trigger is called with named parameters and the &quot;abortable&quot; parameter is passed a true value, a false return value from trigger code will stop processing of this trigger point and return a &quot;false&quot; value to the calling code.</p> <p>If &quot;add_trigger&quot; is called without the &quot;abortable&quot; flag, return values will be captured by call_trigger, but failures will be ignored.</p> <p>If &quot;add_trigger&quot; is called as object method, whole current trigger table will be copied onto the object and the new trigger added to that. (The object must be implemented as hash.)</p>  <pre>  my $foo = Foo-&gt;new;
  # this trigger ($sub_foo) would apply only to $foo object
  $foo-&gt;add_trigger($triggerpoint =&gt; $sub_foo);
  $foo-&gt;foo;
  # And not to another $bar object
  my $bar = Foo-&gt;new;
  $bar-&gt;foo;
    </pre> </dd> 
<dt>call_trigger</dt> 
<dd> <pre>  $foo-&gt;call_trigger($triggerpoint, @args);
    </pre> <p>Calls triggers for trigger point, which were added via &quot;add_trigger&quot; method. Each triggers will be passed a copy of the object as the first argument. Remaining arguments passed to &quot;call_trigger&quot; will be passed on to each trigger. Triggers are invoked in the same order they were defined.</p> <p>If there are no &quot;abortable&quot; triggers or no &quot;abortable&quot; trigger point returns a false value, &quot;call_trigger&quot; will return the number of triggers processed.</p> <p>If an &quot;abortable&quot; trigger returns a false value, call trigger will stop execution of the trigger point and return undef.</p> </dd> 
<dt>last_trigger_results</dt> 
<dd> <pre>    my @results = @{ $foo-&gt;last_trigger_results };
    </pre> <p>Returns a reference to an array of the return values of all triggers called for the last trigger point. Results are ordered in the same order the triggers were run.</p> </dd>
</dl> <h2>TRIGGER POINTS</h2>
<p>By default you can make any number of trigger points, but if you want to declare names of trigger points explicitly, you can do it via &quot;import&quot;.</p>

<pre>  package Foo;
  use Class::Trigger qw(foo bar baz);
  package main;
  Foo-&gt;add_trigger(foo  =&gt; \&amp;sub1); # okay
  Foo-&gt;add_trigger(hoge =&gt; \&amp;sub2); # exception
</pre> <h2>FAQ</h2>
<p><b>Acknowledgement:</b> Thanks to everyone at POOP mailing-list (http://poop.sourceforge.net/).</p>
<dl> 
<dt>Q.</dt> 
<dd>This module lets me add subs to be run before/after a specific subroutine is run. Yes?</dd> 
<dt>A.</dt> 
<dd>You put various <b>call_trigger()</b> method in your class. Then your class users can call <b>add_trigger()</b> method to add subs to be run in points just you specify (exactly where you put <b>call_trigger()</b>).</dd> 
<dt>Q.</dt> 
<dd>Are you aware of the perl-aspects project and the Aspect module? Very similar to Class::Trigger by the look of it, but its not nearly as explicit. Its not necessary for <b>foo()</b> to actually say &quot;triggers go *here*&quot;, you just add them.</dd> 
<dt>A.</dt> 
<dd>Yep ;) <p>But the difference with Aspect would be that Class::Trigger is so simple that it's easy to learn, and doesn't require 5.6 or over.</p> </dd> 
<dt>Q.</dt> 
<dd>How does this compare to Sub::Versive, or Hook::LexWrap?</dd> 
<dt>A.</dt> 
<dd>Very similar. But the difference with Class::Trigger would be the explicitness of trigger points. <p>In addition, you can put hooks in any point, rather than pre or post of a method.</p> </dd> 
<dt>Q.</dt> 
<dd>It looks interesting, but I just can't think of a practical example of its use...</dd> 
<dt>A.</dt> 
<dd>(by Tony Bowden) <p>I originally added code like this to Class::DBI to cope with one particular case: auto-upkeep of full-text search indices.</p> <p>So I added functionality in Class::DBI to be able to trigger an arbitrary subroutine every time something happened - then it was a simple matter of setting up triggers on INSERT and UPDATE to reindex that row, and on DELETE to remove that index row.</p> <p>See Class::DBI::mysql::FullTextSearch and its source code to see it in action.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Original idea by Tony Bowden &lt;tony@kasei.com&gt; in Class::DBI.</p>
<p>Code by Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;.</p>
<p>Jesse Vincent added a code to get return values from triggers and abortable flag.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI</p>
