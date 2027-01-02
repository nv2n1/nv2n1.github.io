---
title: "Test::MockModule(3)"
name: "test-mockmodule"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockmodule/"
description: "Test::MockModule – Override subroutines in a module for unit testing"
---

<p>Test::MockModule – Override subroutines in a module for unit testing</p> <h2>SYNOPSIS</h2>
<pre><code>        use Module::Name;
        use Test::MockModule;
        {
                my $module = Test::MockModule-&gt;new('Module::Name');
                $module-&gt;mock('subroutine', sub { ... });
                Module::Name::subroutine(@args); # mocked
                # Same effect, but this will die() if other_subroutine()
                # doesn't already exist, which is often desirable.
                $module-&gt;redefine('other_subroutine', sub { ... });
                # This will die() if another_subroutine() is defined.
                $module-&gt;define('another_subroutine', sub { ... });
        }
        {
                # you can also chain new/mock/redefine/define
                Test::MockModule-&gt;new('Module::Name')
                -&gt;mock( one_subroutine =&gt; sub { ... })
                -&gt;redefine( other_subroutine =&gt; sub { ... } )
                -&gt;define( a_new_sub =&gt; 1234 );
        }
        Module::Name::subroutine(@args); # original subroutine
        # Working with objects
        use Foo;
        use Test::MockModule;
        {
                my $mock = Test::MockModule-&gt;new('Foo');
                $mock-&gt;mock(foo =&gt; sub { print "Foo!\n"; });
                my $foo = Foo-&gt;new();
                $foo-&gt;foo(); # prints "Foo!\n"
        }
    # If you want to prevent noop and mock from working, you can
    # load Test::MockModule in strict mode.
    use Test::MockModule qw/strict/;
    my $module = Test::MockModule-&gt;new('Module::Name');
    # Redefined the other_subroutine or dies if it's not there.
    $module-&gt;redefine('other_subroutine', sub { ... });
    # Dies since you specified you wanted strict mode.
    $module-&gt;mock('subroutine', sub { ... });
    # Turn strictness off in this lexical scope
    {
        use Test::MockModule 'nostrict';
        # -&gt;mock() works now
        $module-&gt;mock('subroutine', sub { ... });
    }
        # Assure strict is ALWAYS used.
        use Test::MockModule 'global-strict';
    # Back in the strict scope, so mock() dies here
    $module-&gt;mock('subroutine', sub { ... });</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Test::MockModule&quot; lets you temporarily redefine subroutines in other packages for the purposes of unit testing.</p>
<p>A &quot;Test::MockModule&quot; object is set up to mock subroutines for a given module. The object remembers the original subroutine so it can be easily restored. This happens automatically when all MockModule objects for the given module go out of scope, or when you unmock() the subroutine.</p> <h2>STRICT MODE</h2>
<p>One of the weaknesses of testing using mocks is that the implementation of the interface that you are mocking might change, while your mocks get left alone. You are not now mocking what you thought you were, and your mocks might now be hiding bugs that will only be spotted in production. To help prevent this you can load Test::MockModule in 'strict' mode:</p>

<pre>    use Test::MockModule qw(strict);
</pre>
<p>This will disable use of the mock() method, making it a fatal runtime error. You should instead define mocks using redefine(), which will only mock things that already exist and die if you try to redefine something that doesn't exist.</p>
<p>Strictness is lexically scoped, so you can do this in one file:</p>

<pre>    use Test::MockModule qw(strict);
    
    ...-&gt;redefine(...);
</pre>
<p>and this in another:</p>

<pre>    use Test::MockModule; # the default is nostrict
    ...-&gt;mock(...);
</pre>
<p>You can even mix n match at different places in a single file thus:</p>

<pre>    use Test::MockModule qw(strict);
    # here mock() dies
    {
        use Test::MockModule qw(nostrict);
        # here mock() works
    }
    # here mock() goes back to dieing
    use Test::MockModule qw(nostrict);
    # and from here on mock() works again
</pre>
<p>NB that strictness must be defined at compile-time, and set using &quot;use&quot;. If you think you're going to try and be clever by calling Test::MockModule's import() method at runtime then what happens in undefined, with results differing from one version of perl to another. What larks!</p> <h2>GLOBAL STRICT MODE</h2>
<p>If your particular test suite needs to assure that no developer ever accidentally turns off strict, this is the mode for you</p>

<pre>        use Test::MockModule 'global-strict';
</pre>
<p>Setting this mode will cause any later invocation of nostrict to fail on compile. Further, any use of mock at runtime will die if the 'nostrict' mode was invoked prior to global-strict being initially set. While this seems like it might be overkill, this can be important as the number of simultaneous developers increases over time.</p> <h2>METHODS</h2>
<dl> 
<dt>new($package[, %options])</dt> 
<dd>Returns a singleton-per-package mock object. Two calls to &quot;Test::MockModule-&gt;new('Foo')&quot; return the same object as long as the first one is still alive; this preserves the long-standing pre-v0.181 contract that the documented &quot;$mock-&gt;original&quot; from-inside-closure pattern depends on (see GH #83). <p>Pass &quot;distinct =&gt; 1&quot; to opt into the v0.181 GH #48 semantics -- each call returns a fresh object, multiple mock objects coexist on the same package, and the per-sub stack handles multi-mock layering:</p>  <pre>        my $m1 = Test::MockModule-&gt;new('Module::Name', distinct =&gt; 1);
        my $m2 = Test::MockModule-&gt;new('Module::Name', distinct =&gt; 1);
        # $m1 and $m2 are independent. Tests that need this layering must
        # opt in explicitly.
    </pre> <p>Under &quot;distinct&quot; mode the most recent &quot;mock&quot;/&quot;redefine&quot; call wins regardless of stack position; when a mock object is destroyed, the layer below it on the stack is reactivated; when all mock objects for a subroutine are destroyed, the original subroutine is restored.</p> <p>If there is no $VERSION defined in $package, the module will be automatically loaded. You can override this behaviour by setting the &quot;no_auto&quot; option:</p>  <pre>        my $mock = Test::MockModule-&gt;new('Module::Name', no_auto =&gt; 1);
    </pre> <p><b>GH #83 caveat for distinct mode</b>: a closure that captures $mock (typically by calling &quot;$mock-&gt;original(...)&quot; inside the mock body) prevents &quot;DESTROY&quot; from firing when $mock goes out of scope, so the mock leaks past its lexical scope. The default (singleton) mode makes this leak harmless by re-using the same object on subsequent new() calls. Under &quot;distinct =&gt; 1&quot;, prefer the class-method form &quot;Test::MockModule-&gt;original_for($pkg, $sub)&quot; from inside closures so they capture only strings, or capture &quot;$mock-&gt;original(...)&quot; in a lexical <b>before</b> calling mock().</p> </dd> 
<dt><b>get_package()</b></dt> 
<dd>Returns the target package name for the mocked subroutines</dd> 
<dt>is_mocked($subroutine)</dt> 
<dd>Returns a boolean value indicating whether or not the subroutine is currently mocked</dd> 
<dt><b>mocked_subs()</b></dt> 
<dd>Returns a sorted list of the subroutine names that are currently mocked for this module. Useful for debugging complex test setups.  <pre>        my $mock = Test::MockModule-&gt;new('Module::Name');
        $mock-&gt;mock('foo', sub { 1 });
        $mock-&gt;mock('bar', sub { 2 });
        my @mocked = $mock-&gt;mocked_subs; # ('bar', 'foo')
    </pre> </dd> 
<dt>mock($subroutine =&gt; \&amp;coderef)</dt> 
<dd>Temporarily replaces one or more subroutines in the mocked module. A subroutine can be mocked with a code reference or a scalar. A scalar will be recast as a subroutine that returns the scalar. <p>Returns the current &quot;Test::MockModule&quot; object, so you can chain new with mock.</p>  <pre>        my $mock = Test::MockModule-&gt;new(...)-&gt;mock(...);
    </pre> <p>The following statements are equivalent:</p>  <pre>        $module-&gt;mock(purge =&gt; 'purged');
        $module-&gt;mock(purge =&gt; sub { return 'purged'});
    </pre> <p>When dealing with references, things behave slightly differently. The following statements are <b>NOT</b> equivalent:</p>  <pre>        # Returns the same arrayref each time, with the localtime() at time of mocking
        $module-&gt;mock(updated =&gt; [localtime()]);
        # Returns a new arrayref each time, with up-to-date localtime() value
        $module-&gt;mock(updated =&gt; sub { return [localtime()]});
    </pre> <p>The following statements are in fact equivalent:</p>  <pre>        my $array_ref = [localtime()]
        $module-&gt;mock(updated =&gt; $array_ref)
        $module-&gt;mock(updated =&gt; sub { return $array_ref });
    </pre> <p>However, &quot;undef&quot; is a special case. If you mock a subroutine with &quot;undef&quot; it will install an empty subroutine</p>  <pre>        $module-&gt;mock(purge =&gt; undef);
        $module-&gt;mock(purge =&gt; sub { });
    </pre> <p>rather than a subroutine that returns &quot;undef&quot;:</p>  <pre>        $module-&gt;mock(purge =&gt; sub { undef });
    </pre> <p>You can call mock() for the same subroutine many times, but when you call unmock(), the original subroutine is restored (not the last mocked instance).</p> <p><b>MOCKING + EXPORT</b></p> <p>If you are trying to mock a subroutine exported from another module, this may not behave as you initially would expect, since Test::MockModule is only mocking at the target module, not anything importing that module. If you mock the local package, or use a fully qualified function name, you will get the behavior you desire:</p>  <pre>        use Test::MockModule;
        use Test::More;
        use POSIX qw/strftime/;
        my $posix = Test::MockModule-&gt;new(&quot;POSIX&quot;);
        $posix-&gt;mock(&quot;strftime&quot;, &quot;Yesterday&quot;);
        is strftime(&quot;%D&quot;, localtime(time)), &quot;Yesterday&quot;, &quot;`strftime` was mocked successfully&quot;; # Fails
        is POSIX::strftime(&quot;%D&quot;, localtime(time)), &quot;Yesterday&quot;, &quot;`strftime` was mocked successfully&quot;; # Succeeds
        my $main = Test::MockModule-&gt;new(&quot;main&quot;, no_auto =&gt; 1);
        $main-&gt;mock(&quot;strftime&quot;, &quot;today&quot;);
        is strftime(&quot;%D&quot;, localtime(time)), &quot;today&quot;, &quot;`strftime` was mocked successfully&quot;; # Succeeds
    </pre> <p>If you are trying to mock a subroutine that was exported into a module that you're trying to test, rather than mocking the subroutine in its originating module, you can instead mock it in the module you are testing:</p>  <pre>        package MyModule;
        use POSIX qw/strftime/;
        sub minus_twentyfour
        {
                return strftime(&quot;%a, %b %d, %Y&quot;, localtime(time - 86400));
        }
        package main;
        use Test::More;
        use Test::MockModule;
        my $posix = Test::MockModule-&gt;new(&quot;POSIX&quot;);
        $posix-&gt;mock(&quot;strftime&quot;, &quot;Yesterday&quot;);
        is MyModule::minus_twentyfour(), &quot;Yesterday&quot;, &quot;`minus-twentyfour` got mocked&quot;; # fails
        my $mymodule = Test::MockModule-&gt;new(&quot;MyModule&quot;, no_auto =&gt; 1);
        $mymodule-&gt;mock(&quot;strftime&quot;, &quot;Yesterday&quot;);
        is MyModule::minus_twentyfour(), &quot;Yesterday&quot;, &quot;`minus-twentyfour` got mocked&quot;; # succeeds
    </pre> </dd> 
<dt>redefine($subroutine)</dt> 
<dd>The same behavior as mock(), but this will preemptively check to be sure that all passed subroutines actually exist. This is useful to ensure that if a mocked module's interface changes the test doesn't just keep on testing a code path that no longer behaves consistently with the mocked behavior. <p>Note that redefine is also now checking if one of the parent provides the sub and will not die if it's available in the chain.</p> <p>Returns the current &quot;Test::MockModule&quot; object, so you can chain new with redefine.</p>  <pre>        my $mock = Test::MockModule-&gt;new(...)-&gt;redefine(...);
    </pre> </dd> 
<dt>define($subroutine)</dt> 
<dd>The reverse of redefine, this will fail if the passed subroutine exists. While this use case is rare, there are times where the perl code you are testing is inspecting a package and adding a missing subroutine is actually what you want to do. <p>By using define, you're asserting that the subroutine you want to be mocked should not exist in advance.</p> <p>Note: define does not check for inheritance like redefine.</p> <p>Returns the current &quot;Test::MockModule&quot; object, so you can chain new with define.</p>  <pre>        my $mock = Test::MockModule-&gt;new(...)-&gt;define(...);
    </pre> </dd> 
<dt>original($subroutine)</dt> 
<dd>Returns the original (unmocked) subroutine. If the subroutine is not currently mocked, returns the existing subroutine directly instead of warning. This makes it safe to call original() before or after mocking. <p>Here is a sample how to wrap a function with custom arguments using the original subroutine. This is useful when you cannot (do not) want to alter the original code to abstract one hardcoded argument pass to a function.</p>  <pre>        package MyModule;
        sub sample {
                return get_path_for(&quot;/a/b/c/d&quot;);
        }
        sub get_path_for {
                ... # anything goes there...
        }
        package main;
        use Test::MockModule;
        my $mock = Test::MockModule-&gt;new(&quot;MyModule&quot;);
        # capture the original before mocking to avoid closing over $mock
        my $orig_get_path = $mock-&gt;original(&quot;get_path_for&quot;);
        # replace all calls to get_path_for using a different argument
        $mock-&gt;redefine(&quot;get_path_for&quot;, sub {
                return $orig_get_path-&gt;(&quot;/my/custom/path&quot;);
        });
        # or
        my $orig_get_path = $mock-&gt;original(&quot;get_path_for&quot;);
        $mock-&gt;redefine(&quot;get_path_for&quot;, sub {
                my $path = shift;
                if ( $path &amp;&amp; $path eq &quot;/a/b/c/d&quot; ) {
                        # only alter calls with path set to &quot;/a/b/c/d&quot;
                        return $orig_get_path-&gt;(&quot;/my/custom/path&quot;);
                } else { # preserve the original arguments
                        return $orig_get_path-&gt;($path, @_);
                }
        });
    </pre> </dd> 
<dt>original_for($package, $subroutine)</dt> 
<dd>Class-method counterpart to original(). Returns the truly-original coderef for &quot;$package::$subroutine&quot; from the per-package registry, or the live sub via the symbol table if not currently mocked. Returns &quot;undef&quot; if no sub by that name exists. Croaks on invalid package or sub names. <p>The motivating use case is letting closures reach the original sub without capturing $mock -- the closure-capture pattern that drives the GH #83 leak under &quot;distinct =&gt; 1&quot; mode:</p>  <pre>        my $mock = Test::MockModule-&gt;new('MyModule', distinct =&gt; 1);
        $mock-&gt;mock('greet', sub {
                # Closure captures only strings -- $mock can be GC'd at scope end
                return Test::MockModule
                        -&gt;original_for('MyModule', 'greet')-&gt;(@_) . '_suffix';
        });
    </pre> <p>For stacked mocks, returns the truly-original (pre-any-mock) coderef, not the layer below.</p> </dd> 
<dt>unmock($subroutine [, ...])</dt> 
<dd>Restores the original $subroutine. You can specify a list of subroutines to unmock() in one go.</dd> 
<dt><b>unmock_all()</b></dt> 
<dd>Restores all the subroutines in the package that were mocked. This is automatically called when all &quot;Test::MockModule&quot; objects for the given package go out of scope.</dd> 
<dt>noop($subroutine [, ...])</dt> 
<dd>Given a list of subroutine names, mocks each of them with a no-op subroutine that returns 1. Handy for mocking methods you want to ignore! <p>The 1 return value is part of the public contract of this method (see GH #81) -- callers in the wild rely on it being truthy.</p>  <pre>    # Neuter a list of methods in one go
    $module-&gt;noop('purge', 'updated');
    </pre> </dd> 
<dt>mock_all(%options)</dt> 
<dd>Mocks all subroutines in the target package that are not already mocked. By default, each mocked subroutine will die when called, making it easy to catch unexpected calls during testing.  <pre>    my $module = Test::MockModule-&gt;new('Foo');
    $module-&gt;mock_all();
    Foo-&gt;bar();  # dies: &quot;Foo::bar was not mocked&quot;
    </pre> <p>The &quot;import&quot; subroutine is always skipped.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt>noop =&gt; 1</dt> 
<dd>Mock all subroutines with a no-op sub that returns 1 instead of dying. This is consistent with noop().  <pre>    $module-&gt;mock_all(noop =&gt; 1);
    Foo-&gt;bar();  # returns 1
    </pre> </dd> 
<dt>handler =&gt; \&amp;coderef</dt> 
<dd>Provide a custom handler for all mocked subroutines.  <pre>    $module-&gt;mock_all(handler =&gt; sub { warn &quot;unexpected call&quot; });
    </pre> </dd>
</dl> <p>Returns the current &quot;Test::MockModule&quot; object for chaining.</p> <dl> 
<dt>TRACE</dt> 
<dd>A stub for Log::Trace</dd> 
<dt>DUMP</dt> 
<dd>A stub for Log::Trace</dd>
</dl> <h2>MOOSE AND MOUSE SUPPORT</h2>
<p>When the target package's metaclass is a &quot;Class::MOP::Class&quot; (Moose) or &quot;Mouse::Meta::Class&quot; (Mouse), &quot;Test::MockModule&quot; registers mocks with the meta-object via &quot;add_method&quot; in addition to installing them in the symbol table. This makes mocked methods visible to:</p>
<ul> <li>Moose role &quot;requires&quot; checks (including dynamic role application via &quot;apply_all_roles&quot; in Moose::Util).</li> <li>Method modifier resolution (&quot;around&quot;, &quot;before&quot;, &quot;after&quot;) on subclasses loaded after the mock is installed.</li> <li>Other MOP-driven introspection that walks &quot;get_method&quot; / &quot;get_method_list&quot;.</li>
</ul>
<p>&quot;unmock&quot; reverses the registration: if the original method existed on the class itself, it is restored via &quot;add_method&quot;; if the method was inherited (or absent) before mocking, it is removed via &quot;remove_method&quot; so inheritance lookup falls back to the parent. For Mouse classes (which lack a public &quot;remove_method&quot; on &quot;Mouse::Meta::Class&quot;), the mock entry is purged from the meta-class's internal method cache directly to achieve the same effect.</p>
<p>If the target class is immutable (&quot;$meta-&gt;is_immutable&quot; is true), &quot;Test::MockModule&quot; falls back to symbol-table-only behavior and emits a warning. Call &quot;Pkg-&gt;meta-&gt;make_mutable&quot; before mocking if you need MOP-aware behavior on an immutable class.</p> <h3>Moo and other MOP-less object systems</h3>
<p>Moo, Role::Tiny, and Object::Pad are not detected and not specially handled. Mocks on Moo classes still work for direct calls but will not be seen by role-application or method-modifier resolution for classes that consume Moo roles. As a workaround, mock the underlying package directly with &quot;no_auto =&gt; 1&quot; and explicit load ordering, or convert the affected class to Moose.</p> <h2>SEE ALSO</h2>
<p>Test::MockObject::Extends</p>
<p>Sub::Override</p> <h2>AUTHORS</h2>
<p>Current Maintainer: Geoff Franks &lt;gfranks@cpan.org&gt;</p>
<p>Original Author: Simon Flack &lt;simonflk _AT_ cpan.org&gt;</p>
<p>Lexical scoping of strictness: David Cantrell &lt;david@cantrell.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 Simon Flack &lt;simonflk _AT_ cpan.org&gt;. All rights reserved</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
