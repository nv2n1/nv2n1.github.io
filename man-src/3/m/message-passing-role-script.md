---
title: "Message::Passing::Role::Script(3)"
name: "message-passing-role-script"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-script/"
description: "Message::Passing::Role::Script – Handy role for building messaging scripts."
---

<p>Message::Passing::Role::Script – Handy role for building messaging scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>    # my_message_passer.pl
    package My::Message::Passer;
    use Moo;
    use MooX::Options;
    use MooX::Types::MooseLike::Base qw/ Bool /;
    use Message::Passing::DSL;
    with 'Message::Passing::Role::Script';
    option foo =&gt; (
        is =&gt; 'ro',
        isa =&gt; Bool,
    );
    sub build_chain {
        my $self = shift;
        message_chain {
            input example =&gt; ( output_to =&gt; 'test_out', .... );
            output test_out =&gt; ( foo =&gt; $self-&gt;foo, ... );
        };
    }
    __PACKAGE__-&gt;start unless caller;
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This role can be used to make simple message passing scripts.</p>
<p>The user implements a MooX::Options type script class, with a &quot;build_chain&quot; method, that builds one or more Message::Passing chains and returns them.</p>

<pre>    __PACKAGE__-&gt;start unless caller;
</pre>
<p>is then used before the end of the script.</p>
<p>This means that when the code is run as a script, it'll parse the command line options, and start a message passing server..</p>  <h2>build_chain</h2>
<p>Return a chain of message processors, or an array reference with multiple chains of message processors.</p> <h2>ATTRIBUTES</h2> <h3>daemonize</h3>
<p>Do a double fork and lose controlling terminal.</p>
<p>Used to run scripts in the background.</p> <h3>io_priority</h3>
<p>The IO priority to run the script at..</p>
<p>Valid values for the IO priority are:</p>
<dl> 
<dt>none</dt> 
 
<dt>be</dt> 
 
<dt>rt</dt> 
 
<dt>idle</dt> 

</dl> <h3>user</h3>
<p>Changes the user the script is running as. You probably need to run the script as root for this option to work.</p> <h3>pid_file</h3>
<p>Write a pid file out. Useful for running Message::Passing scripts as daemons and/or from init.d scripts.</p> <h2>METHODS</h2> <h3>start</h3>
<p>Called as a class method, it will build the current class as a command line script (parsing ARGV), setup the daemonization options, call the -&gt;build_chain method supplied by the user to build the chains needed for this application.</p>
<p>Then enters the event loop and never returns.</p> <h3>change_uid_if_needed</h3>
<p>Tries to change uid if the --user option has been supplied</p> <h3>daemonize_if_needed</h3>
<p>Tires to daemonize if the --daemonize option has been supplied</p> <h3>set_io_priority_if_needed</h3>
<p>Tries to set the process' IO priority if the --io_priority option has been supplied.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
