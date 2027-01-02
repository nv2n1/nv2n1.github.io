---
title: "Net::CLI::Interact::Manual::Tutorial(3)"
name: "net-cli-interact-manual-tutorial"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-manual-tutorial/"
description: "Net::CLI::Interact::Manual::Tutorial – Guide for new users"
---

<p>Net::CLI::Interact::Manual::Tutorial – Guide for new users</p> <h2>Introduction</h2>
<p>Automating command line interface (CLI) interactions is not a new idea, but can be tricky to implement. Net::CLI::Interact aims to provide a simple and manageable interface to CLI interactions, supporting:</p>
<ul> <li>SSH, Telnet and Serial-Line connections</li> <li>Unix and Windows support</li> <li>Reusable device command phrasebooks</li>
</ul>
<p>The module exists to support developers of applications and libraries which must interact with a command line interface. The SYNOPSIS section of Net::CLI::Interact has an overview of the commands demonstrated in this document.</p> <h2>Getting Started</h2>
<p>Like many other Perl modules, you need to load the module and then create a new Net::CLI::Interact instance (which is $s in the example, below):</p>

<pre> use Net::CLI::Interact;
 
 my $s = Net::CLI::Interact-&gt;new({
     transport   =&gt; 'Serial',
     personality =&gt; 'cisco',
 });
</pre>
<p>Your application can have multiple independent instances (that is, connect to different devices at the same time); simply repeat the above example more times for variables other than $s.</p>
<p>Note that at the time you create the instance, as in the example above, the module <i>does not</i> connect to the device. That comes later.</p>
<p>There were two options provided to the &quot;new&quot; call, above, both of which are required for all new instances. Let's look at them in turn:</p>
<dl> 
<dt>transport</dt> 
<dd>How do you want to connect to your CLI? The current choices are Telnet, SSH and a Serial line (that is, a console cable). In this option you need to tell the module which underlying transport is to be used. <p>Some of the transports have additional options that are either required, or optional. For example, the Telnet and SSH transports both need to know which post name or IP address should be contacted. You pass this in another option to &quot;new&quot;, like so:</p>  <pre> my $s = Net::CLI::Interact-&gt;new({
     transport       =&gt; 'Telnet',
     connect_options =&gt; { host =&gt; 'my.server.example.com' },
 
     personality     =&gt; 'cisco',
 });
    </pre> <p>See the manual page of the transport module for the option details.</p> </dd> 
<dt>personality</dt> 
<dd>What language does the connected device speak? In this option you need to pass the name of a personality that's used to load a <i>Phrasebook</i>. For instance one common format is Cisco's IOS, which is widely cloned on other vendor equipment CLIs. <p>A phrasebook is simply a library, or dictionary, of pre-configured phrases you can use on the CLI. This makes life simple, because Net::CLI::Interact then can automate some of the more difficult tasks. For example, if you issue a command and the output is &quot;paged&quot; so you hit Space or Return to see the next page, the phrasebook can tell Net::CLI::Interact how to slurp all these pages into one body of output before returning it to you.</p> <p>This module ships with many phrasebooks which have been contributed by other users over the years. You can also write and use your own phrasebooks, which might replace, or add to, those shipped with the module. See the Phrasebook user guide for a list of phrasebooks shipped with this distribution, and their corresponding &quot;personality&quot; names. See also the &quot;add_library&quot; option to &quot;new()&quot; for specifying a path to your own phrasebooks.</p> </dd>
</dl> <h2>Connecting</h2>
<p>This is done automatically for you the first time you send a command to the device, so skip this step and move on!</p> <h2>Sending Commands</h2> <h3>But first, Prompts</h3>
<p>The idea of sending a command is, usually, to see some output. The most important part of this process is knowing when the output has all been sent, otherwise the module would sit forever, waiting to gather more text!</p>
<p>Between each command sent, the connected device prints a CLI <i>Prompt</i>. This prompt is where you type commands, and it's what tells us that all the output has been sent from our last command. Prompts are loaded in the phrasebook, and given friendly names.</p>
<p>If your personality's phrasebook is sufficiently mature, then the prompts might be fully automated, and just like the Connecting step above, you can skip doing anything manually. Consult the Phrasebook user guide for details.</p>
<p>However if you need to set it manually, do the following:</p>

<pre> $s-&gt;set_prompt('friendly_name');
</pre>
<p>Sometimes you might not know what state the CLI is in; typically this applies to Serial lines. In that case you can ask to find the matching prompt:</p>

<pre> $s-&gt;find_prompt($wake_up);
</pre>
<p>This method gets some output from the connected session and then tries to match it against any loaded prompts, returning if successful. If not successful, and the $wake_up value is non-zero, then &quot;find_prompt&quot; will &quot;hit the return key&quot; to try to get some output. This process is retried according to the value of $wake_up (i.e. 1, 2, 3, etc), and of not successful will die.</p> <h3>Literal Commands</h3>
<p>There's not a lot to it. Remember that with a mature personality loaded, you were probably able to skip the previous prompt step and go straight to:</p>

<pre> my $output = $s-&gt;cmd('show ip interfaces brief');
</pre>
<p>Here you will get all the output from the command together in one variable, $output. If you prefer an array where each item is one line of output, simply use @output instead in the above example.</p> <h3>Macros</h3>
<p>Life gets more complicated when your command has things like confirmation steps (e.g. reboot), other prompts (e.g. extended ping), etc. For these situations we have <i>Macros</i> in the phrasebook.</p>
<p>A macro is simply a sequence of commands we could issue using &quot;$s-&gt;cmd()&quot;, bundled together and given a friendly name. Macros are also smart enough either to handle simple confirmation steps themselves, or to allow you to pass in parameters. Some examples probably help:</p>

<pre> # saves config, accepting the default &quot;startup-config&quot; when prompted
 $s-&gt;macro('write_mem');
 
 # logs in, passing a username and password at the prompts
 $s-&gt;macro('to_user_exec', {
     params =&gt; ['my_username', 'my_password'],
 });
 
 # simply a parameterized command
 $s-&gt;macro('show_interfaces_x', {
     params =&gt; ['GigabitEthernet 3/4'],
 });
</pre> <h2>Slurping Output</h2>
<p>As mentioned above, output at the CLI is often &quot;paged&quot; with the user hitting Space or Return to show the next page. Most macros can deal with this automatically if well implemented.</p>
<p>If the Phrasebook user guide says your personality has a named default <i>Continuation</i> for handling paged output, then set it like so:</p>

<pre> $s-&gt;set_default_continuation('friendly_name');
</pre> <h2>Disconnecting</h2>
<p>This is nothing more fancy than issuing the appropriate CLI commands to close the network connection. In the case of the Serial line transport you can usually only log out, and not fully disconnect. Simply end your application and the module will tidy things up as best it can.</p>
