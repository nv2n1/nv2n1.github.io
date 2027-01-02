---
title: "POE::Component::DBIAgent::Helper(3)"
name: "poe-component-dbiagent-helper"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-dbiagent-helper/"
description: "POE::Component::DBIAgent::Helper – DBI Query Helper for DBIAgent"
---

<p>POE::Component::DBIAgent::Helper – DBI Query Helper for DBIAgent</p> <h2>SYNOPSYS</h2>
<pre> use Socket qw/:crlf/;
 use POE qw/Filter::Line Wheel::Run Component::DBIAgent::Helper/;
 sub _start {
     my $helper = POE::Wheel::Run -&gt;new(
             Program     =&gt; sub {
                 POE::Component::DBIAgent::Helper-&gt;run($self-&gt;{dsn},
                                                       $self-&gt;{queries}
                                                      );
             },
             StdoutEvent =&gt; 'db_reply',
             StderrEvent =&gt; 'remote_stderr',
             ErrorEvent  =&gt; 'error',
             StdinFilter =&gt; POE::Filter::Line-&gt;new(),
             StdoutFilter =&gt; POE::Filter::Line-&gt;new( Literal =&gt; CRLF),
             StderrFilter =&gt; POE::Filter::Line-&gt;new(),
            )
      or carp &quot;Can't create new DBIAgent::Helper: $!\n&quot;;
 }
 sub query {
      my ($self, $query, $package, $state, @rest) = @_;
      $self-&gt;{helper}-&gt;put(join '|', $query, $package, $state, @rest);
 }
 sub db_reply {
    my ($kernel, $self, $heap, $input) = @_[KERNEL, OBJECT, HEAP, ARG0];
    # $input is either the string 'EOF' or a Storable object.
 }
</pre> <h2>DESCRIPTION</h2>
<p>This is our helper routine for DBIAgent. It accepts queries on STDIN, and returns the results on STDOUT. Queries are returned on a row-by-row basis, followed by a row consisting of the string 'EOF'.</p>
<p>Each row is the return value of $sth-&gt;fetch, which is an arrayref. This row is then passed to Storable for transport, and printed to STDOUT. HOWEVER, Storable uses newlines (&quot;\n&quot;) in its serialized strings, so the Helper is designed to use the &quot;network newline&quot; pair CR LF as the line terminator for STDOUT.</p>
<p>When <b>fetch()</b> returns undef, one final row is returned to the calling state: the string 'EOF'. Sessions should test for this value FIRST when being invoked with input from a query.</p> <h3>Initialization</h3>
<p>The Helper has one public subroutine, called &quot;run()&quot;, and is invoked with two parameters:</p>
<dl> 
<dt>The DSN</dt> 
<dd>An arrayref of parameters to pass to DBI-&gt;connect (usually a dsn, username, and password).</dd> 
<dt>The Queries.</dt> 
<dd>A hashref of the form Query_Name =&gt; &quot;$SQL&quot;. See POE::Component::DBIAgent for details.</dd>
</dl> <h2>BUGS</h2>
<p>I have NO idea what to do about handling signals intelligently. Specifically, under some circumstances, Oracle will refuse to acknowledge SIGTERM (presumably since its libraries are non-reentrant) so sometimes SIGKILL is required to terminate a Helper process.</p> <h2>AUTHOR</h2>
<p>This module has been fine-tuned and packaged by Rob Bloodgood &lt;robb@empire2.com&gt;. However, most of the code came directly from Fletch &lt;fletch@phydeaux.org&gt;, either directly (Po:Co:DBIAgent:Queue) or via his ideas. Thank you, Fletch!</p>
<p>However, I own all of the bugs.</p>
<p>This module is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
