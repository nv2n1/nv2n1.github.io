---
title: "Test2::Manual::Tooling::FirstTool(3)"
name: "test2-manual-tooling-firsttool"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-firsttool/"
description: "Test2::Manual::Tooling::FirstTool – Write your first tool with Test2."
---

<p>Test2::Manual::Tooling::FirstTool – Write your first tool with Test2.</p> <h2>DESCRIPTION</h2>
<p>This tutorial will help you write your very first tool by cloning the ok() tool.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Tools::MyOk;
    use strict;
    use warnings;
    use Test2::API qw/context/;
    use base 'Exporter';
    our @EXPORT = qw/ok/;
    sub ok($;$@) {
        my ($bool, $name, @diag) = @_;
        my $ctx = context();
        return $ctx-&gt;pass_and_release($name) if $bool;
        return $ctx-&gt;fail_and_release($name, @diag);
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>sub ok($;$@) {</dt> 
<dd>In this case we are emulating the ok() function exported by Test2::Tools::Basic. <p>ok() and similar test tools use prototypes to enforce argument parsing. Your test tools do not necessarily need prototypes, like any perl function you need to make the decision based on how it is used.</p> <p>The prototype requires at least 1 argument, which will be forced into a scalar context. The second argument is optional, and is also forced to be scalar, it is the name of the test. Any remaining arguments are treated as diagnostics messages that will only be used if the test failed.</p> </dd> 
<dt>my ($bool, $name, @diag) = @_;</dt> 
<dd>This line does not need much explanation, we are simply grabbing the args.</dd> 
<dt>my $ctx = <b>context()</b>;</dt> 
<dd>This is a vital line in <b>ALL</b> tools. The context object is the primary API for test tools. You <b>MUST</b> get a context if you want to issue any events, such as making assertions. Further, the context is responsible for making sure failures are attributed to the correct file and line number. <p><b>Note:</b> A test function <b>MUST</b> always release the context when it is done, you cannot simply let it fall out of scope and be garbage collected. Test2 does a pretty good job of yelling at you if you make this mistake.</p> <p><b>Note:</b> You <b>MUST NOT</b> ever store or pass around a <i>real</i> context object. If you wish to hold on to a context for any reason you must use clone to make a copy &quot;my $copy = $ctx-&gt;clone&quot;. The copy may be passed around or stored, but the original <b>MUST</b> be released when you are done with it.</p> </dd> 
<dt>return $ctx-&gt;pass_and_release($name) if $bool;</dt> 
<dd>When $bool is true, this line uses the context object to issue a Test2::Event::Pass event. Along with issuing the event this will also release the context object and return true. <p>This is short form for:</p>  <pre>    if($bool) {
        $ctx-&gt;pass($name);
        $ctx-&gt;release;
        return 1;
    }
    </pre> </dd> 
<dt>return $ctx-&gt;fail_and_release($name, @diag);</dt> 
<dd>This line issues a Test2::Event::Fail event, releases the context object, and returns false. The fail event will include any diagnostics messages from the @diag array. <p>This is short form for:</p>  <pre>    $ctx-&gt;fail($name, @diag);
    $ctx-&gt;release;
    return 0;
    </pre> </dd>
</dl> <h2>CONTEXT OBJECT DOCUMENTATION</h2>
<p>Test2::API::Context is the place to read up on what methods the context provides.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
