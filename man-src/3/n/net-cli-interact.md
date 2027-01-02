---
title: "Net::CLI::Interact(3)"
name: "net-cli-interact"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact/"
description: "Net::CLI::Interact – Toolkit for CLI Automation"
---

<p>Net::CLI::Interact – Toolkit for CLI Automation</p> <h2>PURPOSE</h2>
<p>This module exists to support developers of applications and libraries which must interact with a command line interface.</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::CLI::Interact;
 my $s = Net::CLI::Interact-&gt;new({
    personality =&gt; 'cisco',
    transport   =&gt; 'Telnet',
    connect_options =&gt; { host =&gt; '192.0.2.1' },
 });
 # respond to a usename/password prompt
 $s-&gt;macro('to_user_exec', {
     params =&gt; ['my_username', 'my_password'],
 });
 my $interfaces = $s-&gt;cmd('show ip interfaces brief');
 $s-&gt;macro('to_priv_exec', {
     params =&gt; ['my_password'],
 });
 # matched prompt is updated automatically
 # paged output is slurped into one response
 $s-&gt;macro('show_run');
 my $config = $s-&gt;last_response;</code></pre><h2>DESCRIPTION</h2>
<p>Automating command line interface (CLI) interactions is not a new idea, but can be tricky to implement. This module aims to provide a simple and manageable interface to CLI interactions, supporting:</p>
<ul> <li>SSH, Telnet and Serial-Line connections</li> <li>Unix and Windows support</li> <li>Reuseable device command phrasebooks</li>
</ul>
<p>If you're a new user, please read the Tutorial. There's also a Cookbook and a Phrasebook Listing. For a more complete worked example check out the Net::Appliance::Session distribution, for which this module was written.</p> <h2>INTERFACE</h2> <h3>new( \%options )</h3>
<p>Prepares a new session for you, but will not connect to any device. On Windows platforms, you <b>must</b> download the &quot;plink.exe&quot; program, and pass its location to the &quot;app&quot; parameter. Other options are:</p>
<dl> 
<dt>&quot;personality =&gt; $name&quot; (required)</dt> 
<dd>The family of device command phrasebooks to load. There is a built-in library within this module, or you can provide a search path to other libraries. See Net::CLI::Interact::Manual::Phrasebook for further details.</dd> 
<dt>&quot;transport =&gt; $backend&quot; (required)</dt> 
<dd>The name of the transport backend used for the session, which may be one of Telnet, SSH, or Serial.</dd> 
<dt>&quot;connect_options =&gt; \%options&quot;</dt> 
<dd>If the transport backend can take any options (for example the target hostname), then pass those options in this value as a hash ref. See the respective manual pages for each transport backend for further details.</dd> 
<dt>&quot;log_at =&gt; $log_level&quot;</dt> 
<dd>To make using the &quot;logger&quot; somewhat easier, you can pass this argument the name of a log <i>level</i> (such as &quot;debug&quot;, &quot;info&quot;, etc) and all logging in the library will be enabled at that level. Use &quot;debug&quot; to learn about how the library is working internally. See Net::CLI::Interact::Logger for a list of the valid level names.</dd> 
<dt>&quot;timeout =&gt; $seconds&quot;</dt> 
<dd>Configures a default timeout value, in seconds, for interaction with the remote device. The default is 10 seconds. You can also set timeout on a per-command or per-macro call (see below). <p>Note that this does not (currently) apply to the initial connection.</p> </dd>
</dl> <h3>cmd( $command )</h3>
<p>Execute a single command statement on the connected device, and consume output until there is a match with the current <i>prompt</i>. The statement is executed verbatim on the device, with a newline appended.</p>
<p>In scalar context the &quot;last_response&quot; is returned (see below). In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>macro( $name, \%options? )</h3>
<p>Execute the commands contained within the named Macro, which must be loaded from a Phrasebook. Options to control the output, including variables for substitution into the Macro, are passed in the %options hash reference.</p>
<p>In scalar context the &quot;last_response&quot; is returned (see below). In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>last_response</h3>
<p>Returns the gathered output after the most recent &quot;cmd&quot; or &quot;macro&quot;. In scalar context all data is returned. In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>transport</h3>
<p>Returns the Transport backend which was loaded based on the &quot;transport&quot; option to &quot;new&quot;. See the Telnet, SSH, or Serial documentation for further details.</p> <h3>phrasebook</h3>
<p>Returns the Phrasebook object which was loaded based on the &quot;personality&quot; option given to &quot;new&quot;. See Net::CLI::Interact::Phrasebook for further details.</p> <h3>set_phrasebook( \%options )</h3>
<p>Allows you to (re-)configure the loaded phrasebook, perhaps changing the personality or library, or other properties. The %options Hash ref should be any parameters from the Phrasebook module, but at a minimum must include a &quot;personality&quot;.</p> <h3>set_default_contination( $macro_name )</h3>
<p>Briefly, a Continuation handles the slurping of paged output from commands. See the Net::CLI::Interact::Phrasebook documentation for further details.</p>
<p>Pass in the name of a defined Contination (Macro) to enable paging handling as a default for all sent commands. This is an alternative to describing the Continuation format in each Macro.</p>
<p>To unset the default Continuation, call the &quot;clear_default_continuation&quot; method.</p> <h3>logger</h3>
<p>This is the application's Logger object. A powerful logging subsystem is available to your application, built upon the Log::Dispatch distribution. You can enable logging of this module's processes at various levels, or add your own logging statements.</p> <h3>set_global_log_at( $level )</h3>
<p>To make using the &quot;logger&quot; somewhat easier, you can pass this method the name of a log <i>level</i> (such as &quot;debug&quot;, &quot;info&quot;, etc) and all logging in the library will be enabled at that level. Use &quot;debug&quot; to learn about how the library is working internally. See Net::CLI::Interact::Logger for a list of the valid level names.</p> <h2>FUTHER READING</h2> <h3>Prompt Matching</h3>
<p>Whenever a command statement is issued, output is slurped until a matching prompt is seen in that output. Control of the Prompts is shared between the definitions in Net::CLI::Interact::Phrasebook dictionaries, and methods of the Net::CLI::Interact::Role::Prompt core component. See that module's documentation for further details.</p> <h3>Actions and ActionSets</h3>
<p>All commands and macros are composed from their phrasebook definitions into Actions and ActionSets (iterable sequences of Actions). See those modules' documentation for further details, in case you wish to introspect their structures.</p> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Role::Engine</dd>
</dl> <h2>AUTHOR</h2>
<p>Oliver Gorwits &lt;oliver@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Oliver Gorwits.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
