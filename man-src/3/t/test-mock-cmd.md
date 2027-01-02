---
title: "Test::Mock::Cmd(3)"
name: "test-mock-cmd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mock-cmd/"
description: "Test::Mock::Cmd – Mock system(), exec(), and qx() for testing"
---

<p>Test::Mock::Cmd – Mock system(), exec(), and qx() for testing</p> <h2>VERSION</h2>
<p>This document describes Test::Mock::Cmd version 0.7</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Mock::Cmd 'system' =&gt; \&amp;my_cmd_mocker, 'qx' =&gt; \&amp;my_cmd_mocker;</code></pre><p>or</p><pre><code>    use Test::Mock::Cmd \&amp;my_cmd_mocker;</code></pre><p>or</p><pre><code>    use Test::Mock::Cmd \&amp;my_mock_system, \&amp;my_mock_exec, \&amp;my_mock_qx;</code></pre><p>or</p><pre><code>    use Test::Mock::Cmd 'system' =&gt; { X }, 'qx' =&gt;  { X }; # can mix and match hash ref and code ref</code></pre><p>or</p><pre><code>    use Test::Mock::Cmd { X };</code></pre><p>or</p><pre><code>    use Test::Mock::Cmd { X }, { X }, { X }; # can mix and match hash ref and code ref</code></pre><p>Typical testing usage example:</p><pre><code>    use Test::More;
    our $current_system = sub { diag( explain( \@_ ) ); return 0; };
    use Test::Mock::Cmd 'system' =&gt; sub { $current_system-&gt;(@_) };
    use Foo;
    X
    {
        my $sys;
        local $current_system = sub { $sys = \@_ };
        
        foo(1);
        is($sys, undef, 'foo() does not call system w/ true arg');
        
        $sys = undef; # just in case
        foo();
        isnt($sys, undef, 'foo() calls system by default');
        is_deeply($sys, [qw(/bin/chibby -wibby foo)], 'foo() calls system with expected args);
    }
    {
        local $current_system = sub { return 0 };
        ok foo(), 'foo() returns true when system() works';
    }
    {
        local $current_system = sub { return 1 };
        ok !foo(), 'foo() returns false when system() fails';
    }
    X
    done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>Mock <b>system()</b>, <b>exec()</b>, <b>qx()</b> (AKA `` and <b>readpipe()</b>) with your own functions in order to test code that may call them.</p>
<p>Some uses might be:</p>
<dl> 
<dt>1.</dt> 
<dd>avoid actually running the system command, just pretend we did (simulate [un]expected output, return values, etc)</dd> 
<dt>2.</dt> 
<dd>test various return value handling (e.g. the system command core dumps how does the object handle that)</dd> 
<dt>3.</dt> 
<dd>test that the arguments that will be passed to a system command are correct</dd> 
<dt>4.</dt> 
<dd>simulate that really hard to reproduce low level edge case to make sure your code works correctly on affected systems</dd> 
<dt>5.</dt> 
<dd>etc etc</dd>
</dl> <h2>INTERFACE</h2> <h3>Commence mocking</h3>
<p>Per the synopsis, you can provide <b>import()</b> with a hash whose keys are 'system', 'exec', or 'qx' and whose values are the code reference you want to replace the key's functionality with, 1 code reference to replace all 3 functions or 3 code references to replace <b>system()</b>, <b>exec()</b>, and <b>qx()</b> (in that order).</p>
<p>As of v0.6 you can pass in a hash instead of a coderef that will generate a handler that defaults to the original call if the first argument given is not a key in said hash.</p>

<pre>    use Test::Mock::Cmd 'system' =&gt; {
        'git' =&gt; sub { X },
    };
    system('git', X); # calls your function
    system('whatever', X); # calls the original system
</pre>
<p><i>Caveat</i></p>
<p>Any code loaded before the mock functions are setup will retain normal <b>system()</b>, etc behavior. (even if the <b>system()</b> does not happen until much later!)</p>

<pre>   use X; # has functions that call system()
   use Test::Mock::Cmd ...
   use Y; # has functions that call system()
   X::i_call_system(...); # normal system() happens
   Y::i_call_system(...); # mocked system() happens
</pre> <h3>Getting access to the original, un-mocked, functionality.</h3>
<p>None of these are exportable.</p>
<dl> 
<dt><b>Test::Mock::Cmd::orig_system()</b></dt> 
<dd>Original, not-mocked &quot;system_LIST&quot; in perlfunc</dd> 
<dt><b>Test::Mock::Cmd::orig_exec()</b></dt> 
<dd>Original, not-mocked &quot;exec&quot; in perlfunc</dd> 
<dt><b>Test::Mock::Cmd::orig_qx()</b></dt> 
<dd>Original, not-mocked &quot;readpipe&quot; in perlfunc</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Not a CODE or HASH reference&quot;</dt> 
<dd>The given value is not a code reference or a hash reference and should be one or the other.</dd> 
<dt>&quot;Key is not system, exec, or qx&quot;</dt> 
<dd>A key in your argument hash is invalid.</dd> 
<dt>&quot;Test::Mock::Cmd-&gt;import() requires a 1-3 key hash, 1 code/hash reference, or 3 code/hash references as arguments&quot;</dt> 
<dd>You are not passing in the required one or three arguments.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Test::Mock::Cmd requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND FEATURES</h2>
<p>Please report any bugs or feature requests (and a pull request for bonus points) <br/> through the issue tracker at &lt;https://github.com/drmuey/p5-Test-Mock-Cmd/issues&gt;.</p> <h2>See Also</h2>
<p>Test::MockCommand for a more complex (and much heavier) object based approach to this.</p> <h2>AUTHOR</h2>
<p>Daniel Muey &quot;&lt;http://drmuey.com/cpan_contact.pl&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2011 cPanel, Inc. &quot;&lt;copyright@cpanel.net&gt;&gt;&quot;. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
