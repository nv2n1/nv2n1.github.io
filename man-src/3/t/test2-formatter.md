---
title: "Test2::Formatter(3)"
name: "test2-formatter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-formatter/"
description: "Test2::Formatter – Namespace for formatters."
---

<p>Test2::Formatter – Namespace for formatters.</p> <h2>DESCRIPTION</h2>
<p>This is the namespace for formatters. This is an empty package.</p> <h2>CREATING FORMATTERS</h2>
<p>A formatter is any package or object with a &quot;write($event, $num)&quot; method.</p>

<pre>    package Test2::Formatter::Foo;
    use strict;
    use warnings;
    sub write {
        my $self_or_class = shift;
        my ($event, $assert_num) = @_;
        ...
    }
    sub hide_buffered { 1 }
    sub terminate { }
    sub finalize { }
    sub supports_tables { return $BOOL }
    sub new_root {
        my $class = shift;
        ...
        $class-&gt;new(@_);
    }
    1;
</pre>
<p>The &quot;write&quot; method is a method, so it either gets a class or instance. The two arguments are the $event object it should record, and the $assert_num which is the number of the current assertion (ok), or the last assertion if this event is not itself an assertion. The assertion number may be any integer 0 or greater, and may be undefined in some cases.</p>
<p>The hide_buffered() method must return a boolean. This is used to tell buffered subtests whether or not to send it events as they are being buffered. See &quot;run_subtest(...)&quot; in Test2::API for more information.</p>
<p>The &quot;terminate&quot; and &quot;finalize&quot; methods are optional methods called that you can implement if the format you're generating needs to handle these cases, for example if you are generating XML and need close open tags.</p>
<p>The &quot;terminate&quot; method is called when an event's &quot;terminate&quot; method returns true, for example when a Test2::Event::Plan has a 'skip_all' plan, or when a Test2::Event::Bail event is sent. The &quot;terminate&quot; method is passed a single argument, the Test2::Event object which triggered the terminate.</p>
<p>The &quot;finalize&quot; method is always the last thing called on the formatter, <i>except when </i><i>&quot;terminate&quot;</i><i> is called for a Bail event</i>. It is passed the following arguments:</p>
<p>The &quot;supports_tables&quot; method should be true if the formatter supports directly rendering table data from the &quot;info&quot; facets. This is a newer feature and many older formatters may not support it. When not supported the formatter falls back to rendering &quot;detail&quot; instead of the &quot;table&quot; data.</p>
<p>The &quot;new_root&quot; method is used when constructing a root formatter. The default is to just delegate to the regular new() method, most formatters can ignore this.</p>
<ul> <li>The number of tests that were planned</li> <li>The number of tests actually seen</li> <li>The number of tests which failed</li> <li>A boolean indicating whether or not the test suite passed</li> <li>A boolean indicating whether or not this call is for a subtest</li>
</ul>
<p>The &quot;new_root&quot; method is called when &quot;Test2::API::Stack&quot; Initializes the root hub for the first time. Most formatters will simply have this call &quot;$class-&gt;new&quot;, which is the default behavior. Some formatters however may want to take extra action during construction of the root formatter, this is where they can do that.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
